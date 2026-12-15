# How Post-GitHub was built and verified

Post-GitHub was planned and recorded with ODD. The task file is [`odd/tasks/post-github.md`](../odd/tasks/post-github.md): six specs (S1–S6) quote the original request, tasks T1–T7 map to them, and the Log keeps decisions and verified facts. This README is task T6 for spec S6, which asks for a public post built with the same techniques.

## Order of work

1. **Research (T1–T3).** Compared READMEs from CalvoDev-owned repos (GitHub account `RamonsDka`) and the storytold craft forks. The [style catalog](research/style-catalog.md#header-anatomy-in-order) documents `craft` and `calvodev`; the current CalvoDev template links to [Discord](https://discord.gg/gbRjqCsv7), [YouTube @Calvo-Dev](https://www.youtube.com/@Calvo-Dev) and the [Wiki](https://wiki.rdktech.us/). The diagram, capture and lint survey is in [`docs/research/`](research/README.md).
2. **Skills, scripts and tests (T4, T4b).** Wrote the five skills, the three Python scripts, the templates and the installer. The scripts and the installer have tests, and the parent accepted T4 only after the suite was green (Log L4). The parent review in Log L4 found the first skills too thin and dependent on the checkout, so T4b moved the templates and scripts into the installed `github-post` skill and added the reference library.
3. **Real install (T5).** Installed into the real home directory and ran the installed copies from `/tmp` (Log L5).
4. **This README (T6).** Built only with the installed copies under `~/.agents/skills/github-post/`, as a user would.

## Test-first evidence

`tests/` holds a unittest suite for `readme_lint.py`, `render.py` and `diagram.py`, a test that validates the four Archify starters, and `tests/test_install.sh` for the installer in a temporary home. Fixtures in `tests/fixtures/` give one README that must pass and one that must produce every finding.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
ARCHIFY_DIR=$PWD/vendor/archify/archify python3 -B -m unittest discover -s tests -p 'test_*.py' -v
```

On 2026-11-28 the first command ran 9 tests, OK with one skip (the Archify test needs `ARCHIFY_DIR`). The second ran all 9, OK; the [screenshot](assets/unittest.png) shows that run.

## Real install verification

Log L5 records the real install on 2026-11-28, on Linux:

- The skills landed in `~/.agents/skills` and `~/.claude/skills`: five `github-post*` directories plus an `archify` symlink to `vendor/archify/archify`.
- The installed `github-post/scripts/readme_lint.py`, run from `/tmp` against the Agent-Youtube README, returned `[]`.
- `archify doctor` printed `Archify is ready.`
- On PATH: mmdc 12.2.0, markdownlint-cli2 0.24.2, shot-scraper 1.12 and freeze v0.2.2.
- lychee 0.24.2 and oxipng 10.2.1 were installed in `~/.cargo/bin`, which was not on PATH in the agent's shell. Call them by full path or add the directory to PATH.
- freeze PNG output crashed with a Go runtime error; SVG output worked and Chrome rendered it to PNG.

## The Archify Flatpak finding

Chrome on the build machine is the Flatpak `com.google.Chrome`. Archify's exporter could not find a browser on its own. Pointing `ARCHIFY_CHROME` at the Flatpak wrapper (`$CHROME_PATH`) launched Chrome, but navigation failed with `net::ERR_FILE_NOT_FOUND`, because the sandboxed browser cannot see the temporary HTML. The direct binary inside the Flatpak (`~/.local/share/flatpak/app/com.google.Chrome/current/active/files/extra/chrome`) with `ARCHIFY_CHROME_NO_SANDBOX=1` exported the SVG. `scripts/browser.py` tries that binary after `chromium` and `google-chrome`, so `diagram.py` and `render.py` work on this setup without extra variables. Use the no-sandbox mode only for trusted local files. The full probe is in the [tools survey](research/tools-survey.md#parent-run-linux-probe-2026-11-28).

## How the README assets were made

Every command ran from the repository root with `skill_dir=~/.agents/skills/github-post`.

| Asset | Source | Command |
| --- | --- | --- |
| `docs/assets/cover.png` (1600×800) | [`assets/src/cover.htm`](assets/src/cover.htm), from the installed `cover.htm` template | `python3 "$skill_dir/scripts/render.py" docs/assets/src/cover.htm docs/assets/cover.png --size 1600x800` |
| `docs/assets/social-preview.png` (1280×640) | [`assets/src/social-preview.htm`](assets/src/social-preview.htm) | Same script, `--size 1280x640` |
| `docs/assets/lint-fail.png`, `unittest.png`, `doctor.png` | `assets/src/*.htm`, from the `screenshot.htm` template with the recorded stdout HTML-escaped into `<pre>` | `render.py … --size 1200x800` (`1200x900` for the tests, `1200x1200` for doctor) |
| `docs/assets/lint-clean.png` | `assets/src/lint-clean.htm`, the run against this README | `render.py … --size 1200x500` |
| `docs/assets/freeze.png` | `freeze docs/diagrams/src/publish.workflow.json --lines 1,30 --window --theme github-dark -o docs/assets/src/freeze-workflow-ir.svg`, embedded in [`assets/src/freeze.htm`](assets/src/freeze.htm) | `render.py … --size 1200x760` |
| `docs/diagrams/*-dark.svg`, `*-light.svg` | [`diagrams/src/`](diagrams/src/) JSON IR | `python3 "$skill_dir/scripts/diagram.py" docs/diagrams/src/<name>.json docs/diagrams/<stem> --archify-dir vendor/archify/archify` |

Each IR passed `node vendor/archify/archify/bin/archify.mjs validate <type> <file> --json` with `ok: true` before export. The first drafts failed: the workflow's main path ran backwards across columns, one ERD table was too narrow for `reference_id`, and three architecture sublabels overflowed their boxes. The fixes were a monotonic main path with a separate return edge, letting Archify size the ERD tables, and one component per tool with short sublabels.

All PNGs were optimized with `~/.cargo/bin/oxipng -o 4 --strip safe --alpha`. Each PNG was then opened at full size and checked for clipping, legibility and private data. The only path visible in a capture is the repository-relative `vendor/archify/archify` and `~/.agents/skills/...`; no user names, tokens or conversations appear.

## Checks run on this README

| Command | Result on 2026-11-28 |
| --- | --- |
| `python3 ~/.agents/skills/github-post/scripts/readme_lint.py README.md --json` | `[]` |
| `~/.local/bin/markdownlint-cli2 README.md 'docs/**/*.md'` | 0 errors |
| `~/.cargo/bin/lychee --offline README.md docs` | 0 errors in local links |
| `~/.cargo/bin/lychee README.md docs` (online, once) | First run: one 404, the Art of README link in the tools survey, which was removed. Second run: 197 OK, 0 errors |
| `python3 -B -m unittest discover -s tests -p 'test_*.py'` | 9 tests, OK (1 skipped without `ARCHIFY_DIR`) |

Not done here: the rendered page on GitHub in both themes and the social preview upload. Those happen when the owner publishes.
