import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


DIAGRAM = Path(__file__).resolve().parents[1] / 'scripts/diagram.py'


def svg(width=900, height=560, size=60_000):
    start = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2, 4, {width}, {height}"><!--'
    end = '--></svg>'
    return (start + 'x' * (size - len(start) - len(end)) + end).encode('ascii')


class DiagramBudget(unittest.TestCase):
    def check_export(self, artifacts, *, kind='workflow', collection='nodes', count=8, warnings=()):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            entry = root / 'bin'
            entry.mkdir()
            fixture = root / 'fixture'
            fixture.mkdir()
            for name in ('archify.mjs', 'export-svg.mjs'):
                (entry / name).touch()
            node = root / 'node'
            node.write_text(f'#!{sys.executable}\n' + '''\
import os
from pathlib import Path
import shutil
import sys

if sys.argv[2] == 'preview':
    Path(sys.argv[5]).write_text('<html></html>')
else:
    shutil.copyfile(Path(os.environ['DIAGRAM_FIXTURE']) / f'{sys.argv[4]}.svg', sys.argv[3])
''', encoding='utf-8')
            node.chmod(0o700)
            source = root / 'source.json'
            ir = json.dumps({'diagram_type': kind, collection: [{'id': str(i)} for i in range(count)]})
            source.write_text(ir, encoding='utf-8')
            themes = ('dark', 'light')
            for theme, data in zip(themes, artifacts):
                (fixture / f'{theme}.svg').write_bytes(data)
            outputs = [root / f'readme-{theme}.svg' for theme in themes]
            result = subprocess.run(
                [sys.executable, '-B', str(DIAGRAM), str(source), str(root / 'readme'),
                 '--archify-dir', str(root)],
                env=dict(os.environ, PATH=os.pathsep.join((temp, os.defpath)),
                         POST_GITHUB_CHROME=str(node), DIAGRAM_FIXTURE=str(fixture),
                         PYTHONDONTWRITEBYTECODE='1'),
                capture_output=True, text=True, timeout=10,
            )
            expected_err = ''.join(f'diagram.py: warning: {warning}\n' for warning in warnings)
            self.assertEqual((result.returncode, result.stdout, result.stderr),
                             (0, ''.join(f'{output}\n' for output in outputs), expected_err))
            self.assertEqual(source.read_text(encoding='utf-8'), ir)
            self.assertEqual([output.read_bytes() for output in outputs], list(artifacts))

    def test_at_budget_preserves_both_exports_without_warnings(self):
        self.check_export((svg(), svg()))

    def test_reports_width_height_and_byte_overages_per_theme(self):
        self.check_export((svg(width=900.5), svg(height=561, size=60_001)), warnings=(
            'readme-dark.svg: viewBox 900.5x560 exceeds 900x560',
            'readme-light.svg: viewBox 900x561 exceeds 900x560; 60001 bytes exceeds 60000',
        ))

    def test_reports_node_overage_once_for_each_supported_kind(self):
        for kind, collection in (('architecture', 'components'), ('workflow', 'nodes'), ('erd', 'entities')):
            with self.subTest(kind=kind):
                self.check_export((svg(), svg()), kind=kind, collection=collection, count=9,
                                  warnings=('source.json: 9 nodes exceeds 8',))

    def test_reports_missing_viewbox_without_discarding_exports(self):
        self.check_export((b'<svg></svg>', svg()), warnings=(
            'readme-dark.svg: could not measure SVG viewBox',
        ))

    def test_other_archify_types_keep_existing_export_behavior(self):
        self.check_export((svg(width=1100), svg(size=70_000)), kind='sequence', collection='participants', count=9)
