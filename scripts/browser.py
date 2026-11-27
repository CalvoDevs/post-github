"""Shared browser selection for local PNG and SVG exports."""
import os
from pathlib import Path
import shlex
import shutil


class BrowserError(Exception):
    pass


def browsers(paths):
    flatpak = Path.home() / '.local/share/flatpak/app/com.google.Chrome/current/active/files/extra/chrome'
    requested = os.getenv('POST_GITHUB_CHROME')
    seen = set()
    for name in filter(None, (requested, 'chromium', 'google-chrome', str(flatpak))):
        executable = shutil.which(name)
        if executable and executable not in seen:
            seen.add(executable)
            yield [executable], str(flatpak) == executable or os.geteuid() == 0
    if shutil.which('flatpak'):
        yield ['flatpak', 'run', *(f'--filesystem={path}' for path in sorted(set(paths))),
               'com.google.Chrome'], True


def archify_browser(command, no_sandbox, scratch):
    env = dict(os.environ, ARCHIFY_UPDATE_CHECK_DISABLED='1', ARCHIFY_UPDATE_NOTICE_DISABLED='1',
               TMPDIR=str(scratch))
    if len(command) == 1:
        env['ARCHIFY_CHROME'] = command[0]
    else:
        wrapper = scratch / 'chrome-wrapper'
        wrapper.write_text(f'#!/bin/sh\nexec {shlex.join(command)} "$@"\n', encoding='utf-8')
        wrapper.chmod(0o700)
        env['ARCHIFY_CHROME'] = str(wrapper)
    if no_sandbox:
        env['ARCHIFY_CHROME_NO_SANDBOX'] = '1'
    return env


def no_browser(errors):
    name = os.getenv('POST_GITHUB_CHROME')
    detail = '; '.join(errors) if errors else 'no Chrome or Chromium executable found'
    if name and not shutil.which(name):
        detail = f'POST_GITHUB_CHROME is not executable: {name}; {detail}'
    return BrowserError(f'No working Chrome/Chromium. Set POST_GITHUB_CHROME to an executable. {detail}')
