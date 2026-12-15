# Lint gates

Use Python 3 and the `readme_lint.py` shipped inside `github-post`; it writes no files and makes no network requests. Pass the target README path so relatives resolve beside that README. From the target repo root, set `skill_dir` to the installed `github-post` directory (or the Post-GitHub checkout root for scripts):

```sh
python3 "$skill_dir/scripts/readme_lint.py" README.md --register craft
python3 "$skill_dir/scripts/readme_lint.py" README.md --register calvodev --json
```

Choose one register; omit `--register` for an explicit hybrid. Run `--disable RULE` once per documented exception. JSON contains objects with `rule`, `line`, and `message`; text uses `path:line: [rule] message`. Exit `0` means clean, `1` means findings, and `2` means invalid invocation or unreadable input. A clean result is `[]` in JSON, no output in text.

## Rule IDs and example repairs

Examples refer to the bundled linter and its failing fixture; style sources are [SoundCraft](https://github.com/storytold/soundcraft), [Agent-Youtube](https://github.com/RamonsDka/agent-youtube), and the [style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md). Pair the local checks with the two tools in the [research decisions](https://github.com/RamonsDka/post-github/blob/main/docs/research/decisions.md#6-require-three-readme-checks-s5).

| ID | Example finding | Fix |
| --- | --- | --- |
| `index-coverage` | `Missing from the header index: #install` | Add `<a href="#install">Install</a>` before the first H2. Index every H2, including License. |
| `anchor-target` | `Unresolved anchor: #wrong` | Use the actual heading ID or an explicit HTML ID. Check GitHub's generated anchors, including repeated heading suffixes. |
| `relative-target` | `Missing relative target: missing.png` | Commit the intended file beside the README-relative path or correct the link, including `picture` sources. Check case and names. |
| `image-alt` | `Image needs literal alt text, or explicit empty alt for decoration.` | Add `alt="Hook score 67 (WORKABLE)"` for evidence; use `alt=""` only for decoration, like the redundant icons in SoundCraft's family table. |
| `hero-caption` | `Give the hero image an adjacent provenance caption.` | Put `<br>` and `<sub>Rendered from a recorded drafting demo.</sub>` directly after the header's last non-Shields image. A nonempty `<figcaption>` or adjacent italic Markdown caption also works. |
| `badge-policy` | `Craft badges must not show stars, forks, or downloads.` | Use semantic `flat-square` Shields badges; only the craft Discord row may be `for-the-badge`. CalvoDev requires `for-the-badge` with `labelColor=050b1a` or `0a1428`; `1a1020` and `14242d` are still accepted for existing READMEs. Check local badges and their claims by hand. |
| `license-last` | `Move License to the last H2.` | Put Credits before License, or use `## License and credits` as the last H2. Licence and Licencia also match. |
| `tagline` | `Tagline must be under 120 characters (found 130).` | Put a short bold sentence after the main title and before the first H2, e.g. `**Draft and check your YouTube content before you publish.**` Match About by hand. |

The parser covers this pack's Markdown/HTML, not all GitHub Flavored Markdown. Compare section purposes against the core skill's structure blueprint during DIFF-AUDIT; the linter does not require literal blueprint headings or reorder existing prose. It can't confirm cross-document fragments, remote status, actual readability, privacy or provenance. Open both themes, mobile width, index links and images. Never fix a lint finding by adding fake alt text, an empty caption or a false license.

## Markdown and link configuration

Copy `.markdownlint-cli2.jsonc` to the target repository. This permits the HTML used by the sampled headers, picture blocks and tables; it doesn't disable Markdown checks for unlisted HTML. Wide image attributes, tables and URLs are why line length is disabled. The top-of-file heading rule is disabled because the logo precedes the HTML H1; confirm the title by hand.

```jsonc
{
  "config": {
    "MD013": false,
    "MD041": false,
    "MD033": {
      "allowed_elements": [
        "a", "b", "br", "details", "div", "figcaption", "figure", "h1", "h2", "h3", "i", "img", "kbd",
        "code", "p", "picture", "source", "strong", "sub", "summary", "table", "tbody", "td", "th", "thead", "tr"
      ]
    }
  },
  "globs": ["README.md", "docs/**/*.md"]
}
```

Copy `lychee.toml` to the target root when needed. Run `--offline` for the local pass. Ask before reaching the network for remote checks; if permission or tooling is missing, report them as unverified. Don't whitelist 403s or 404s just to make CI green; document narrowly scoped exceptions after checking the link yourself.

```toml
max_retries = 2
timeout = 20
no_progress = true
```

```sh
markdownlint-cli2
lychee --offline README.md 'docs/**/*.md'
lychee README.md 'docs/**/*.md'
```

Quote globs so the tools expand them; omit the docs glob for a repo without docs. `install.sh --with-tools` puts lychee in `~/.cargo/bin` and markdownlint-cli2 in `~/.local/bin`. If either is missing from PATH in the agent's shell, call it by full path (`~/.cargo/bin/lychee`, `~/.local/bin/markdownlint-cli2`) or add both directories to PATH. Compare local versus remote failures, recheck temporary rate limits and follow redirects in the browser.

## Optional Actions workflow

Example `.github/workflows/readme-checks.yml`, not installed by this pack. It assumes a Post-GitHub checkout layout (`scripts/readme_lint.py` in the workflow repo). For another repo, provide the same script from a pinned toolkit source and set its path explicitly. Add a register only when the repo uses that register. Use separately installed tool versions pinned by your repo; verify version pins and action references before adoption.

```yaml
name: README checks
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  readme:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 scripts/readme_lint.py README.md
      - run: npx --yes markdownlint-cli2@0.17.2
      - uses: lycheeverse/lychee-action@v2
        with:
          args: "README.md docs/**/*.md"
          fail: true
```

This workflow doesn't inspect GitHub's rendering or metadata. Keep that manual gate even when all jobs pass.