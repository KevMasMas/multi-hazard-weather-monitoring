"""Two independent Dash applications with a common validated Gold data path."""
from pathlib import Path

from dash import Dash, Input, Output, State, dcc, html
import dash_bootstrap_components as dbc
import pandas as pd

from dashboard.analytics import SOURCE_LABELS, keyword_groups, tone_summary
from dashboard.data import ROOT, create_store
from dashboard.views import governance_view, storytelling_view
from dashboard.reports import register_profiles


def catalog(snapshot):
    if snapshot is None:
        return [], [], []
    s = snapshot.frame('storytelling')
    return (sorted(s.period.unique()), sorted(s.source.unique()),
            sorted(s[s.source == 'noaa_storm_events'].event_type.unique()))


def options(values, labels=None):
    return [{'label': (labels or {}).get(v, v), 'value': v} for v in values]


def dropdown(label, identifier, values, value, multi=False):
    return html.Div([html.Label(label, htmlFor=identifier), dcc.Dropdown(
        id=identifier, options=values, value=value, multi=multi,
        clearable=multi, searchable=True)], className='control')


def default_month_range(kind, months):
    if not months:
        return None, None
    if kind == 'governance':
        return months[0], months[-1]
    cutoff = str(pd.Period(months[-1], freq='M') - 11)
    return next(month for month in months if month >= cutoff), months[-1]


