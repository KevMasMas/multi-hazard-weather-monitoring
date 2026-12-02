"""Audience-specific views; only validated Gold frames enter these functions."""
from calendar import month_abbr

from dash import html
import pandas as pd
import plotly.graph_objects as go

from dashboard.analytics import (SOURCE_LABELS, TONE_COLORS, event_type_ranking, quality_cards,
                                  select_months, selected_keywords, station_month_grid,
                                  station_period_comparison, station_series, tone_summary)
from dashboard.components import (COLORS, context, empty_figure, figure_base, graph,
                                  metric, number, panel, table)


def no_data(error):
    return html.Div([context(None, error), html.Div(
        'Charts are unavailable until a complete Gold batch passes validation.', className='alert')])


def source_lines(frame, value, y, note):
    if frame.empty:
        return empty_figure('No data for this selection')
    fig = go.Figure()
    for source, group in frame.groupby('source'):
        group = group.sort_values('period')
        fig.add_scatter(x=group.period, y=group[value], mode='lines+markers',
                        name=SOURCE_LABELS.get(source, source),
                        line_color={'noaa_storm_events': COLORS[0], 'ghcn_daily': COLORS[1]}.get(source, COLORS[2]))
    return figure_base(fig, y, note)


def governance_view(snapshot, error, sources, field, start, end, variable, population, method, period):
    if snapshot is None:
        return no_data(error)
    gov = snapshot.frame('governance')
    sources = [s for s in sources or [] if s in set(gov.source)]
    g = gov[gov.source.isin(sources)]
    cards = quality_cards(gov, sources, field)
    nulls = g[g.metric == 'null_fraction'].copy().sort_values('value')
    nulls['label'] = nulls.source.map(SOURCE_LABELS) + ' · ' + nulls.variable
    fig = (go.Figure(go.Bar(x=nulls.value * 100, y=nulls.label, orientation='h',
            customdata=nulls[['numerator', 'denominator']], marker_color=COLORS[0],
            hovertemplate='%{y}<br>%{x:.2f}% · %{customdata[0]}/%{customdata[1]}<extra></extra>'))
           if len(nulls) else empty_figure('No selected sources'))
    if len(nulls):
        figure_base(fig, 'Source / field', 'Source: governance Gold · full historical batch')
        fig.update_xaxes(title='Missing / not-applicable values (%)', rangemode='tozero')
        fig.update_layout(margin=dict(l=180, r=20, t=10, b=75))
    volume = select_months(g[g.metric == 'monthly_records'], start, end)
    volume_fig = source_lines(volume, 'value', 'Source records', 'Source: governance Gold · observation/event month')
    flags = g[(g.metric == method) & (g.variable == variable)
              & (g.population == population) & (g.period == period)]
    available = flags[flags.status == 'available']
    flag_fig = empty_figure('Review rate unavailable: no matching population or zero/missing scale')
    if not available.empty:
        flag_fig = go.Figure(go.Bar(x=available.variable, y=available.value * 100,
            customdata=available[['numerator', 'denominator']], marker_color=COLORS[1],
            hovertemplate='%{x}<br>%{y:.2f}% · %{customdata[0]}/%{customdata[1]}<extra></extra>'))
        figure_base(flag_fig, 'Flagged measurements (%)', 'Source: GHCN Gold · review flags, not rejected records')
        flag_fig.update_xaxes(title=f'{population} · period {period}')
        flag_fig.update_yaxes(rangemode='tozero')
    replay = g[g.metric.isin(['snapshot_rows', 'unique_records'])]
    replay_fig = go.Figure()
    for i, key in enumerate(['snapshot_rows', 'unique_records']):
        f = replay[replay.metric == key]
        replay_fig.add_bar(x=f.source.map(SOURCE_LABELS), y=f.value,
                           name=key.replace('_', ' ').title(), marker_color=COLORS[i])
    figure_base(replay_fig, 'Rows / records', 'Source: governance Gold · repeated export volume is not duplicate events')
    replay_fig.update_xaxes(title='Source'); replay_fig.update_yaxes(rangemode='tozero')
    sections = [context(snapshot, error),
        html.Div([metric('Unique source records', number(cards['records']), 'Selected sources · full batch'),
                  metric('Missingness · ' + field, number(cards['missingness'], True), 'Weighted n / N · full batch'),
                  metric('Duplicate business keys', number(cards['duplicates'], True), 'After snapshot selection · full batch'),
                  metric('Structural compliance', number(cards['schema'], True), 'Checked snapshot rows · not all domain QC')], className='metrics'),
        html.Div([panel('Missingness by field and source', [graph(fig, 'null-chart')],
                        'Expected source-specific missingness is not automatically an error.'),
                  panel('Historical source-record volume', [graph(volume_fig, 'volume-chart')],
                        f'{start} to {end} · event/observation month, not ingestion time.')], className='two-columns'),
        html.Div([panel('Numeric review flags', [graph(flag_fig, 'outlier-chart')],
                        f'{variable} · {population} · {method} · undefined values stay unavailable.'),
                  panel('Repeated exports and unique records', [graph(replay_fig, 'replay-chart')],
                        'Snapshot rows include reprocessing. Full-batch scope.')], className='two-columns')]
    if 'ingestion_runs' in snapshot.datasets:
        runs = snapshot.frame('ingestion_runs')
        runs = runs[runs.source.isin(sources)].copy()
        runs['period'] = pd.to_datetime(runs.started_at_utc, utc=True).dt.strftime('%Y-%m-%d')
        runs = runs.groupby(['source', 'period'], as_index=False).rows_read.sum()
        health = snapshot.frame('source_health')
        sections.append(html.Div([
            panel('Processed volume by ingestion date', [graph(source_lines(runs, 'rows_read', 'Processed rows',
                'Source: ingestion_runs Gold · selected saved receipts'), 'ingestion-chart')],
                'Independent audit dates · includes unchanged rows and repeated processing; not unique records.'),
            panel('Recorded NWS replay state', [table(health[['source', 'scope', 'namespace',
                'last_successful_query_at_utc', 'coverage_complete', 'health_status']], 'health-table')],
                'Saved replay only. Partial KOKC coverage has no complete-coverage watermark; no live freshness claimed.')],
            className='two-columns'))
    ledger = g[['source', 'metric', 'variable', 'unit', 'population', 'period', 'value',
                'numerator', 'denominator', 'method', 'status']].copy()
    if 'quality_policy' in snapshot.datasets:
        ledger = ledger.merge(snapshot.frame('quality_policy')[['metric', 'threshold_value',
            'threshold_operator', 'policy_status', 'reason']], on='metric', how='left')
    sections.append(panel('Quality ledger', [table(ledger, 'quality-table')],
        'Full batch · technical invariant limits are shown when configured; other metrics are descriptive review indicators without operational acceptance limits.'))
    sections.append(panel('Classroom-style exploratory HTML reports', [html.P(
        'YData Profiling reports generated in Workshop 3 following the instructor notebook. '
        'They describe the recorded Silver review population, not live weather or the newest Gold batch.'),
        html.A('Open station profile HTML', href='/profiles/station', target='_blank', rel='noopener'),
        html.Span(' · '), html.A('Open source-quality profile HTML', href='/profiles/sources',
                               target='_blank', rel='noopener')]))
    return html.Div(sections)


