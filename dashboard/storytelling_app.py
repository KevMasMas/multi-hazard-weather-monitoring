"""Independent functional dashboard: python dashboard/storytelling_app.py."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from dashboard.application import create_app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8051)
    parser.add_argument('--config', default='config/workshop4_dashboard.json')
    args = parser.parse_args()
    app = create_app('storytelling', config_path=args.config)
    app.run(host=args.host, port=args.port, debug=False, use_reloader=False)


if __name__ == '__main__':
    main()
