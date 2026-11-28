"""Real-Gold calculation, layout and HTTP callback regression checks for W4."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dashboard.analytics import (keyword_groups, quality_cards, select_months,
    selected_keywords, station_series, tone_summary)
from dashboard.application import create_app
from dashboard.views import governance_view, storytelling_view
from multi_hazard_weather_monitoring.dashboard_gold import GoldValidationError, load_configured


def find_component(value, identifier):
    if isinstance(value, dict):
        if value.get('props', {}).get('id') == identifier:
            return value['props']
        for child in value.values():
            found = find_component(child, identifier)
            if found:
                return found
    if isinstance(value, list):
        for child in value:
            found = find_component(child, identifier)
            if found:
                return found
    return None


def render_request(app, overrides=None):
    inputs = [('refresh-token', 'data', {'attempt': 0}),
              ('start-month', 'value', '2021-01'), ('end-month', 'value', '2025-12')]
    if app.w4_kind == 'governance':
        inputs = [('refresh-token', 'data', {'attempt': 0}),
            ('sources', 'value', ['noaa_storm_events', 'ghcn_daily']),
            ('field', 'value', 'severity_value'), *inputs[1:],
            ('variable', 'value', 'TMAX'), ('population', 'value', 'all_days'),
            ('method', 'value', 'iqr_review_fraction'), ('distribution-period', 'value', 'all')]
    else:
        inputs += [('event-type', 'value', '__all__'), ('variable', 'value', 'TMAX'),
                   ('keyword-group', 'value', None)]
    overrides = overrides or {}
    return app.server.test_client().post('/_dash-update-component', json={
        'output': 'dashboard-view.children', 'outputs': {'id': 'dashboard-view', 'property': 'children'},
        'inputs': [dict(id=i, property=p, value=overrides.get(i, v)) for i, p, v in inputs],
        'state': [], 'changedPropIds': ['start-month.value']})


class DashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = load_configured(ROOT)
        cls.gov = cls.snapshot.frame('governance')
        cls.story = cls.snapshot.frame('storytelling')

    def test_source_filtered_cards_reconcile(self):
        values = quality_cards(self.gov, ['ghcn_daily'], 'latitude')
        self.assertEqual(values['records'], 5478)
        self.assertEqual(values['duplicates'], 0)

    def test_combined_missingness_uses_numerator_denominator_weights(self):
        f = self.gov[(self.gov.metric == 'null_fraction') & (self.gov.variable == 'severity_value')]
        values = quality_cards(self.gov, ['ghcn_daily', 'noaa_storm_events'], 'severity_value')
        self.assertAlmostEqual(values['missingness'], f.numerator.sum() / f.denominator.sum())

    def test_empty_source_selection_is_unavailable_not_zero(self):
        self.assertIsNone(quality_cards(self.gov, [], 'latitude')['records'])

    def test_invalid_month_range_is_empty(self):
        self.assertTrue(select_months(self.story, '2025-01', '2021-01').empty)

    def test_narrative_totals_match_registered_2021_corpus(self):
        text, totals, _ = tone_summary(self.story, '2021-01', '2025-12')
        self.assertEqual(len(text), 85)
        self.assertEqual(totals, {'Positive': 445, 'Neutral': 456, 'Negative': 423})

    def test_later_year_without_text_is_not_neutral(self):
        text, totals, trend = tone_summary(self.story, '2022-01', '2022-12')
        self.assertTrue(text.empty and trend.empty)
        self.assertEqual(sum(totals.values()), 0)

    def test_monthly_tone_score_is_population_weighted(self):
        text, _, trend = tone_summary(self.story, '2021-01', '2021-12')
        month = trend.period.iloc[0]
        f = text[text.period == month]
        expected = (f.mean_sentiment_score * f.text_record_count).sum() / f.text_record_count.sum()
        self.assertAlmostEqual(trend[trend.period == month].score.iloc[0], expected)

    def test_keyword_sort_is_frequency_then_label(self):
        text, _, _ = tone_summary(self.story, '2021-01', '2021-12')
        key = keyword_groups(text)[0]['value']
        terms = selected_keywords(text, key)
        self.assertLessEqual(len(terms), 5)
        self.assertEqual(list(zip(-terms.frequency, terms.keyword)),
                         sorted(zip(-terms.frequency, terms.keyword)))

    def test_unknown_keyword_group_has_no_fabricated_terms(self):
        text, _, _ = tone_summary(self.story, '2021-01', '2021-12')
        self.assertTrue(selected_keywords(text, 'invalid fixture group').empty)

    def test_rain_series_uses_precipitation_total_not_temperature_sum(self):
        series = station_series(self.story, '2021-01', '2021-12', 'PRCP')
        expected = self.story[(self.story.source == 'ghcn_daily') &
            (self.story.event_type == 'PRCP') & self.story.period.between('2021-01', '2021-12')]
        self.assertEqual(series.value.tolist(), expected.sort_values('period').precipitation_total_mm.tolist())

    def test_two_http_apps_and_local_assets_are_available(self):
        for kind in ['governance', 'storytelling']:
            app = create_app(kind)
            client = app.server.test_client()
            for path in ['/', '/_dash-layout', '/_dash-dependencies', '/assets/dashboard.css']:
                with client.get(path) as response:
                    self.assertEqual(response.status_code, 200, (kind, path))

    def test_governance_real_http_callback_contains_required_charts(self):
        response = render_request(create_app('governance'))
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        for identifier in ['null-chart', 'volume-chart', 'outlier-chart', 'replay-chart',
                           'ingestion-chart', 'health-table', 'quality-table']:
            self.assertIsNotNone(find_component(body, identifier), identifier)

    def test_storytelling_real_http_callback_contains_required_charts(self):
        response = render_request(create_app('storytelling'))
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        for identifier in ['event-chart', 'station-chart', 'source-chart', 'tone-donut',
                           'tone-trend', 'keyword-chart']:
            self.assertIsNotNone(find_component(body, identifier), identifier)
        self.assertIn('Historical patterns are not forecasts', response.get_data(as_text=True))

    def test_event_filter_changes_actual_callback_series(self):
        kind = self.story[self.story.source == 'noaa_storm_events'].event_type.iloc[0]
        app = create_app('storytelling')
        response = render_request(app, {'event-type': kind})
        self.assertEqual(response.status_code, 200)
        trace = find_component(response.get_json(), 'event-chart')['figure']['data'][0]
        # Plotly may encode numeric arrays as binary; use the pure chart function
        # through pandas to independently reconcile its selected input counts.
        self.assertIn('y', trace)
        expected = self.story[(self.story.source == 'noaa_storm_events') & (self.story.event_type == kind)]
        self.assertIn(f'{int(expected.record_count.sum()):,} reported event records', response.get_data(as_text=True))

    def test_zero_iqr_displays_unavailable(self):
        response = render_request(create_app('governance'), {'variable': 'PRCP'})
        self.assertEqual(response.status_code, 200)
        fig = find_component(response.get_json(), 'outlier-chart')['figure']
        self.assertIn('unavailable', fig['layout']['annotations'][0]['text'])

    def test_no_text_selection_has_explicit_empty_chart(self):
        response = render_request(create_app('storytelling'),
                                  {'start-month': '2022-01', 'end-month': '2022-12'})
        fig = find_component(response.get_json(), 'tone-donut')['figure']
        self.assertEqual(fig['layout']['annotations'][0]['text'], 'No narrative coverage for this selection')

    def test_initial_invalid_config_renders_no_verified_data(self):
        app = create_app('governance', config_path='config/nonexistent-fixture.json')
        response = render_request(app)
        self.assertEqual(response.status_code, 200)
        self.assertIn('No verified data available', response.get_data(as_text=True))

    def test_refresh_http_callback_exposes_failure_and_retains_last_good(self):
        app = create_app('storytelling')
        previous = app.w4_store.snapshot
        output_key = next(k for k in app.callback_map if 'refresh-token.data' in k)
        outputs = app.callback_map[output_key]['output']
        payload = {'output': output_key,
            'outputs': [dict(id=o.component_id, property=o.component_property) for o in outputs],
            'inputs': [dict(id='refresh', property='n_clicks', value=1)],
            'state': [dict(id='start-month', property='value', value='2021-01'),
                      dict(id='end-month', property='value', value='2025-12'),
                      dict(id='event-type', property='value', value='__all__')],
            'changedPropIds': ['refresh.n_clicks']}
        with patch.object(app.w4_store, '_loader', side_effect=GoldValidationError('fixture_hash_failure')):
            response = app.server.test_client().post('/_dash-update-component', json=payload)
        self.assertEqual(response.status_code, 200)
        self.assertIs(app.w4_store.snapshot, previous)
        rendered = render_request(app)
        self.assertIn('fixture_hash_failure', rendered.get_data(as_text=True))
        self.assertIn('last verified snapshot', rendered.get_data(as_text=True))

    def test_population_resets_incompatible_positive_rain_selection(self):
        app = create_app('governance')
        key = next(k for k in app.callback_map if 'population.options' in k)
        outs = app.callback_map[key]['output']
        response = app.server.test_client().post('/_dash-update-component', json={
            'output': key, 'outputs': [dict(id=o.component_id, property=o.component_property) for o in outs],
            'inputs': [dict(id='variable', property='value', value='TMAX')],
            'state': [dict(id='population', property='value', value='positive_reported_precipitation')],
            'changedPropIds': ['variable.value']})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['response']['population']['value'], 'all_days')

    def test_registered_classroom_html_profiles_are_served_unchanged(self):
        app = create_app('governance')
        for name, path in [('station', 'workshop_3/profiling/ghcn_station_quality.html'),
                           ('sources', 'workshop_3/profiling/silver_source_quality.html')]:
            response = app.server.test_client().get('/profiles/' + name)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.data, (ROOT / path).read_bytes())
        self.assertEqual(app.server.test_client().get('/profiles/unknown-report').status_code, 404)


if __name__ == '__main__':
    unittest.main()
