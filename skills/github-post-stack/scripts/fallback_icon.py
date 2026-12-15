#!/usr/bin/env python3
"""Generate a monochrome SVG monogram for a node without a usable icon."""

import argparse
from pathlib import Path
import re
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('name', help='Node name; the first two word initials are used')
    parser.add_argument('color', help='Brand or role color in #RRGGBB form (quote it in the shell)')
    parser.add_argument('output', type=Path, help='New .svg file in an existing directory')
    args = parser.parse_args()

    words = re.findall(r'[^\W_]+', args.name)
    if not words:
        parser.error('name must contain a letter or digit')
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', args.color):
        parser.error('color must be #RRGGBB')
    if args.output.suffix.lower() != '.svg':
        parser.error('output must end in .svg')

    initials = ''.join(word[0].upper()[0] for word in words[:2])
    color = args.color
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">\n'
        f'  <rect x="3" y="3" width="58" height="58" rx="12" fill="none" '
        f'stroke="{color}" stroke-width="4"/>\n'
        f'  <text x="32" y="32" text-anchor="middle" dominant-baseline="central" '
        f'font-family="sans-serif" font-weight="700" font-size="26" fill="{color}">{initials}</text>\n'
        '</svg>\n'
    )
    try:
        with args.output.open('x', encoding='utf-8', newline='\n') as stream:
            stream.write(svg)
    except FileExistsError:
        print(f'fallback_icon.py: output already exists: {args.output}', file=sys.stderr)
        return 1
    except OSError as error:
        print(f'fallback_icon.py: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
