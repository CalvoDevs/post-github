#!/usr/bin/env python3
"""Render a local HTML page to PNG with headless Chrome."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

# Running the wrapper must not create a bytecode cache in the checkout.
sys.dont_write_bytecode = True
from browser import browsers, no_browser, BrowserError


def size(value):
    if not re.fullmatch(r'[1-9][0-9]*[xX][1-9][0-9]*', value):
        raise argparse.ArgumentTypeError('expected WIDTHxHEIGHT with positive dimensions')
    return value.lower().replace('x', ',')


def capture(source, output, dimensions):
    errors = []
    with tempfile.TemporaryDirectory(prefix='post-github-render-') as temp:
        scratch = Path(temp).resolve()
        for i, (command, no_sandbox) in enumerate(browsers((source.parent, scratch))):
            image = scratch / f'capture-{i}.png'
            flags = ['--headless', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
                     f'--user-data-dir={scratch / f"profile-{i}"}', f'--screenshot={image}',
                     f'--window-size={dimensions}']
            if no_sandbox:
                flags.append('--no-sandbox')
            try:
                result = subprocess.run(command + flags + [source.as_uri()], capture_output=True,
                                        text=True, timeout=40, env=dict(os.environ, TMPDIR=temp))
                if result.returncode == 0 and image.is_file():
                    with image.open('rb') as stream:
                        if stream.read(8) == b'\x89PNG\r\n\x1a\n':
                            shutil.copyfile(image, output)
                            return
                detail = result.stderr.strip().splitlines()
                errors.append(f'{command[0]}: exit {result.returncode}; '
                              + (detail[-1] if detail else 'no valid PNG produced'))
            except (OSError, subprocess.TimeoutExpired) as error:
                errors.append(f'{command[0]}: {error}')
    raise no_browser(errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog='Exit codes: 0 rendered, 1 render failed, 2 usage or input error.')
    parser.add_argument('html', type=Path, help='Local .htm or .html source')
    parser.add_argument('png', type=Path, help='Output .png; parent directory must exist')
    parser.add_argument('--size', required=True, type=size, metavar='WIDTHxHEIGHT')
    args = parser.parse_args()
    source, output = args.html.resolve(), args.png.resolve()
    if not source.is_file() or source.suffix.lower() not in ('.htm', '.html'):
        parser.error('input must be an existing .htm or .html file')
    if output.suffix.lower() != '.png' or not output.parent.is_dir() or output.is_dir():
        parser.error('output must be a .png path in an existing directory')
    try:
        capture(source, output, args.size)
    except (BrowserError, OSError) as error:
        print(f'render.py: {error}', file=sys.stderr)
        return 1
    print(output)
    return 0


if __name__ == '__main__':
    sys.exit(main())
