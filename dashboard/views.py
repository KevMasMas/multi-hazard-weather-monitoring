"""Audience-specific views; only validated Gold frames enter these functions."""
from dash import html
import pandas as pd
import plotly.graph_objects as go

from dashboard.analytics import (SOURCE_LABELS, TONE_COLORS, quality_cards, select_months,
                                station_series, tone_summary, selected_keywords)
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


def storytelling_view(snapshot, error, start, end, event_type, variable, keyword_key):
    if snapshot is None:
        return no_data(error)
    story = snapshot.frame('storytelling')
    selected = select_months(story, start, end)
    noaa = selected[selected.source == 'noaa_storm_events']
    if event_type != '__all__':
        noaa = noaa[noaa.event_type == event_type]
    station = station_series(story, start, end, variable)
    text, tone_counts, trend = tone_summary(story, start, end, event_type)
    terms = selected_keywords(text, keyword_key)
    events = noaa.groupby('period', as_index=False).record_count.sum()
    events['source'] = 'noaa_storm_events'
    event_fig = source_lines(events, 'record_count', 'Reported event records',
                             'Source: NOAA Gold · statewide records, not independent storms')
    station_fig = empty_figure('No station data for this selection')
    if len(station):
        station_fig = go.Figure(go.Scatter(x=station.period, y=station.value, mode='lines+markers',
            line_color=COLORS[1], name=variable))
        figure_base(station_fig, f'{variable} ({station.unit.iloc[0]})', 'Source: GHCN Gold · USW00013967 only')
    comparison = selected.groupby(['source', 'period'], as_index=False).record_count.sum()
    comp_fig = source_lines(comparison, 'record_count', 'Source records',
                            'Source: weather Gold · different populations, not relative hazard intensity')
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
    count = int(noaa.record_count.sum())
    summary = (f'In {start} to {end}, the selected NOAA view contains {count:,} reported event records. '
        f'The selected narrative view covers {int(text.text_record_count.sum()):,} texts. '
        'Station measurements describe USW00013967 only. These views show historical patterns and '
        'associations; they do not establish causes, present-day conditions or forecasts.')
    return html.Div([context(snapshot, error),
        html.Div([metric('NOAA reported records', number(count) if len(noaa) else 'No matching data', 'Selected months and event type'),
            metric('Station scope', 'USW00013967', f'{variable} · station-only measurements'),
            metric('Narratives in selection', number(int(text.text_record_count.sum())) if len(text) else 'Unavailable', 'Registered NOAA 2021 text only'),
            metric('Analysis scope', 'Historical', 'NOAA records and USW00013967 station measurements')], className='metrics'),
        html.Div([panel('What was reported over time?', [graph(event_fig, 'event-chart')],
                        f'{start} to {end} · {event_type if event_type != "__all__" else "all available NOAA types"}'),
                  panel('Station measurements through the observed years', [graph(station_fig, 'station-chart')],
                        'Temperature: monthly mean. Rain: monthly reported precipitation total.')], className='two-columns'),
        panel('How do the source record volumes compare?', [graph(comp_fig, 'source-chart')],
              'Both sources · selected months; NOAA event-type filter does not alter this source-coverage comparison.'),
        html.Div([panel('Tone of official event narratives', [graph(donut, 'tone-donut')],
                        'Positive / neutral / negative words do not measure weather severity or public opinion.'),
                  panel('How does narrative tone vary by month?', [graph(tone_fig, 'tone-trend')],
                        'Only groups with actual text; months without text are unavailable, not neutral.')], className='two-columns'),
        panel('Which words appear in the selected narrative group?', [graph(keyword_fig, 'keyword-chart')],
              'Single month/type/unit group · color indicates associated lexical tone: green positive, gray neutral, red-orange negative.'),
        panel('What do these observations tell us?', [html.P(summary), html.P(
            'Review source coverage, unusual observations and missing components before interpreting patterns. '
            'No automated emergency recommendation is generated.')], 'Descriptive context and exploratory diagnostic interpretation.'),
        panel('Predictive perspective and limitations', [html.P(
            'This system does not forecast future weather hazards. Historical seasonal patterns provide context '
            'for interpreting observed conditions. Historical patterns are not forecasts. No trained prediction '
            'model or operational warning is represented in these views.'),
            html.P('The displayed results cover recorded historical observations. Station averages describe '
                     'USW00013967; these aggregate views do not calculate county risk, a Compound Hazard Index '
                     'or live-condition anomalies.')])])
