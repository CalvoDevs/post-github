# Lint gates

`readme_lint.py` uses Python 3 and no third-party packages. Run it using the copy in the Post-GitHub checkout. It writes no files and makes no network requests:

```sh
python3 scripts/readme_lint.py /path/to/project/README.md --register craft
python3 scripts/readme_lint.py /path/to/project/README.md --register ramonsdev --json
```

| Rule | Checks |
| --- | --- |
| `index-coverage` | Every H2 is linked before the first H2; both HTML and Markdown links count. |
| `anchor-target` | Local README fragments resolve to headings or explicit HTML IDs. |
| `relative-target` | Relative link and image paths, including simple `srcset` entries, exist beside the README. Run from an intact checkout for a meaningful result. |
| `image-alt` | Text is nonempty or explicitly empty for deliberate decoration (`alt=""` or `![](...)`). Verify decorative status by hand. |
| `hero-caption` | The last non-Shields header image has an adjacent `<sub>`, `<figcaption>` or italic caption before the first H2. |
| `badge-policy` | Craft Shields use flat-square except Discord and no GitHub stars, forks or downloads. Ramonsdev Shields use for-the-badge with dark `labelColor`. Omit `--register` for a hybrid. Check local badges and color choices by hand. |
| `license-last` | License, Licence or Licencia is the final H2; combined credits are allowed. |
| `tagline` | The bold opening tagline is present and under 120 visible characters. |

Specify `--disable RULE` once per named exception. Text findings include path, line and rule; `--json` emits an array with `rule`, `line` and `message`. Exit codes: `0` clean, `1` findings, `2` invalid invocation or unreadable input. The parser targets the pack's Markdown/HTML conventions, not all GitHub Flavored Markdown. Confirm generated fragments on GitHub, especially deeply nested Markdown, headings that are repeated, and links into other documents.

From the target repo root, run the other gates:

```sh
lychee --offline README.md 'docs/**/*.md'
lychee README.md 'docs/**/*.md'
markdownlint-cli2 README.md 'docs/**/*.md'
```

Quote globs to let each tool handle them; omit `docs/**/*.md` if the repo has no docs. The online pass checks external URLs. Retry rate limits or transient errors separately before marking a link verified. Preserve intentional README HTML with a narrow markdownlint configuration (for example an `MD033` allowed-element list for `picture`, `source`, `sub`, and table markup) rather than ignoring all Markdown findings. Check About text, social preview, SPDX notice, provenance and image privacy by hand.
