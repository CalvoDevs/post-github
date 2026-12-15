import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree


SCRIPT = Path(__file__).resolve().parents[1] / 'skills/github-post-stack/scripts/fallback_icon.py'
SVG = '{http://www.w3.org/2000/svg}'
USAGE = 'usage: fallback_icon.py [-h] name color output\n'


class FallbackIcon(unittest.TestCase):
    def invoke(self, name, color, output):
        result = subprocess.run(
            [sys.executable, '-B', str(SCRIPT), name, color, str(output)],
            capture_output=True, text=True, env=dict(os.environ, COLUMNS='80'),
        )
        return result.returncode, result.stdout, result.stderr

    def test_generates_deterministic_monochrome_svg(self):
        with tempfile.TemporaryDirectory() as temp:
            for name, initials, color in (('Job & Queue', 'JQ', '#3268AC'), ('Cache', 'C', '#026546')):
                with self.subTest(name=name):
                    first = Path(temp) / f'{initials}.svg'
                    second = Path(temp) / f'{initials}-repeat.svg'
                    self.assertEqual(self.invoke(name, color, first), (0, '', ''))
                    self.assertEqual(self.invoke(name, color, second), (0, '', ''))
                    self.assertEqual(first.read_bytes(), second.read_bytes())
                    root = ElementTree.fromstring(first.read_bytes())
                    self.assertEqual(root.tag, f'{SVG}svg')
                    self.assertEqual(root.attrib['viewBox'], '0 0 64 64')
                    tile = root.find(f'{SVG}rect')
                    self.assertGreater(float(tile.attrib['rx']), 0)
                    self.assertEqual(tile.attrib['fill'], 'none')
                    self.assertEqual(tile.attrib['stroke'], color)
                    glyph = root.find(f'{SVG}text')
                    self.assertEqual(glyph.text, initials)
                    self.assertEqual(glyph.attrib['fill'], color)

    def test_invalid_input_leaves_no_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name, color, ext, error in (
                (' & ', '#3268AC', 'svg', 'name must contain a letter or digit'),
                ('Queue', 'red', 'svg', 'color must be #RRGGBB'),
                ('Queue', '#12ab3', 'svg', 'color must be #RRGGBB'),
                ('Queue', '#3268AC', 'png', 'output must end in .svg'),
            ):
                with self.subTest(name=name, color=color, ext=ext):
                    self.assertEqual(
                        self.invoke(name, color, root / f'icon.{ext}'),
                        (2, '', f'{USAGE}fallback_icon.py: error: {error}\n'),
                    )
                    self.assertEqual(list(root.iterdir()), [])

    def test_does_not_replace_existing_icon(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / 'queue.svg'
            existing = b'<svg xmlns="http://www.w3.org/2000/svg"><title>Existing icon</title></svg>\n'
            output.write_bytes(existing)
            self.assertEqual(
                self.invoke('Queue', '#3268AC', output),
                (1, '', f'fallback_icon.py: output already exists: {output}\n'),
            )
            self.assertEqual(output.read_bytes(), existing)
            self.assertEqual(list(root.iterdir()), [output])