STATION_TITLES = {
    'TMAX': 'Mean daily high',
    'TMIN': 'Mean daily low',
    'PRCP': 'Accumulated precipitation',
}
STATION_COLORS = {'TMAX': '#B95313', 'TMIN': '#5F4795', 'PRCP': '#006B83'}


def narrative_panels(story, start, end, event_type, keyword_key):
    text, tone_counts, trend = tone_summary(story, start, end, event_type)
    terms = selected_keywords(text, keyword_key)
    donut = empty_figure('No narrative coverage for this selection')
    tone_fig = empty_figure('No narrative coverage for this selection')
    if not text.empty:
        donut = go.Figure(go.Pie(labels=list(tone_counts), values=list(tone_counts.values()), hole=.6,
            marker_colors=[TONE_COLORS[t] for t in tone_counts], textinfo='label+percent',
            hovertemplate='%{label}: %{value} narratives<extra></extra>'))
        figure_base(donut, '', 'Source: registered 2021 NOAA narrative Gold · lexical tone only')
        tone_fig = go.Figure(go.Scatter(x=trend.period, y=trend.score, mode='lines+markers',
            customdata=trend[['text_records']], line_color=COLORS[0],
            hovertemplate='%{x}<br>Score %{y:.3f}<br>%{customdata[0]} narratives<extra></extra>'))
        figure_base(tone_fig, 'Weighted mean lexical score', 'Source: narrative Gold · weighted by text_record_count')
        tone_fig.update_yaxes(range=[-1, 1])
    keyword_fig = empty_figure('Choose an available single narrative group')
    if not terms.empty:
        keyword_fig = go.Figure(go.Bar(y=terms.keyword, x=terms.frequency, orientation='h',
            marker_color=terms.tone.map(TONE_COLORS), customdata=terms[['tone', 'mean_keyword_sentiment']],
            hovertemplate='%{y}: %{x} occurrences<br>%{customdata[0]} · score %{customdata[1]:.3f}<extra></extra>'))
        figure_base(keyword_fig, 'Keyword', 'Source: narrative Gold · exact top five within selected group only')
        keyword_fig.update_xaxes(title='Token occurrences', rangemode='tozero')
        keyword_fig.update_yaxes(autorange='reversed')
    return [
        html.Div([panel('Tone of official event narratives', [graph(donut, 'tone-donut')],
                        'Lexical labels describe language in the saved NOAA reports.'),
                  panel('How did narrative tone vary by month?', [graph(tone_fig, 'tone-trend')],
                        'Months with text in the registered 2021 sample.')], className='two-columns'),
        panel('Which words appear in the selected narrative group?', [graph(keyword_fig, 'keyword-chart')],
              'Top five tokens for one month, event type and unit. '
              'Color identifies lexical tone, with the category also available in the tooltip.'),
    ]


