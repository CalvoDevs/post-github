#!/usr/bin/env python3
"""Check the README conventions used by the Post-GitHub templates."""
import argparse
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import parse_qs, unquote, urlsplit

RULES = ('index-coverage', 'anchor-target', 'relative-target', 'image-alt',
         'hero-caption', 'badge-policy', 'license-last', 'tagline')
HEADING = re.compile(r'^ {0,3}(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$', re.M)
REF = re.compile(r'^ {0,3}\[([^\]\n]+)\]:[ \t]*(?:<([^>]+)>|(\S+)).*$', re.M)
LINK = re.compile(
    r'(!?)\[((?:\\.|[^\[\]\\]|\[[^\[\]]*\])*)\]'
    r'(?:\(\s*(?:<([^>]+)>|((?:\\.|[^\s()\\]|\([^()\n]*\))*))'
    r'(?:\s+[\"\'][^\n]*?[\"\'])?\s*\)|\[([^\]\n]*)\])?'
)
TAG = re.compile(r'</?[A-Za-z][A-Za-z0-9-]*(?:\s+(?:"[^"]*"|\'[^\']*\'|[^\'">])*)?\s*/?>')


def blank(text):
    return re.sub(r'[^\n]', ' ', text)


def clean_document(text):
    lines = []
    fence = None
    for line in text.splitlines(keepends=True):
        match = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            lines.append(blank(line))
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
            lines.append(blank(line))
        else:
            lines.append(line)
    return re.sub(r'<!--.*?(?:-->|\Z)', lambda m: blank(m[0]), ''.join(lines), flags=re.S)


def visible(text):
    text = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'(?<!\w)(\*{1,3}|_{1,3})(\S(?:.*?\S)?)\1(?!\w)', r'\2', text)
    return ' '.join(unescape(TAG.sub('', text)).replace('`', '').split())


def slug(text):
    return ''.join(c for c in visible(text).lower().replace(' ', '-')
                   if c in '-_' or unicodedata.category(c)[0] in 'LMN' or unicodedata.category(c) == 'Pc')


def ref_key(text):
    return ' '.join(text.casefold().split())


def split_url(target):
    try:
        return urlsplit(target)
    except ValueError:
        return None


