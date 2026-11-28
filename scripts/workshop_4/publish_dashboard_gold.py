"""Publish recorded dashboard context from local checksum-registered evidence."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'src'))
from multi_hazard_weather_monitoring.dashboard_publication import publish_context


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', default='config/workshop4_gold.json')
    args = parser.parse_args()
    path, snapshot = publish_context(ROOT, args.config)
    print(json.dumps({'manifest': path.relative_to(ROOT).as_posix(),
        'batch_id': snapshot.batch_id, 'schema': snapshot.schema_version,
        'rows': {name: len(snapshot.frame(name)) for name in snapshot.datasets}}, indent=2))


if __name__ == '__main__':
    main()
