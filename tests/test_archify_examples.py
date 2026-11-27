import json
import os
from pathlib import Path
import subprocess
import unittest


EXAMPLES = Path(__file__).resolve().parents[1] / 'skills/github-post-diagrams/assets/examples'
ARCHIFY_DIR = os.environ.get('ARCHIFY_DIR')


@unittest.skipUnless(ARCHIFY_DIR, 'set ARCHIFY_DIR to the pinned Archify skill directory')
class ArchifyExamples(unittest.TestCase):
    def test_validate_examples(self):
        entry = Path(ARCHIFY_DIR).resolve() / 'bin/archify.mjs'
        for kind in ('erd', 'architecture', 'sequence', 'workflow'):
            with self.subTest(kind=kind):
                source = EXAMPLES / f'minimal.{kind}.json'
                result = subprocess.run(
                    ['node', str(entry), 'validate', kind, str(source), '--json'],
                    env=dict(os.environ, ARCHIFY_UPDATE_CHECK_DISABLED='1',
                             ARCHIFY_UPDATE_NOTICE_DISABLED='1'),
                    capture_output=True, text=True, timeout=30,
                )
                self.assertEqual(result.returncode, 0, (result.stdout, result.stderr))
                self.assertEqual(result.stderr, '')
                self.assertTrue(json.loads(result.stdout)['ok'], result.stdout)
