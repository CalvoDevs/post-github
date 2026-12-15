#!/usr/bin/env python3
"""Export dark and light README SVGs from Archify JSON IR."""
import argparse
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
from xml.etree import ElementTree

sys.dont_write_bytecode = True
from browser import archify_browser, browsers, no_browser, BrowserError

TYPES = ('architecture', 'workflow', 'sequence', 'dataflow', 'lifecycle',
         'erd', 'class', 'tree', 'timeline', 'waterfall')
THEMES = ('dark', 'light')
README_NODES = {'architecture': 'components', 'workflow': 'nodes', 'erd': 'entities'}
MAX_WIDTH, MAX_HEIGHT, MAX_BYTES, MAX_NODES = 900, 560, 60_000, 8


def warn_budget(name, overages):
    if overages:
        print(f'diagram.py: warning: {name}: {"; ".join(overages)}', file=sys.stderr)


def check_svg_budget(svg, name):
    data = svg.read_bytes()
    overages = []
    try:
        root = ElementTree.fromstring(data)
        if root.tag not in ('svg', '{http://www.w3.org/2000/svg}svg'):
            raise ValueError('not an SVG')
        values = root.get('viewBox', '').replace(',', ' ').split()
        x, y, width, height = map(float, values)
        if not all(map(math.isfinite, (x, y, width, height))) or min(width, height) <= 0:
            raise ValueError('invalid SVG viewBox')
    except (ElementTree.ParseError, ValueError):
        overages.append('could not measure SVG viewBox')
    else:
        if width > MAX_WIDTH or height > MAX_HEIGHT:
            overages.append(f'viewBox {values[2]}x{values[3]} exceeds {MAX_WIDTH}x{MAX_HEIGHT}')
    if len(data) > MAX_BYTES:
        overages.append(f'{len(data)} bytes exceeds {MAX_BYTES}')
    warn_budget(name, overages)


def preview(node, entry, kind, source, html, quality, env):
    command = [node, str(entry), 'preview', kind, str(source), str(html), '--no-open', '--quality', quality]
    with tempfile.TemporaryFile(mode='w+t') as log:
        with subprocess.Popen(command, env=env, stdout=log, stderr=log) as child:
            try:
                deadline = time.monotonic() + 45
                while child.poll() is None and time.monotonic() < deadline:
                    if html.is_file():
                        break  # Preview publishes the verified HTML atomically.
                    time.sleep(.1)
            finally:
                if child.poll() is None:
                    child.terminate()
                    try:
                        child.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        child.kill()
                        child.wait()
        if not html.is_file():
            log.seek(0)
            raise BrowserError(f'Archify preview did not publish verified HTML. {log.read().strip()}')


def export(node, entry, kind, source, stem, quality):
    errors = []
    with tempfile.TemporaryDirectory(prefix='post-github-diagram-') as temp:
        scratch = Path(temp).resolve()
        for i, (command, no_sandbox) in enumerate(browsers((source.parent, scratch))):
            attempt = scratch / str(i)
            attempt.mkdir()
            env = archify_browser(command, no_sandbox, scratch)
            html = attempt / 'diagram.html'
            try:
                preview(node, entry, kind, source, html, quality, env)
                for theme in THEMES:
                    svg = attempt / f'{theme}.svg'
                    result = subprocess.run([node, str(entry.with_name('export-svg.mjs')), str(html), str(svg), theme],
                                            env=env, capture_output=True, text=True, timeout=45)
                    if result.returncode or not svg.is_file():
                        raise BrowserError(result.stderr.strip() or f'Archify did not export {theme} SVG')
            except (OSError, BrowserError, subprocess.TimeoutExpired) as error:
                errors.append(f'{command[0]}: {error}')
                continue
            outputs = [stem.with_name(f'{stem.name}-{theme}.svg') for theme in THEMES]
            for theme, output in zip(THEMES, outputs):
                svg = attempt / f'{theme}.svg'
                if kind in README_NODES:
                    check_svg_budget(svg, output.name)
                shutil.copyfile(svg, output)
                print(output)
            return
    raise no_browser(errors)


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog=f'For architecture, workflow and ERD, warn above {MAX_WIDTH}x{MAX_HEIGHT} viewBox units, '
               f'{MAX_BYTES} bytes per SVG or {MAX_NODES} nodes. '
               'Exit codes: 0 exported (including with warnings), 1 export failed, 2 usage or input error.',
    )
    parser.add_argument('ir', type=Path, help='Archify JSON IR with diagram_type')
    parser.add_argument('stem', type=Path, help='Output stem (without .svg) in an existing directory')
    parser.add_argument('--archify-dir', type=Path, default=root / 'vendor/archify/archify',
                        help='Archify skill directory (default: vendor/archify/archify in this checkout)')
    args = parser.parse_args()
    source, stem = args.ir.resolve(), args.stem.resolve()
    if stem.suffix == '.svg' or not stem.name or not stem.parent.is_dir():
        parser.error('output stem must omit .svg and have an existing parent directory')
    try:
        ir = json.loads(source.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    kind = ir.get('diagram_type') if isinstance(ir, dict) else None
    if kind not in TYPES:
        parser.error(f'unsupported diagram_type: {kind!r}; choose {", ".join(TYPES)}')
    meta = ir.get('meta', {})
    quality = meta.get('quality_profile', 'showcase') if isinstance(meta, dict) else None
    if quality not in ('showcase', 'standard'):
        parser.error('meta.quality_profile must be showcase or standard')
    entry = args.archify_dir.resolve() / 'bin/archify.mjs'
    node = shutil.which('node')
    if not node or not entry.is_file() or not entry.with_name('export-svg.mjs').is_file():
        print('diagram.py: Need Node.js and Archify. Run install.sh or supply --archify-dir.', file=sys.stderr)
        return 1
    try:
        export(node, entry, kind, source, stem, quality)
    except (BrowserError, OSError) as error:
        print(f'diagram.py: {error}', file=sys.stderr)
        return 1
    nodes = ir.get(README_NODES.get(kind))
    if isinstance(nodes, list) and len(nodes) > MAX_NODES:
        warn_budget(source.name, [f'{len(nodes)} nodes exceeds {MAX_NODES}'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
