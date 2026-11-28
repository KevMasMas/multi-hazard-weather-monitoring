"""Run W4 regression checks and register app/browser evidence, without live APIs."""
from datetime import datetime, timezone
import hashlib
import argparse
import importlib.metadata
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'src'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--evidence-dir', default='workshop_4/evidence/dashboards_20261127')
    parser.add_argument('--screenshots', default='workshop_4/screenshots')
    args = parser.parse_args()
    suite = unittest.defaultTestLoader.discover(str(ROOT / 'tests'), pattern='test_workshop4*.py')
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    previous = json.loads((ROOT / 'workshop_3/evidence/eda_20261124/final_review.json').read_text())
    for name, expected in previous['artifacts'].items():
        if sha(ROOT / name) != expected:
            raise RuntimeError('prior_workshop_artifact_changed: ' + name)
    files = list((ROOT / 'dashboard').glob('*.py')) + list((ROOT / 'dashboard/assets').glob('*.css'))
    files += [ROOT / 'tests/test_workshop4_dashboards.py', ROOT / 'tests/test_workshop4_gold.py',
        ROOT / 'src/multi_hazard_weather_monitoring/dashboard_gold.py',
        ROOT / 'src/multi_hazard_weather_monitoring/dashboard_publication.py',
        ROOT / 'requirements-workshop4.txt', Path(__file__)]
    out = (ROOT / args.evidence_dir).resolve()
    if not out.is_relative_to((ROOT / 'workshop_4/evidence').resolve()):
        raise ValueError('Evidence outside W4')
    out.mkdir(parents=True, exist_ok=True)
    browser = out / 'browser_review.json'
    if browser.exists():
        review = json.loads(browser.read_text())
        for name in ['governance', 'storytelling']:
            size = review['desktop'][name]
            assert size['width'] == 1920 and size['height'] == 1080
            assert size['scrollWidth'] == size['clientWidth']
            assert all(h >= 320 for h in size['chartHeights'])
            assert review['console_errors'][name] == []
        files.append(browser)
        files += sorted((ROOT / args.screenshots).glob('*.jpg'))
    receipt = dict(executed_at_utc=datetime.now(timezone.utc).isoformat(),
        tests_run=result.testsRun, failures=len(result.failures), errors=len(result.errors),
        skipped=len(result.skipped), suites=['test_workshop4_gold.py', 'test_workshop4_dashboards.py'],
        python_version=sys.version.split()[0],
        packages={n: importlib.metadata.version(n) for n in
                  ['dash', 'plotly', 'dash-bootstrap-components', 'pandas', 'pyarrow']},
        browser_evidence_present=browser.exists(), w3_artifacts_unchanged=len(previous['artifacts']),
        source_and_artifact_sha256={p.relative_to(ROOT).as_posix(): sha(p) for p in files},
        weather_api_requests=0,
        limitations=['Saved historical/replay Gold; current/county/CHI still pending.',
                     'See separately recorded integration/browser/source-export evidence.'])
    (out / 'tests_and_artifacts.json').write_text(json.dumps(receipt, indent=2) + '\n',
                                               encoding='utf-8', newline='\n')
    print(json.dumps({k: receipt[k] for k in ['tests_run', 'failures', 'errors', 'skipped',
                                           'packages', 'browser_evidence_present', 'w3_artifacts_unchanged']}))


if __name__ == '__main__':
    main()
