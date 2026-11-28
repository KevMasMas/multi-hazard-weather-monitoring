"""Shared data-access entry point for both planned Dash applications.

Call store.refresh(); render store.last_error on failure and the last verified
batch identity on success. This module starts no service and makes no API calls.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from multi_hazard_weather_monitoring.dashboard_gold import SnapshotStore, load_configured


def create_store(root=ROOT, config_path='config/workshop4_dashboard.json'):
    return SnapshotStore(lambda: load_configured(root, config_path))