def ranking_figure(ranking, event_type):
    if ranking.empty:
        return empty_figure('No NOAA reports in these months')
    colors = [COLORS[0] if event_type in ('__all__', event) else '#8495A6'
              for event in ranking.event_type]
    labels = [f'{event} • selected' if event == event_type else event for event in ranking.event_type]
    fig = go.Figure(go.Bar(x=ranking.record_count.tolist(), y=labels, orientation='h',
                           marker_color=colors, text=ranking.record_count.map('{:,}'.format).tolist(),
                           textposition='auto', hovertemplate='%{y}<br>%{x:,} records<extra></extra>'))
    figure_base(fig, '', 'NOAA Storm Events · all types in the selected months')
    fig.update_xaxes(title='Reported records', rangemode='tozero', tickformat=',d')
    fig.update_yaxes(autorange='reversed', automargin=True)
    return fig


def station_calendar_figure(story, variable):
    months = story[story.source == 'ghcn_daily'].period
    if months.empty:
        return empty_figure('No station history available')
    grid = station_month_grid(story, months.min(), months.max(), variable)
    if grid.empty or grid.isna().all().all():
        return empty_figure('No complete station months available')
    unit = 'mm' if variable == 'PRCP' else '°C'
    values = grid.astype(object).where(grid.notna(), None).values.tolist()
    years = [str(year) for year in grid.index]
    fig = go.Figure(go.Heatmap(
        x=[month_abbr[int(month)] for month in grid.columns], y=years, z=values,
        colorscale='Cividis', zmin=0 if variable == 'PRCP' else None, xgap=2, ygap=2,
        colorbar=dict(title=unit, thickness=12),
        hoverongaps=False, hovertemplate=f'%{{x}} %{{y}}<br>%{{z:.1f}} {unit}<extra></extra>',
    ))
    figure_base(fig, 'Year', 'GHCN-Daily · USW00013967')
    fig.update_xaxes(title='Calendar month', type='category', dtick=1, tickangle=0)
    fig.update_yaxes(type='category', autorange='reversed', dtick=1)
    fig.update_layout(plot_bgcolor='#e8edf2')
    return fig


def station_cards(comparison, variable):
    unit = 'mm' if variable == 'PRCP' else '°C'
    current = comparison['current']
    observed = comparison['current_observed_days']
    expected = comparison['current_expected_days']
    status = comparison['status']
    current_note = 'Will Rogers station · USW00013967'
    if observed and observed < expected:
        current_note += ' · partial coverage'
    value = 'Unavailable' if current is None else f'{current:,.1f} {unit}'
    if status == 'ok':
        delta = f'{comparison["delta"]:+,.1f} {unit}'
        reference = (f'{comparison["reference_start"]} to {comparison["reference_end"]} '
                     f'· {comparison["reference"]:,.1f} {unit}')
        if comparison['percent_delta'] is not None:
            reference += f' · {comparison["percent_delta"]:+.1f}%'
        elif variable == 'PRCP':
            reference += ' · percentage unavailable at 0 mm'
    else:
        delta = 'Unavailable'
        reference = {
            'overlapping_reference': 'Choose up to 12 months for a separate prior-year reference.',
            'unavailable_current': 'No station measurements in the selected months.',
            'incomplete_current': 'The selected months have gaps in station coverage.',
            'unavailable_reference': 'The same months one year earlier are outside the available coverage.',
            'incomplete_reference': 'The same months one year earlier have gaps in station coverage.',
        }.get(status, 'A comparable period is unavailable.')
    coverage = f'{observed:,} / {expected:,}' if expected else 'Unavailable'
    return [
        metric(STATION_TITLES[variable], value, current_note),
        metric('Change from the same months last year', delta, reference),
        metric('Station days measured', coverage, 'Selected variable · measured / calendar days'),
    ]


