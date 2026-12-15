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

    def test_templates_follow_blueprint(self):
        headings = [
            'What it is', 'What it does', 'How it works', 'Use cases', 'How to use',
            'Why use it', 'Advantages', 'Disadvantages and limitations', 'Requirements',
            'Installation', "What's included", 'Acknowledgements', 'License',
        ]
        for register in ('craft', 'calvodev'):
            with self.subTest(register=register):
                template = ROOT / 'templates' / f'README.{register}.md'
                content = template.read_text(encoding='utf-8')
                self.assertEqual([line[3:] for line in content.splitlines() if line.startswith('## ')],
                                 headings)
                header, body = content.split('\n## What it is\n', 1)
                cover = 'docs/images/hero.png' if register == 'craft' else 'docs/assets/banner.svg'
                self.assertLess(header.index(f'src="{cover}"'), header.index('https://img.shields.io/'))
                self.assertLess(header.index('https://img.shields.io/'), header.index('href="#what-it-is"'))
                workflow = body.split('\n## How it works\n', 1)[1].split('\n## ', 1)[0]
                self.assertRegex(workflow, r'!\[[^\]]+\]\(docs/[^)]+\.svg\)')
                install = body.split('\n## Installation\n', 1)[1].split('\n## ', 1)[0]
                self.assertEqual([line[4:] for line in install.splitlines() if line.startswith('### ')],
                                 ['Manual', 'With an AI agent', 'Installers and one-liners'])
                prompt = install.split('\n### With an AI agent\n', 1)[1].split('\n### ', 1)[0]
                self.assertRegex(prompt, r'```text\n\S[^\n]*\n```')

    def test_templates_pass_lint_before_asset_paths_are_filled(self):
        for register in ('craft', 'calvodev'):
            with self.subTest(register=register):
                template = ROOT / 'templates' / f'README.{register}.md'
                before = template.read_bytes()
                # The scaffold refers to assets and docs in the destination project.
                self.assertEqual(self.check_json(template, [], '--register', register,
                                                 '--disable', 'relative-target'), '[]\n')
                self.assertEqual(template.read_bytes(), before)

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

    def test_calvodev_badges_banner_and_hero(self):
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
            expected_finding = ('[{"rule": "badge-policy", "line": 6, "message": "CalvoDev Shields '
                                'badges use for-the-badge and labelColor 050b1a, 0a1428, 1a1020 or 14242d."}]\n')
            for register in ('calvodev', 'ramonsdev'):
                for label in ('050b1a', '0a1428', '1a1020', '14242d', 'ffffff', ''):
                    with self.subTest(register=register, label=label):
                        example = content.replace('&labelColor=1a1020', f'&labelColor={label}' if label else '')
                        path.write_text(example, encoding='utf-8')
                        before = path.read_bytes()
                        rejected = label in ('ffffff', '')
                        result = self.invoke(path, '--register', register, '--json')
                        self.assertEqual((result.returncode, result.stdout, result.stderr),
                                         (1, expected_finding, '') if rejected else (0, '[]\n', ''))
                        self.assertEqual(path.read_bytes(), before)
                path.write_text(content.replace('style=for-the-badge', 'style=flat-square'), encoding='utf-8')
                result = self.invoke(path, '--register', register, '--json')
                self.assertEqual((result.returncode, result.stdout, result.stderr), (1, expected_finding, ''))
                self.assertEqual(path.read_text(encoding='utf-8'),
                                 content.replace('style=for-the-badge', 'style=flat-square'))
            path.write_text(content.replace('<sub>Fixture only.</sub>', ''), encoding='utf-8')
            self.check_json(path, ['hero-caption'], '--register', 'calvodev')

    def test_register_help(self):
        help_result = self.invoke(FIXTURES / 'pass.md', '--help')
        self.assertEqual((help_result.returncode, help_result.stderr), (0, ''))
        self.assertIn('--register {craft,calvodev,ramonsdev}', help_result.stdout)
        self.assertIn('deprecated alias for calvodev', help_result.stdout)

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
