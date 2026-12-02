"""Historical business metrics reconciled against the verified Gold snapshot."""
from pathlib import Path
import sys
import unittest

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dashboard.analytics import event_type_ranking, station_month_grid, station_period_comparison
from dashboard.data import create_store


class BusinessAnalyticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        store = create_store()
        store.refresh()
        cls.story = store.snapshot.frame('storytelling')

    def test_report_ranking_reconciles_with_filtered_noaa_groups(self):
        ranking = event_type_ranking(self.story, '2025-04', '2025-06')
        self.assertEqual(list(ranking[['event_type', 'record_count']].itertuples(index=False, name=None)), [
            ('Hail', 675), ('Thunderstorm Wind', 406), ('Tornado', 94), ('Flash Flood', 93),
            ('Flood', 27), ('High Wind', 13), ('Drought', 9), ('Funnel Cloud', 1),
        ])

    def test_rain_totals_compare_same_three_months_in_previous_year(self):
        result = station_period_comparison(self.story, '2025-04', '2025-06', 'PRCP')
        self.assertEqual(result['status'], 'ok')
        self.assertEqual((result['reference_start'], result['reference_end']), ('2024-04', '2024-06'))
        self.assertEqual(result['current_observed_days'], result['current_expected_days'])
        self.assertEqual(result['reference_observed_days'], result['reference_expected_days'])
        self.assertEqual(result['current_expected_days'], 91)
        self.assertAlmostEqual(result['current'], 650.5)
        self.assertAlmostEqual(result['reference'], 271.7)
        self.assertAlmostEqual(result['delta'], 378.8)
        self.assertAlmostEqual(result['percent_delta'], 139.41847626)

    def test_temperature_uses_daily_weights_including_leap_day(self):
        story = self.story.copy()
        tmax = story.source.eq('ghcn_daily') & story.event_type.eq('TMAX')
        for period, mean in [('2024-01', 10.0), ('2024-02', 20.0), ('2025-01', 11.0), ('2025-02', 21.0)]:
            story.loc[tmax & story.period.eq(period), 'mean_value'] = mean
        result = station_period_comparison(story, '2025-01', '2025-02', 'TMAX')
        self.assertEqual(result['status'], 'ok')
        self.assertEqual(result['unit'], 'degC')
        self.assertEqual(result['current_observed_days'], 59)
        self.assertEqual(result['reference_observed_days'], 60)
        self.assertAlmostEqual(result['current'], (31 * 11 + 28 * 21) / 59)
        self.assertAlmostEqual(result['reference'], (31 * 10 + 29 * 20) / 60)
        self.assertAlmostEqual(result['delta'], (31 * 11 + 28 * 21) / 59 - (31 * 10 + 29 * 20) / 60)
        self.assertIsNone(result['percent_delta'])

    def test_partial_month_hides_grid_cell_and_selected_total(self):
        story = self.story.copy()
        partial = story.source.eq('ghcn_daily') & story.event_type.eq('PRCP') & story.period.eq('2025-05')
        story.loc[partial, 'measured_count'] -= 1
        grid = station_month_grid(story, '2025-04', '2025-06', 'PRCP')
        self.assertTrue(pd.isna(grid.at[2025, 3]))
        self.assertAlmostEqual(grid.at[2025, 4], 318.7)
        self.assertTrue(pd.isna(grid.at[2025, 5]))
        result = station_period_comparison(story, '2025-04', '2025-06', 'PRCP')
        self.assertEqual(result['status'], 'incomplete_current')
        self.assertEqual(result['current_observed_days'], 90)
        self.assertEqual(result['current_expected_days'], 91)
        self.assertIsNone(result['current'])
        self.assertIsNone(result['delta'])

    def test_empty_or_incomplete_reference_preserves_selected_value(self):
        result = station_period_comparison(self.story, '2021-01', '2021-01', 'PRCP')
        self.assertEqual(result['status'], 'unavailable_reference')
        self.assertAlmostEqual(result['current'], 41.1)
        self.assertIsNone(result['delta'])
        missing = (self.story.source.eq('ghcn_daily') & self.story.event_type.eq('PRCP')
                   & self.story.period.eq('2024-05'))
        partial = station_period_comparison(self.story[~missing], '2025-04', '2025-06', 'PRCP')
        self.assertEqual(partial['status'], 'incomplete_reference')
        self.assertEqual(partial['reference_observed_days'], 60)
        self.assertEqual(partial['reference_expected_days'], 91)
        self.assertAlmostEqual(partial['current'], 650.5)
        self.assertIsNone(partial['reference'])
        self.assertIsNone(partial['delta'])

    def test_long_selection_reports_current_without_overlapping_delta(self):
        result = station_period_comparison(self.story, '2021-01', '2025-12', 'PRCP')
        self.assertEqual(result['status'], 'overlapping_reference')
        self.assertAlmostEqual(result['current'], 4373.7)
        self.assertEqual(result['current_expected_days'], 1826)
        self.assertIsNone(result['reference'])
        self.assertIsNone(result['delta'])

    def test_zero_rain_reference_still_supports_absolute_delta(self):
        story = self.story.copy()
        reference = (story.source.eq('ghcn_daily') & story.event_type.eq('PRCP')
                     & story.period.between('2024-04', '2024-06'))
        story.loc[reference, 'precipitation_total_mm'] = 0.0
        result = station_period_comparison(story, '2025-04', '2025-06', 'PRCP')
        self.assertEqual(result['status'], 'ok')
        self.assertEqual(result['reference'], 0.0)
        self.assertAlmostEqual(result['delta'], 650.5)
        self.assertIsNone(result['percent_delta'])


if __name__ == '__main__':
    unittest.main()
