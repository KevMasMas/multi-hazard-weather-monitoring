"""Verify apps from a fresh local clone overlaid with authorized working changes.

No commit is created. Ignored data, environments, databases and .env are excluded.
The existing isolated dependency environment is reused; Docker reset is not done.
"""
from datetime import datetime, timezone
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence-dir', default='workshop_4/evidence/delivery_20261128')
    args = parser.parse_args()
    evidence = (ROOT / args.evidence_dir).resolve()
    if not evidence.is_relative_to((ROOT / 'workshop_4/evidence').resolve()):
        raise ValueError('Evidence outside Workshop 4')
    temporary_root = Path(tempfile.gettempdir())
    with tempfile.TemporaryDirectory(prefix='w4r_', dir=temporary_root) as temporary:
        parent = Path(temporary).resolve()
        if not parent.is_relative_to(temporary_root.resolve()) or not parent.name.startswith('w4r_'):
            raise ValueError('Unsafe temporary cleanup target')
        destination = parent / 'repository'
        clone = subprocess.run(['git', '-c', 'core.longpaths=true', 'clone', '--local',
                                '--no-hardlinks', '--quiet', str(ROOT), str(destination)],
                               capture_output=True, text=True)
        if clone.returncode:
            raise RuntimeError('Local clone failed: ' + clone.stderr[-1800:])
        files = subprocess.check_output(['git', 'ls-files', '-z', '--cached', '--others',
                                        '--exclude-standard'], cwd=ROOT).decode().split('\0')
        copied = 0
        for name in files:
            if not name or not (ROOT / name).is_file():
                continue
            target = (destination / name).resolve()
            if not target.is_relative_to(destination.resolve()) or name == '.env':
                raise ValueError('Unsafe export entry')
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
            copied += 1
        environment = dict(os.environ)
        environment['PYTHONPATH'] = os.pathsep.join([str(destination), str(destination / 'src')])
        result = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests',
                                 '-p', 'test_workshop4*.py'], cwd=destination, env=environment,
                                capture_output=True, text=True, timeout=180)
        print(result.stderr)
        if result.returncode:
            raise RuntimeError('Exported application tests failed')
        match = re.search(r'Ran (\d+) tests', result.stderr)
        proof = dict(verified_at_utc=datetime.now(timezone.utc).isoformat(),
            method='Fresh local Git clone plus current uncommitted working-tree overlay',
            source_files_copied=copied, tests_run=int(match.group(1)), returncode=result.returncode,
            cached_data_or_env_copied=False, shared_dependency_environment=True,
            new_commits=0, weather_api_requests=0,
            limitation='Application/offline reproduction only; not a fresh Docker/database rebuild.')
        out = evidence / 'source_reproduction.json'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(proof, indent=2) + '\n', encoding='utf-8', newline='\n')
        print(json.dumps(proof))


if __name__ == '__main__':
    main()