def create_app(kind, root=ROOT, config_path='config/workshop4_dashboard.json'):
    if kind not in {'governance', 'storytelling'}:
        raise ValueError('unknown_dashboard_kind')
    store = create_store(root, config_path)
    store.refresh()
    months, sources, types = catalog(store.snapshot)
    start, end = default_month_range(kind, months)
    app = Dash(__name__, assets_folder=str(Path(__file__).parent / 'assets'),
               title=('Data governance' if kind == 'governance' else 'Oklahoma weather') + ' | Team 9',
               update_title='Updating Gold view...')
    app.w4_store = store
    app.w4_kind = kind
    register_profiles(app, root)
    controls = [dropdown('First observation month', 'start-month', options(months), start),
                dropdown('Last observation month', 'end-month', options(months), end)]
    if kind == 'governance':
        controls += [dropdown('Sources · full-batch quality', 'sources', options(sources, SOURCE_LABELS), sources, True),
            dropdown('Card missingness field', 'field', options(['severity_value', 'latitude', 'longitude',
                'observed_date', 'observed_at_utc', 'severity_unit', 'quality_attributes']), 'severity_value'),
            dropdown('Station variable', 'variable', options(['TMAX', 'TMIN', 'PRCP']), 'TMAX'),
            dropdown('Review population', 'population', options(['all_days', 'calendar_month']), 'all_days'),
            dropdown('Review method', 'method', options(['iqr_review_fraction', 'zscore_review_fraction']), 'iqr_review_fraction'),
            dropdown('Distribution period', 'distribution-period', options(['all']), 'all')]
    else:
        controls += [dropdown('Reported event type (NOAA)', 'event-type',
            options(['__all__'] + types, {'__all__': 'All reported event types'}), '__all__'),
            dropdown('Station measurement', 'variable', options(['TMAX', 'TMIN', 'PRCP'],
                {'TMAX': 'Daily high temperature', 'TMIN': 'Daily low temperature', 'PRCP': 'Precipitation'}), 'TMAX')]
    title = 'Data governance' if kind == 'governance' else 'Oklahoma weather history'
    subtitle = ('Coverage, quality and processing evidence for technical review.' if kind == 'governance'
                else 'Explore reported events across Oklahoma and weather measured at the Will Rogers station.')
    scope = ('Months filter historical charts. Batch quality and saved ingestion dates have their own labeled scope.'
             if kind == 'governance' else 'Choose the months to explore. Event type filters NOAA trends, totals and narratives. '
             'The ranking compares all reported types for those months.')
    layout = [html.Header([html.Div('TEAM 9 · MULTI-HAZARD WEATHER IMPACT MONITORING', className='eyebrow'),
                           html.H1(title), html.P(subtitle)], className='hero'),
        html.Main([html.Div([html.Div(controls, className='controls'), dbc.Button('Refresh verified Gold', id='refresh',
                    n_clicks=0, className='refresh-button'),
                    html.P(scope, className='caption')], className='panel controls-panel'),
            dcc.Store(id='refresh-token', data={'attempt': 0}),
            html.Div(id='refresh-status', role='status')], className='page')]
    if kind == 'storytelling':
        layout[1].children += [html.Details([html.Summary('Choose a NOAA narrative keyword group'),
            dropdown('Month, type and unit (available 2021 groups)', 'keyword-group', [], None)],
            className='keyword-control')]
    layout[1].children += [dcc.Loading(html.Div(id='dashboard-view'), type='circle', delay_show=250)]
    app.layout = html.Div(layout, className='business-dashboard' if kind == 'storytelling' else None)
    common_outputs = [Output('refresh-token', 'data'), Output('refresh-status', 'children'),
        Output('start-month', 'options'), Output('start-month', 'value'),
        Output('end-month', 'options'), Output('end-month', 'value')]
    if kind == 'governance':
        extra_outputs = [Output('sources', 'options'), Output('sources', 'value')]
        extra_state = State('sources', 'value')
    else:
        extra_outputs = [Output('event-type', 'options'), Output('event-type', 'value')]
        extra_state = State('event-type', 'value')

    @app.callback(*common_outputs, *extra_outputs, Input('refresh', 'n_clicks'),
        State('start-month', 'value'), State('end-month', 'value'), extra_state,
        prevent_initial_call=True)
    def refresh(n, current_start, current_end, current_source):
        success = store.refresh()
        m, src, typ = catalog(store.snapshot)
        fallback_start, fallback_end = default_month_range(kind, m)
        first = current_start if current_start in m else fallback_start
        last = current_end if current_end in m else fallback_end
        state = 'Verified Gold refreshed.' if success else 'Refresh failed; check the visible data status below.'
        if kind == 'governance':
            chosen = [s for s in current_source or [] if s in src]
            choice_options = options(src, SOURCE_LABELS)
        else:
            chosen = current_source if current_source in typ or current_source == '__all__' else '__all__'
            choice_options = options(['__all__'] + typ, {'__all__': 'All reported event types'})
        return ({'attempt': n, 'error': store.last_error}, state,
                options(m), first, options(m), last, choice_options, chosen)

    if kind == 'governance':
        @app.callback(Output('population', 'options'), Output('population', 'value'),
                      Input('variable', 'value'), State('population', 'value'))
        def populations(variable, current):
            values = ['all_days', 'calendar_month']
            if variable == 'PRCP':
                values.append('positive_reported_precipitation')
            return options(values), current if current in values else 'all_days'

        @app.callback(Output('distribution-period', 'options'), Output('distribution-period', 'value'),
                      Input('population', 'value'), State('distribution-period', 'value'))
        def distribution_periods(population, current):
            periods = [f'{i:02}' for i in range(1, 13)] if population == 'calendar_month' else ['all']
            return options(periods), current if current in periods else periods[0]

        @app.callback(Output('dashboard-view', 'children'), Input('refresh-token', 'data'),
            Input('sources', 'value'), Input('field', 'value'), Input('start-month', 'value'),
            Input('end-month', 'value'), Input('variable', 'value'), Input('population', 'value'),
            Input('method', 'value'), Input('distribution-period', 'value'))
        def render(_, selected_sources, field, first, last, variable, population, method, period):
            result = governance_view(store.snapshot, store.last_error, selected_sources, field,
                                     first, last, variable, population, method, period)
            if first and last and first > last:
                return html.Div([html.Div('Invalid month range: first month is after last month.',
                                           className='alert error', role='alert'), result])
            return result
    else:
        @app.callback(Output('keyword-group', 'options'), Output('keyword-group', 'value'),
            Input('refresh-token', 'data'), Input('start-month', 'value'), Input('end-month', 'value'),
            Input('event-type', 'value'), State('keyword-group', 'value'))
        def keywords(_, first, last, event_type, current):
            if store.snapshot is None:
                return [], None
            text, _, _trend = tone_summary(store.snapshot.frame('storytelling'), first, last, event_type)
            choices = keyword_groups(text)
            values = [o['value'] for o in choices]
            return choices, current if current in values else values[0] if values else None

        @app.callback(Output('dashboard-view', 'children'), Input('refresh-token', 'data'),
            Input('start-month', 'value'), Input('end-month', 'value'), Input('event-type', 'value'),
            Input('variable', 'value'), Input('keyword-group', 'value'))
        def render(_, first, last, event_type, variable, key):
            result = storytelling_view(store.snapshot, store.last_error, first, last, event_type, variable, key)
            if first and last and first > last:
                return html.Div([html.Div('Invalid month range: first month is after last month.',
                                           className='alert error', role='alert'), result])
            return result
    return app
