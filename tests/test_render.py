import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


class Render(unittest.TestCase):
    def test_capture_and_usage(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            browser = root / 'fake chrome'
            browser.write_text('''#!/bin/sh
for arg do
  case "$arg" in
    --window-size=1200,800) size=yes ;;
    --screenshot=*) out=${arg#*=} ;;
    file://*input%20page.htm) input=yes ;;
  esac
done
[ "$size:$input" = yes:yes ] || exit 3
printf '\\211PNG\\r\\n\\032\\n' > "$out"
''', encoding='utf-8')
            browser.chmod(0o700)
            source = root / 'input page.htm'
            source.write_text('<p>Fixture</p>', encoding='utf-8')
            output = root / 'output page.png'
            env = dict(os.environ, POST_GITHUB_CHROME=str(browser))
            command = [sys.executable, '-B', str(SCRIPTS / 'render.py'), str(source), str(output)]
            bad = subprocess.run(command + ['--size', '0x800'], env=env, capture_output=True, text=True)
            self.assertEqual((bad.returncode, bad.stdout), (2, ''), bad)
            self.assertIn('WIDTHxHEIGHT', bad.stderr)
            self.assertFalse(output.exists())
            good = subprocess.run(command + ['--size', '1200x800'], env=env, capture_output=True, text=True)
            self.assertEqual((good.returncode, good.stdout, good.stderr), (0, f'{output}\n', ''), good)
            self.assertEqual(output.read_bytes(), b'\x89PNG\r\n\x1a\n')

    def test_diagram_rejects_unknown_type(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / 'diagram.json'
            source.write_text('{"diagram_type":"unknown"}', encoding='utf-8')
            result = subprocess.run([sys.executable, '-B', str(SCRIPTS / 'diagram.py'), str(source),
                                     str(root / 'diagram')], capture_output=True, text=True)
            self.assertEqual((result.returncode, result.stdout), (2, ''), result)
            self.assertIn('unsupported diagram_type', result.stderr)
            self.assertEqual(list(root.iterdir()), [source])
