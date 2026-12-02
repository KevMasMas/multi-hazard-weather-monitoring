"""Small, testable chart calculations on validated Gold DataFrames only."""
import json
from math import isfinite

import pandas as pd

SOURCE_LABELS = {'noaa_storm_events': 'NOAA Storm Events', 'ghcn_daily': 'GHCN-Daily'}
TONE_COLORS = {'Positive': '#0072B2', 'Neutral': '#777777', 'Negative': '#B95313'}
STATION_METRICS = {
    'PRCP': ('precipitation_total_mm', 'mm'),
    'TMAX': ('mean_value', 'degC'),
    'TMIN': ('mean_value', 'degC'),
}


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


def event_type_ranking(story, start, end, limit=8):
    """Rank NOAA reports across types in the selected date window."""
    selected = select_months(story, start, end)
    noaa = selected[selected.source == 'noaa_storm_events']
    counts = noaa.groupby('event_type', as_index=False).record_count.sum()
    return counts.sort_values(['record_count', 'event_type'], ascending=[False, True]).head(limit)


def _month_range(start, end):
    if start and end and start <= end:
        try:
            return pd.period_range(start, end, freq='M')
        except ValueError:
            pass
    return pd.PeriodIndex([], freq='M')


def _station_month_values(story, months, variable):
    # Each Gold row represents one station, calendar month, variable and unit.
    columns = ['station', 'value', 'record_count', 'measured_count', 'observed_dates']
    if variable not in STATION_METRICS or months.empty:
        return pd.DataFrame(index=months, columns=columns)

    value_column, unit = STATION_METRICS[variable]
    rows = story[story.source.eq('ghcn_daily') & story.event_type.eq(variable)
                 & story.period.isin(months.astype(str))]
    if (rows.empty or rows.station.isna().any() or rows.station.nunique() != 1
            or not rows.severity_unit.eq(unit).all() or rows.period.duplicated().any()):
        return pd.DataFrame(index=months, columns=columns)

    result = rows.rename(columns={value_column: 'value'})[columns].copy()
    result.index = pd.PeriodIndex(rows.period, freq='M')
    result['value'] = result.value.where(result.value.map(lambda value: pd.notna(value) and isfinite(value)))
    return result.reindex(months)


def _complete_station_months(values):
    expected_days = values.index.days_in_month
    return (values.value.notna() & values.record_count.eq(expected_days)
            & values.measured_count.eq(expected_days) & values.observed_dates.eq(expected_days))


def station_month_grid(story, start, end, variable):
    """Return year × month values with unavailable and incomplete cells empty."""
    months = _month_range(start, end)
    if months.empty:
        return pd.DataFrame(columns=range(1, 13), dtype=float)

    values = _station_month_values(story, months, variable)
    complete = values.value.where(_complete_station_months(values)).astype(float)
    complete.index = pd.MultiIndex.from_arrays([months.year, months.month], names=['year', 'month'])
    return complete.unstack('month').reindex(columns=range(1, 13))


def _station_window(story, months, variable):
    values = _station_month_values(story, months, variable)
    # Distinct reported dates alone can include days with a missing measurement.
    # Subtract unmeasured records to retain a conservative count for partial months.
    days = (values.observed_dates - (values.record_count - values.measured_count)).clip(lower=0)
    days = int(days.where(values.value.notna()).sum())
    stations = values.station.dropna().unique()
    station = stations[0] if len(stations) == 1 else None
    if values.value.isna().all():
        return None, days, station, 'unavailable'
    if not _complete_station_months(values).all():
        return None, days, station, 'incomplete'

    if variable == 'PRCP':
        return float(values.value.sum()), days, station, 'ok'
    weighted_mean = (values.value * values.measured_count).sum() / values.measured_count.sum()
    return float(weighted_mean), days, station, 'ok'


def station_period_comparison(story, start, end, variable):
    """Compare complete station windows to the same calendar months a year earlier."""
    months = _month_range(start, end)
    reference_months = months - 12
    current, current_days, station, current_status = _station_window(story, months, variable)
    result = {
        'current': current,
        'reference': None,
        'delta': None,
        'percent_delta': None,
        'unit': STATION_METRICS.get(variable, (None, None))[1],
        'reference_start': None if months.empty else str(reference_months[0]),
        'reference_end': None if months.empty else str(reference_months[-1]),
        'current_observed_days': current_days,
        'current_expected_days': int(sum(months.days_in_month)),
        'reference_observed_days': None,
        'reference_expected_days': None,
        'status': f'{current_status}_current' if current_status != 'ok' else 'ok',
    }
    if current_status != 'ok':
        return result
    if len(months) > 12:
        result['status'] = 'overlapping_reference'
        return result

    reference, reference_days, reference_station, reference_status = _station_window(
        story, reference_months, variable)
    result['reference_expected_days'] = int(sum(reference_months.days_in_month))
    if reference_station is not None and reference_station != station:
        result['status'] = 'unavailable_reference'
        return result

    result['reference_observed_days'] = reference_days
    if reference_status != 'ok':
        result['status'] = f'{reference_status}_reference'
        return result

    result['reference'] = reference
    result['delta'] = current - reference
    if variable == 'PRCP' and reference > 0:
        result['percent_delta'] = (current - reference) / reference * 100
    return result
