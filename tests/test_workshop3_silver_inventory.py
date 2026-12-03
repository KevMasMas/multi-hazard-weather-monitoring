"""Focused checks for checked numerical Silver folder inventory."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from multi_hazard_weather_monitoring.gold import verified_inputs


class SilverInventoryTests(unittest.TestCase):
    def test_every_silver_file_requires_hash_evidence(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        folder = self.root / 'datalake_silver'
        folder.mkdir()
        first = folder / 'first.parquet'
        first.write_bytes(b'first')
        register = self.root / 'register.json'
        register.write_text(json.dumps({'input_sha256': {
            'data/curated/silver/first.parquet': hashlib.sha256(b'first').hexdigest()}}))
        config = {'input_register': 'register.json', 'silver_folder': 'datalake_silver'}
        self.assertEqual(len(verified_inputs(self.root, config)), 1)
        second = folder / 'second.parquet'
        second.write_bytes(b'second')
        with self.assertRaisesRegex(ValueError, 'unregistered_silver_file'):
            verified_inputs(self.root, config)
        second.with_suffix('.manifest.json').write_text(json.dumps({
            'path': 'datalake_silver/second.parquet',
            'sha256': hashlib.sha256(b'second').hexdigest().upper()}))
        self.assertEqual(len(verified_inputs(self.root, config)), 2)


if __name__ == '__main__':
    unittest.main()