def storytelling_view(snapshot, error, start, end, event_type, variable, keyword_key):
    if snapshot is None:
        return no_data(error)
    if not start or not end or start > end:
        return html.Div([context(snapshot, error),
                         html.P('Select a valid range of observation months.', className='alert')])

    story = snapshot.frame('storytelling')
    selected = select_months(story, start, end)
    noaa = selected[selected.source == 'noaa_storm_events']
    if event_type != '__all__':
        noaa = noaa[noaa.event_type == event_type]
    event_label = 'All reported types' if event_type == '__all__' else event_type
    count = int(noaa.record_count.sum())
    comparison = station_period_comparison(story, start, end, variable)
    ranking = event_type_ranking(story, start, end)

    months = pd.period_range(start, end, freq='M').astype(str)
    month_ticks = dict(type='date', tick0=f'{start}-01', tickformat='%b %Y',
                       dtick='M1' if len(months) <= 12 else 'M6')
    events = noaa.groupby('period').record_count.sum().reindex(months)
    # A missing monthly aggregate does not establish a zero for the selected event type.
    event_fig = empty_figure('No NOAA reports for this selection')
    if not noaa.empty:
        event_fig = go.Figure(go.Bar(x=months.tolist(), y=events.tolist(), marker_color=COLORS[0],
                                      hovertemplate='%{x}<br>%{y:,} records<extra></extra>'))
        figure_base(event_fig, 'Reported records', 'NOAA Storm Events · Oklahoma')
        event_fig.update_xaxes(title='Event month', **month_ticks)
        event_fig.update_yaxes(rangemode='tozero', tickformat=',d')

    station = station_series(story, start, end, variable)
    unit = 'mm' if variable == 'PRCP' else '°C'
    station_name = 'Monthly precipitation' if variable == 'PRCP' else STATION_TITLES[variable]
    station_fig = empty_figure('No station data for this selection')
    if not station.empty:
        values = station.set_index('period').value.reindex(months)
        station_fig = go.Figure(go.Scatter(
            x=months.tolist(), y=values.tolist(), mode='lines+markers', name=station_name,
            line_color=STATION_COLORS[variable], connectgaps=False,
            hovertemplate=f'%{{x|%b %Y}}<br>%{{y:.1f}} {unit}<extra></extra>'))
        figure_base(station_fig, f'{station_name} ({unit})', 'GHCN-Daily · USW00013967')
        station_fig.update_xaxes(title='Observation month', **month_ticks)
        if variable == 'PRCP':
            station_fig.update_yaxes(rangemode='tozero')

    volume = selected.groupby(['source', 'period'], as_index=False).record_count.sum()
    source_chart = source_lines(volume, 'record_count', 'Source records', 'Weather Gold · reported record volumes')
    reported = f'{count:,} reported event records' if count else 'No matching reports in Gold'
    return html.Div([
        context(snapshot, error) if error else None,
        html.Div([html.H2(f'{start} to {end}'), html.Span('Historical observations', className='status-badge')],
                 className='business-selection'),
        html.Div([metric('NOAA reported records', number(count) if count else 'Unavailable', event_label),
                  *station_cards(comparison, variable)], className='metrics'),
        html.Section([
            html.H2('What was reported in Oklahoma?'),
            html.P(f'{reported} · {event_label}. A storm can generate multiple source records.',
                   className='business-caption'),
            html.Div([
                panel('Reported activity by month', [graph(event_fig, 'event-chart')],
                      'Months without a matching report have no bar.'),
                panel('Most reported event types', [graph(ranking_figure(ranking, event_type), 'event-ranking')],
                      'Up to eight types across all NOAA reports in the selected months.'),
            ], className='two-columns'),
        ], className='business-section'),
        html.Section([
            html.H2('What did the station measure?'),
            html.P('Will Rogers station · USW00013967. These readings describe the station site.',
                   className='business-caption'),
            html.Div([
                panel('Station measurements by month', [graph(station_fig, 'station-chart')],
                      'Observed totals for rain and means of daily values for temperature.'),
                panel('Seasonal context across years', [graph(station_calendar_figure(story, variable),
                                                            'station-heatmap')],
                      'Full station history for the selected variable. Blank cells have incomplete or unavailable coverage.'),
            ], className='two-columns'),
        ], className='business-section'),
        panel('How should we interpret these results?', [
            html.P('NOAA reports statewide activity. GHCN measurements provide local context for the station. '
                   'Use coverage and comparable months when investigating unusual readings.'),
            html.P('Historical patterns are not forecasts. Refer to official NWS products for current conditions and alerts.'),
        ], class_name='business-interpretation'),
        html.Details([html.Summary('NOAA narratives and keywords · registered 2021 sample'),
                      *narrative_panels(story, start, end, event_type, keyword_key)],
                     className='panel business-detail'),
        html.Details([html.Summary('Source coverage and Gold publication'),
                      panel('Source record volumes', [graph(source_chart, 'source-chart')],
                            'The two sources count different record types. This chart follows the month filters.'),
                      context(snapshot, None)], className='panel business-detail'),
    ])