class Html(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.images = []
        self.links = []
        self.ids = set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        line = self.getpos()[0]
        if attrs.get('id') or (tag == 'a' and attrs.get('name')):
            self.ids.add(attrs.get('id') or attrs['name'])
        if tag == 'img':
            self.images.append((line, attrs.get('src') or '', attrs.get('alt'), attrs))
        if tag == 'a' and attrs.get('href'):
            self.links.append((line, attrs['href']))
        if tag in ('img', 'source'):
            for source in (attrs.get('srcset') or '').split(','):
                if source.strip():
                    self.links.append((line, source.split()[0]))


def markdown_links(text, html, line_of):
    refs = {ref_key(m[1]): m[2] or m[3] for m in REF.finditer(text)}
    doc = REF.sub(lambda m: blank(m[0]), text)
    doc = TAG.sub(lambda m: blank(m[0]), doc)
    doc = re.sub(r'(`+)(.*?)\1', lambda m: 'x' * len(m[0]), doc)
    for match in LINK.finditer(doc):
        image, label, bracketed, plain, reference = match.groups()
        target = bracketed or plain or refs.get(ref_key(reference or label))
        if target is None:
            continue
        line = line_of(match.start())
        if image:
            html.images.append((line, target, label, {}))
        else:
            html.links.append((line, target))
        if image or '![' not in label:
            continue
        # The outer Markdown link consumes a nested image.
        for inner in LINK.finditer(label):
            if inner[1] and (source := inner[3] or inner[4] or refs.get(ref_key(inner[5] or inner[2]))):
                html.images.append((line, source, inner[2], {}))


def lint(path, text, register, disabled):
    findings = []

    def report(rule, line, message):
        if rule not in disabled:
            findings.append(dict(rule=rule, line=line, message=message))

    doc = clean_document(text)
    lines = doc.splitlines()

    def line_of(offset):
        return doc.count('\n', 0, offset) + 1

    # Avoid treating literal HTML examples in inline code as tags.
    html = Html(re.sub(r'(`+)(.*?)\1', lambda m: blank(m[0]), doc))
    markdown_links(doc, html, line_of)
    headings = []
    for match in HEADING.finditer(doc):
        headings.append((line_of(match.start()), len(match[1]), match[2]))
    for match in re.finditer(r'<h([1-6])\b[^>]*>(.*?)</h\1>', doc, re.I | re.S):
        headings.append((line_of(match.start()), int(match[1]), match[2]))
    for i, line in enumerate(lines[1:], 1):
        if re.fullmatch(r' {0,3}(?:=+|-+)[ \t]*', line) and re.match(r'^\w', lines[i - 1]):
            headings.append((i, 1 if '=' in line else 2, lines[i - 1]))
    headings.sort()
    used = set()
    h2 = []
    for line, level, title in headings:
        base = anchor = slug(title)
        suffix = 1
        while anchor in used:
            anchor = f'{base}-{suffix}'
            suffix += 1
        used.add(anchor)
        if level == 2:
            h2.append((line, visible(title), anchor))
    first_h2 = h2[0][0] if h2 else len(lines) + 1
    indexed = set()
    for line, target, is_link in ([(line, href, True) for line, href in html.links]
                                  + [(line, src, False) for line, src, _, _ in html.images]):
        url = split_url(unescape(target))
        if not url or url.scheme or url.netloc:
            continue
        if not url.path or (path.parent / unquote(url.path)).resolve() == path.resolve():
            if url.fragment:
                fragment = unquote(url.fragment).removeprefix('user-content-')
                if fragment not in used | html.ids:
                    report('anchor-target', line, f'Unresolved anchor: #{fragment}')
                if line < first_h2 and is_link:
                    indexed.add(fragment)
        if url.path and not url.path.startswith('/') and not (path.parent / unquote(url.path)).exists():
            report('relative-target', line, f'Missing relative target: {unquote(url.path)}')
    for line, _, anchor in h2:
        if anchor not in indexed:
            report('index-coverage', line, f'Missing from the header index: #{anchor}')

    images = sorted(html.images, key=lambda item: item[0])
    header_images = []
    for line, src, alt, _ in images:
        if alt is None or (alt != '' and not visible(alt)):
            report('image-alt', line, 'Image needs literal alt text, or explicit empty alt for decoration.')
        url = split_url(src)
        if not url or url.hostname != 'img.shields.io':
            if line < first_h2:
                header_images.append(line)
            continue
        query = {key.lower(): values[-1].lower() for key, values in parse_qs(url.query).items()}
        style = query.get('style')
        if register == 'craft':
            vanity = re.search(r'^/github/(?:stars|forks|downloads)(?:/|$)', url.path, re.I)
            if vanity:
                report('badge-policy', line, 'Craft badges must not show stars, forks, or downloads.')
            elif style != 'flat-square' and not (style == 'for-the-badge' and 'discord' in unquote(src).lower()):
                report('badge-policy', line, 'Craft Shields badges use flat-square except the Discord row.')
        elif register == 'calvodev' and (style != 'for-the-badge' or query.get('labelcolor') not in
                                         {'050b1a', '0a1428', '1a1020', '14242d'}):
            report('badge-policy', line,
                   'CalvoDev Shields badges use for-the-badge and labelColor 050b1a, 0a1428, 1a1020 or 14242d.')

    # Post templates put the hero after any branding and badge rows, before the index.
    if header_images:
        hero_line = header_images[-1]
        caption = re.match(
            r'(?is)^\s*(?:</(?:a|picture|p|div)>\s*|<br\s*/?>\s*|<p\b[^>]*>\s*)*'
            r'(?:<(?:sub|figcaption)\b[^>]*>(.*?)</(?:sub|figcaption)>|(?:\*|_)([^\n]+)(?:\*|_))',
            re.sub(r'^.*(?:</picture>|</a>|<img\b[^>]*>|!\[.*?\]\([^\n]*?\))', '',
                   '\n'.join(lines[hero_line - 1:first_h2 - 1]), count=1),
        )
        if not caption or not visible(caption[1] or caption[2] or ''):
            report('hero-caption', hero_line, 'Give the hero image an adjacent provenance caption.')
    else:
        report('hero-caption', 1, 'Add a captioned hero image before the first H2.')

    licenses = [(line, title) for line, title, _ in h2
                if re.match(r'^(?:licen[cs]e|licencia)\b', title, re.I)]
    if not licenses:
        report('license-last', 1, 'Add a License H2 as the last section.')
    elif licenses[-1][0] != h2[-1][0]:
        report('license-last', licenses[-1][0], 'Move License to the last H2.')

    title_line = next((line for line, level, _ in headings if level == 1), 0)
    header = '\n'.join(lines[title_line:first_h2 - 1])
    tagline = re.search(r'(?im)^\s*(?:<p\b[^>]*>\s*)?(?:<(?:b|strong)>(.*?)</(?:b|strong)>|\*\*(.+?)\*\*)', header)
    if tagline and visible(tagline[1] or tagline[2] or ''):
        tagline_text = visible(tagline[1] or tagline[2])
        if len(tagline_text) >= 120:
            report('tagline', title_line + header.count('\n', 0, tagline.start()) + 1,
                   f'Tagline must be under 120 characters (found {len(tagline_text)}).')
    else:
        report('tagline', max(title_line, 1), 'Add a bold tagline under 120 characters in the header.')
    return sorted(findings, key=lambda finding: (finding['line'], finding['rule']))


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog='Exit codes: 0 clean, 1 findings, 2 usage or input error.')
    parser.add_argument('readme', type=Path)
    parser.add_argument('--register', choices=('craft', 'calvodev', 'ramonsdev'),
                        help='Enforce the register’s Shields badge policy. ramonsdev is a deprecated alias for calvodev.')
    parser.add_argument('--json', action='store_true', help='Print an array of findings with rule, line, and message.')
    parser.add_argument('--disable', action='append', default=[], choices=RULES, metavar='RULE',
                        help='Skip a rule (repeatable): ' + ', '.join(RULES))
    args = parser.parse_args()
    try:
        text = args.readme.read_text(encoding='utf-8')
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    register = 'calvodev' if args.register == 'ramonsdev' else args.register
    findings = lint(args.readme, text, register, set(args.disable))
    if args.json:
        print(json.dumps(findings, ensure_ascii=False))
    else:
        for finding in findings:
            print(f"{args.readme}:{finding['line']}: [{finding['rule']}] {finding['message']}")
    return int(bool(findings))


if __name__ == '__main__':
    sys.exit(main())
