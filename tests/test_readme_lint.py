import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / 'tests' / 'fixtures'


class ReadmeLint(unittest.TestCase):
    def invoke(self, path, *flags):
        return subprocess.run(
            [sys.executable, '-B', str(ROOT / 'scripts/readme_lint.py'), str(path), *flags],
            text=True, capture_output=True,
        )

    def check_json(self, path, codes, *flags):
        result = self.invoke(path, '--json', *flags)
        self.assertEqual((result.returncode, result.stderr), (bool(codes), ''), result)
        findings = json.loads(result.stdout)
        self.assertEqual(sorted(f['rule'] for f in findings), sorted(codes))
        for finding in findings:
            self.assertEqual(set(finding), {'rule', 'line', 'message'})
            self.assertGreater(finding['line'], 0)
            self.assertTrue(finding['message'])
        return result.stdout

    def test_clean(self):
        fixture = FIXTURES / 'pass.md'
        before = fixture.read_bytes()
        self.assertEqual(self.check_json(fixture, [], '--register', 'craft'), '[]\n')
        result = self.invoke(fixture)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, '', ''))
        self.assertEqual(fixture.read_bytes(), before)

    def test_findings(self):
        fixture = FIXTURES / 'fail.md'
        before = fixture.read_bytes()
        self.check_json(fixture, [
            'tagline', 'relative-target', 'relative-target', 'hero-caption', 'anchor-target',
            'index-coverage', 'index-coverage', 'index-coverage', 'image-alt', 'image-alt',
            'badge-policy', 'badge-policy', 'badge-policy', 'license-last',
        ], '--register', 'craft')
        self.assertEqual(fixture.read_bytes(), before)

    def test_disable_and_default_register(self):
        fixture = FIXTURES / 'fail.md'
        for register in ([], ['--register', 'craft', '--disable', 'badge-policy']):
            self.check_json(fixture, [
                'relative-target', 'relative-target', 'hero-caption', 'anchor-target',
                'index-coverage', 'index-coverage', 'index-coverage', 'image-alt', 'image-alt',
                'license-last',
            ], *register, '--disable', 'tagline')

    def test_tagline_boundary_and_missing_license(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'README.md'
            for length in (119, 120):
                with self.subTest(length=length):
                    path.write_text(f'# Project\n\n**{"x" * length}**\n', encoding='utf-8')
                    self.check_json(path, ['license-last'] + (['tagline'] if length == 120 else []),
                                    '--disable', 'hero-caption')
            path.write_text('# Project\n\n## License\n\nMIT\n', encoding='utf-8')
            self.check_json(path, ['tagline', 'index-coverage'], '--disable', 'hero-caption')

    def test_ramonsdev_badges_banner_and_hero(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            banner = root / 'banner.svg'
            banner.touch()
            path = root / 'README.md'
            content = '''<div align="center">
<img alt="Illustrated banner" src="banner.svg" width="100%">
<br>
<b>Read the report.</b>
<br>
<img alt="Stars" src="https://img.shields.io/github/stars/o/r?style=for-the-badge&labelColor=1a1020">
</div>

---

<img alt="Report from a fixture" src="banner.svg" width="92%">
<sub>Fixture only.</sub>

[License](#license)

## License

MIT
'''
            path.write_text(content, encoding='utf-8')
            self.check_json(path, [], '--register', 'ramonsdev')
            path.write_text(content.replace('labelColor=1a1020', 'labelColor=ffffff'), encoding='utf-8')
            self.check_json(path, ['badge-policy'], '--register', 'ramonsdev')
            path.write_text(content.replace('<sub>Fixture only.</sub>', ''), encoding='utf-8')
            self.check_json(path, ['hero-caption'], '--register', 'ramonsdev')

    def test_usage_errors(self):
        fixture = FIXTURES / 'pass.md'
        for path, flags, message in [
            (fixture, ['--disable', 'unknown'], 'invalid choice'),
            (fixture, ['--register', 'unknown'], 'invalid choice'),
            (FIXTURES / 'missing.md', ['--json'], 'missing.md'),
        ]:
            with self.subTest(flags=flags):
                result = self.invoke(path, *flags)
                self.assertEqual((result.returncode, result.stdout), (2, ''), result)
                self.assertIn('usage: readme_lint.py', result.stderr)
                self.assertIn(message, result.stderr)
