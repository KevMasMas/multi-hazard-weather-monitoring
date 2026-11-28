"""Small, testable chart calculations on validated Gold DataFrames only."""
import json

import pandas as pd

SOURCE_LABELS = {'noaa_storm_events': 'NOAA Storm Events', 'ghcn_daily': 'GHCN-Daily'}
TONE_COLORS = {'Positive': '#009E73', 'Neutral': '#777777', 'Negative': '#D55E00'}


def select_months(frame, start, end):
    if not start or not end or start > end:
        return frame.iloc[0:0].copy()
    return frame[frame.period.between(start, end)].copy()


def ratio(frame):
    if frame.empty or frame.denominator.isna().any() or frame.numerator.isna().any():
        return None
    denominator = float(frame.denominator.sum())
    return float(frame.numerator.sum()) / denominator if denominator > 0 else None


def quality_cards(governance, sources, field):
    g = governance[governance.source.isin(sources or [])]
    unique = g[g.metric == 'unique_records']
    return {'records': None if unique.empty else int(unique.value.sum()),
            'missingness': ratio(g[(g.metric == 'null_fraction') & (g.variable == field)]),
            'duplicates': ratio(g[g.metric == 'canonical_duplicate_key_fraction']),
            'schema': ratio(g[g.metric == 'schema_compliance_fraction'])}


def tone_summary(story, start, end, event_type='__all__'):
    text = select_months(story, start, end)
    text = text[(text.source == 'noaa_storm_events') & (text.text_record_count.fillna(0) > 0)]
    if event_type != '__all__':
        text = text[text.event_type == event_type]
    totals = {label: int(text[column].sum()) for label, column in
              [('Positive', 'positive_count'), ('Neutral', 'neutral_count'), ('Negative', 'negative_count')]}
    if text.empty:
        return text, totals, pd.DataFrame(columns=['period', 'score', 'text_records'])
    text = text.assign(weighted_score=text.mean_sentiment_score * text.text_record_count)
    trend = text.groupby('period', as_index=False).agg(
        weighted_score=('weighted_score', 'sum'), text_records=('text_record_count', 'sum'))
    trend['score'] = trend.weighted_score / trend.text_records
    return text, totals, trend


def keyword_groups(text):
    options = []
    rows = text[text.top_keywords_json.notna()].sort_values(['period', 'event_type'], kind='stable')
    for row in rows.itertuples():
        unit = None if pd.isna(row.severity_unit) else row.severity_unit
        key = json.dumps([row.period, row.event_type, unit])
        options.append({'label': f'{row.period} · {row.event_type} · {unit or "no magnitude unit"}',
                        'value': key})
    return options


def selected_keywords(text, key):
    if key not in {o['value'] for o in keyword_groups(text)}:
        return pd.DataFrame(columns=['keyword', 'frequency', 'mean_keyword_sentiment', 'tone'])
    period, event_type, unit = json.loads(key)
    rows = text[(text.period == period) & (text.event_type == event_type)]
    rows = rows[rows.severity_unit.isna() if unit is None else rows.severity_unit.eq(unit)]
    if len(rows) != 1:
        return pd.DataFrame(columns=['keyword', 'frequency', 'mean_keyword_sentiment', 'tone'])
    terms = pd.DataFrame(json.loads(rows.top_keywords_json.iloc[0]))
    if terms.empty:
        return pd.DataFrame(columns=['keyword', 'frequency', 'mean_keyword_sentiment', 'tone'])
    terms['tone'] = terms.mean_keyword_sentiment.map(
        lambda v: 'Positive' if v >= .05 else 'Negative' if v <= -.05 else 'Neutral')
    return terms.sort_values(['frequency', 'keyword'], ascending=[False, True])


def station_series(story, start, end, variable):
    selected = select_months(story, start, end)
    selected = selected[(selected.source == 'ghcn_daily') & (selected.event_type == variable)]
    if selected.empty:
        return pd.DataFrame(columns=['period', 'value', 'unit'])
    # Only compatible source/station/variable/unit groups may be combined.
    if selected.station.nunique() != 1 or selected.severity_unit.nunique() != 1:
        raise ValueError('incompatible_station_population')
    if variable == 'PRCP':
        return selected.rename(columns={'precipitation_total_mm': 'value', 'severity_unit': 'unit'})[
            ['period', 'value', 'unit']].sort_values('period')
    return selected.rename(columns={'mean_value': 'value', 'severity_unit': 'unit'})[
        ['period', 'value', 'unit']].sort_values('period')
