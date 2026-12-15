<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/post-github-logo-white.svg">
    <img src="docs/brand/post-github-logo.svg" width="244" alt="Post-GitHub logo">
  </picture>
</p>

<p align="center">
  <img src="docs/brand/post-github-icon.svg" width="128" height="128" alt="Post-GitHub icon: a document with a pink header bar and three text lines, marked with a green check">
</p>

<h1 align="center">Post-GitHub</h1>

<p align="center"><b>Plan, illustrate and check a GitHub README before you publish it.</b></p>

<p align="center">
  Six agent skills for Pi / Gentle Shell and Claude Code, with README templates and pinned Archify and stack-diagram checkouts. They encode two README styles: the storytold craft READMEs and RamonsDka's own. This README was built with them.
</p>

<p align="center">
  <a href="#license"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue?style=flat-square"></a>
  <a href="CHANGELOG.md"><img alt="Version 2.0.0" src="https://img.shields.io/badge/version-2.0.0-ff8fc3?style=flat-square"></a>
  <a href="#the-six-skills"><img alt="6 skills" src="https://img.shields.io/badge/6%20skills-c77dff?style=flat-square"></a>
  <img alt="Claude Code and Pi skills" src="https://img.shields.io/badge/Claude%20Code%20%C2%B7%20Pi-skills-24242a?style=flat-square">
  <img alt="Python 3 scripts: standard library only" src="https://img.shields.io/badge/Python%203-stdlib%20only-3776AB?style=flat-square">
  <a href="#how-it-works"><img alt="Diagrams: Archify and stack-diagram, pinned" src="https://img.shields.io/badge/diagrams-2%20pinned%20tools-7ee0a0?style=flat-square"></a>
  <a href="docs/methodology.md#real-install-verification"><img alt="Status: tested on Linux" src="https://img.shields.io/badge/status-tested%20on%20Linux-28734e?style=flat-square"></a>
</p>

<p align="center">
  <a href="https://discord.gg/su7STZZpm"><img alt="Discord: DIF" src="https://img.shields.io/badge/DISCORD-DIF%E2%84%A2-5865F2?style=for-the-badge&amp;labelColor=1a1020&amp;logo=discord&amp;logoColor=white"></a>
  <a href="https://discord.gg/JgfTGsaCG"><img alt="Discord: Gentleman Programming" src="https://img.shields.io/badge/DISCORD-GENTLEMAN_PROGRAMMING-5865F2?style=for-the-badge&amp;labelColor=1a1020&amp;logo=discord&amp;logoColor=white"></a>
  <a href="https://www.youtube.com/@RamonsDk-Dev"><img alt="YouTube: @RamonsDk-Dev" src="https://img.shields.io/badge/YOUTUBE-%40RAMONSDK--DEV-FF0000?style=for-the-badge&amp;labelColor=1a1020&amp;logo=youtube&amp;logoColor=white"></a>
  <a href="https://www.facebook.com/RamonsDk.Dev/"><img alt="Facebook: RamonsDk.Dev" src="https://img.shields.io/badge/FACEBOOK-RAMONSDK.DEV-1877F2?style=for-the-badge&amp;labelColor=1a1020&amp;logo=facebook&amp;logoColor=white"></a>
  <a href="https://rdktech.us/"><img alt="Web: rdktech.us" src="https://img.shields.io/badge/WEB-RDKTECH.US-8e44ad?style=for-the-badge&amp;labelColor=1a1020&amp;logo=googlechrome&amp;logoColor=white"></a>
</p>

<p align="center">
  <a href="#getting-started"><b>Install</b></a> ·
  <a href="docs/methodology.md">Methodology</a> ·
  <a href="docs/research/README.md">Research</a> ·
  <a href="https://github.com/tt-a1i/archify">Archify upstream</a>
</p>

<p align="center">
  <img src="docs/assets/cover.png" width="100%" alt="Post-GitHub cover: the build of this README in four steps. 01 Register: English hybrid, a craft header with a ramonsdev receipt and community row. 02 Visuals: 5 captures of real terminal output rendered with render.py. 03 Diagrams: 3 times 2 SVGs, Archify architecture, workflow and ERD in dark and light. 04 Lint gate: 0 findings from readme_lint.py, markdownlint-cli2 and lychee; the owner publishes.">
  <br>
  <sub>Illustrated cover rendered from <a href="docs/assets/src/cover.htm">cover.htm</a>. The numbers come from the 2026-11-28 build of this README.</sub>
</p>

> [!IMPORTANT]
> **What was tested for 0.1.0:** the real-home install (skills, toolkit, Archify link), the 9-test unittest suite, Archify validation and SVG export of the three diagrams below, `render.py` for every PNG here, and `readme_lint.py`, markdownlint-cli2 and lychee (offline) on this README.
>
> **Where and when:** Linux, 2026-11-28. Python 3.12.3, Node.js v24.21.0, Archify `d6b0f71`, Flatpak Google Chrome, freeze v0.2.2, mmdc 12.2.0, markdownlint-cli2 0.24.2, lychee 0.24.2, oxipng 10.2.1, shot-scraper 1.12.
>
> **Not tested:** macOS, Windows, other browsers, the GitHub Actions example, and `install.sh --with-tools` from a home without those tools. freeze PNG output crashes on this machine; the [SVG route](skills/github-post-visuals/references/terminal-captures.md#freeze-for-a-still) is what was used.

<p align="center">
  <a href="#what-it-does">What it does</a> ·
  <a href="#the-two-registers">The two registers</a> ·
  <a href="#the-six-skills">The six skills</a> ·
  <a href="#toolkit">Toolkit</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#data-model">Data model</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#research">Research</a> ·
  <a href="#methodology">Methodology</a> ·
  <a href="#proposals">Proposals</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#license">License</a>
</p>

## What it does

Ask your agent for a README, a cover, a diagram or a lint pass. The skills tell it which header order to follow, which badges are allowed, how to caption a screenshot, when an ERD is worth drawing and which checks to run before you publish. The scripts do the mechanical parts: `readme_lint.py` checks structure, `render.py` turns local HTML into a PNG with headless Chrome, and `diagram.py` exports an Archify diagram as dark and light SVGs.

For a new README, the [structure blueprint](skills/github-post/references/structure-blueprint.md) sets the order: cover, verified badges and index, then purpose, usage, trade-offs and installation, with License last. It covers manual and agent-assisted setup. For an existing README, [incremental audit mode](skills/github-post/references/audit-mode.md) scores what's there and patches only authorized findings. A full rewrite needs a reason and separate approval.

The cover, [screenshots](#screenshots) and three diagrams on this page come from the original toolkit build. [Methodology](docs/methodology.md#how-the-readme-assets-were-made) lists the command behind each file.

## The two registers

A register is the set of header and tone conventions a README follows. The skills ask you to pick one, or to name an explicit hybrid.

| | `craft` | `ramonsdev` |
| --- | --- | --- |
| Observed in | storytold upstream READMEs ([SoundCraft](https://github.com/storytold/soundcraft), FilmCraft, GridCraft) | RamonsDka's own repos ([notebooklm-gentle-mcp](https://github.com/RamonsDka/notebooklm-gentle-mcp), gentle-supervisores) |
| Opening | Dark/light logo `<picture>`, 128 px icon, `<h1>`, bold tagline | Illustrated `banner.svg` inside a centered `<div>` |
| Badges | Static `flat-square`, semantic colors; no stars, CI or last commit | `for-the-badge`, `labelColor=1a1020`, pink, violet and green; real stars, CI and last commit |
| Community | One Discord badge and a `[!NOTE]` welcome | A row of the author's real community links |
| Hero | A real app screenshot at full width | Terminal or web result at 92% |
| Evidence | Measured status and parity tables | `[!IMPORTANT]` receipt: what, where, when, and what was not tested |
| Diagrams | None in the sampled READMEs | Mermaid or an exported SVG |
| Language | English | Spanish (voseo) |

This README is the English hybrid that [Agent-Youtube](https://github.com/RamonsDka/agent-youtube) set: a craft opening, a ramonsdev community row, and the tested receipt above. The [style catalog](docs/research/style-catalog.md) has the full header order for both registers.

## The six skills

Each skill is a `SKILL.md` with a short contract and links to its reference guides. Ask for one by name, or let the agent route from the trigger words.

| Skill | Use it to | References |
| --- | --- | --- |
| [`github-post`](skills/github-post/SKILL.md) | Plan or audit a README before publication; ships the toolkit | blueprint, preflight, audit mode, asset sources, proposals |
| [`github-post-header`](skills/github-post-header/SKILL.md) | Build the first screen: logo, tagline, badges, hero, index | header recipes, badges, snippets |
| [`github-post-visuals`](skills/github-post-visuals/SKILL.md) | Make covers, terminal stills, screenshots and social previews | capture, cover design, alt text and captions, privacy checklist, optimization, terminal captures |
| [`github-post-diagrams`](skills/github-post-diagrams/SKILL.md) | Render a compact architecture, workflow or ERD with Archify or Mermaid | diagram choice, size and palette, IR starters, embedding |
| [`github-post-stack`](skills/github-post-stack/SKILL.md) | Draw a logo-first technology map and generate fallback icons | [stack-diagram recipe](skills/github-post-stack/references/stack-diagram.md) |
| [`github-post-lint`](skills/github-post-lint/SKILL.md) | Run the structure, Markdown and link checks | lint rule IDs, configs, Actions example |

## Toolkit

The installer copies three scripts and five templates into the installed `github-post` skill, so authoring does not need this checkout. The scripts use only the Python standard library.

| Script | What it does | Exit codes |
| --- | --- | --- |
| `readme_lint.py README.md [--register craft\|ramonsdev] [--json]` | Index coverage, anchors, relative targets, alt text, hero caption, badge policy, License last, tagline length | 0 clean, 1 findings, 2 usage |
| `render.py page.htm out.png --size 1600x800` | Renders local HTML to PNG with headless Chrome, including the Flatpak Chrome binary | 0 rendered, 1 failed, 2 usage |
| `diagram.py src/x.erd.json docs/diagrams/x` | Exports `x-dark.svg` and `x-light.svg` from Archify JSON IR | 0 exported, 1 failed, 2 usage |

Templates: `README.craft.md`, `README.ramonsdev.md`, `cover.htm` (1600×800), `social-preview.htm` (1280×640) and `screenshot.htm` (1200×800). The installed `github-post-stack` skill also includes `scripts/fallback_icon.py`, a standard-library script that generates an SVG monogram when no usable icon exists.

External tools, with the verdicts from the [tools survey](docs/research/tools-survey.md). `install.sh --with-tools` installs the ones marked *with-tools* if they are missing.

| Tool | Role | Status |
| --- | --- | --- |
| [Archify](https://github.com/tt-a1i/archify) | Architecture, workflow and ERD SVGs | ADOPT, installed by default (pinned) |
| [stack-diagram](https://github.com/caru-ini/stack-diagram) | Logo-first stack maps as light and dark PNGs | Installed by default (pinned); see the [rendering prerequisites](skills/github-post-stack/references/stack-diagram.md#preflight) |
| Headless Chrome | Renders covers, captures and Archify exports | ADOPT, uses your existing Chrome |
| [freeze](https://github.com/charmbracelet/freeze) | Terminal and code stills | ADOPT, *with-tools* |
| [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) (`mmdc`) | Static Mermaid SVGs | ADOPT, *with-tools* |
| [shot-scraper](https://github.com/simonw/shot-scraper) | Scripted web page captures | ADOPT, *with-tools* |
| [lychee](https://github.com/lycheeverse/lychee) | Broken-link check | ADOPT, *with-tools* |
| [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) | Markdown formatting check | ADOPT, *with-tools* |
| [oxipng](https://github.com/shssoichiro/oxipng) | PNG optimization | ADOPT, *with-tools* |
| [VHS](https://github.com/charmbracelet/vhs), [asciinema](https://github.com/asciinema/asciinema) + [agg](https://github.com/asciinema/agg) | Animated terminal demos | OPTIONAL |
| [Vale](https://vale.sh/), [SVGO](https://github.com/svg/svgo), [D2](https://github.com/terrastruct/d2) | Prose style, SVG size, another diagram language | OPTIONAL |

## How it works

The skills hold the rules. The references, templates and scripts carry them out, and the external tools write or check the files that end up in your repository.

The [compact, colorful Archify rule](skills/github-post-diagrams/references/compact-colorful.md) allows at most one architecture, workflow or ERD figure of each kind. Its two themes count as one figure. Use color to distinguish roles, no more than eight nodes, and an embed width of at most 720 px. Use `github-post-stack` when logos explain the stack better: it caps the map at eight nodes and each optimized PNG at 250,000 bytes. The diagrams below document the original build.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/toolkit-dark.svg">
    <img src="docs/diagrams/toolkit-light.svg" width="100%" alt="Architecture: Five skills link to References, copy Templates and run Python scripts. References give recipes to freeze and mmdc, configs to lychee and markdownlint-cli2, and flags to oxipng. Python scripts call Archify through diagram.py, Chrome through render.py, and check the README with readme_lint.py. Every tool, and the templates, feed README and assets in docs/assets and docs/diagrams.">
  </picture>
  <br>
  <sub>Archify architecture diagram from <a href="docs/diagrams/src/toolkit.architecture.json">toolkit.architecture.json</a>, drawn from the files in this repository.</sub>
</p>

The publish workflow is a straight line with one loop: lint findings go back to the author, and nothing is published until the owner says so.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/publish-dark.svg">
    <img src="docs/diagrams/publish-light.svg" width="100%" alt="Workflow in three lanes. Author: Pick a register (craft, ramonsdev, hybrid), Header (logo, badges, index), Visuals (cover, captures), Diagrams (Archify or Mermaid). Checks: Lint (readme_lint, lychee); on findings, Fix findings (no rule disabled) and revise the header; when clean, Publish checklist (themes, privacy). Owner: on pass, Ask the owner before publishing.">
  </picture>
  <br>
  <sub>Archify workflow diagram from <a href="docs/diagrams/src/publish.workflow.json">publish.workflow.json</a>, following the <a href="skills/github-post/references/workflow.md">workflow reference</a>.</sub>
</p>

## Data model

There is no database. This ERD models the skill pack's own files to show what references what: a skill bundles references, templates and scripts; scripts invoke tools and render assets; rules live in references and some are checked by a script.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/skill-pack-dark.svg">
    <img src="docs/diagrams/skill-pack-light.svg" width="100%" alt="ERD with seven entities. Skill (id, name) has zero or more Reference, Template and Script rows, each with skill_id. Script (id, skill_id, file) can invoke many Tool (id, command) and renders zero or more Asset (id, script_id, file). Rule (id, reference_id, rule_id, script_id) is documented in one Reference and optionally checked by one Script.">
  </picture>
  <br>
  <sub>Conceptual Archify ERD from <a href="docs/diagrams/src/skill-pack.erd.json">skill-pack.erd.json</a>. Keys and cardinalities describe the file layout, not a real schema.</sub>
</p>

## Getting started

You need Bash, Git, Python 3, Node.js 18 or newer and Chrome or Chromium. Archify needs no `npm install`. Rendering stack maps requires Python 3.9+, `oxipng` and a working browser route. See the [stack-diagram preflight](skills/github-post-stack/references/stack-diagram.md#preflight) for Playwright or the local Chrome alternative.

```bash
git clone https://github.com/RamonsDka/post-github && cd post-github
bash install.sh --dry-run    # print every action, write nothing
bash install.sh              # skills, toolkit and pinned diagram checkouts
```

Start a new Pi or Claude Code session so the skills are discovered. Set `SKIP_ARCHIFY=1` or `SKIP_STACK_DIAGRAM=1` to skip the corresponding checkout. Set both to copy the skills and toolkit without fetching either checkout.

For the optional CLIs, run `bash install.sh --with-tools`. It uses an npm prefix in `~/.local` for mmdc and markdownlint-cli2, `uv tool install` for shot-scraper, Cargo for lychee and oxipng, and a checksum-verified freeze release.

> [!NOTE]
> lychee and oxipng land in `~/.cargo/bin`, and mmdc, markdownlint-cli2, shot-scraper and freeze in `~/.local/bin`. Agent shells often start without `~/.cargo/bin` on PATH. Call the tools by full path or add `export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"` to your shell profile.

<details>
<summary>What the installer changes</summary>

| Location | Change |
| --- | --- |
| `vendor/archify/` | Sparse checkout of `tt-a1i/archify` at `d6b0f71`, only the `archify/` directory. Gitignored. |
| `vendor/stack-diagram/` | Sparse checkout of `caru-ini/stack-diagram` at `7165b89`, using the `skills/stack-diagram/` subtree. Gitignored. The wrapper uses it directly; there is no separate global `stack-diagram` skill link. |
| `~/.agents/skills/` and `~/.claude/skills/` | Copies the six `github-post*` skills, adds the scripts and templates to `github-post`, and links `archify` to the vendor checkout. |
| `~/.local/state/post-github/` | Receipts for what the installer created, so `uninstall.sh` can remove owned, unmodified checkouts and owned optional tools. |

Existing or locally edited skill directories are kept, not overwritten. Before updating a checkout used for a previous install, preview removal with `bash uninstall.sh --dry-run` and uninstall from that checkout at the previously installed version. Review any skills the uninstaller keeps before reinstalling. Override the destinations with `POST_GITHUB_AGENTS_SKILLS_DIR` and `POST_GITHUB_CLAUDE_SKILLS_DIR`.

</details>

## Usage

Say "sube esto a GitHub" or "upload this to GitHub" to start `github-post`. It runs [capability preflight](skills/github-post/references/capability-preflight.md) for screenshots, image generation, web lookups and GitHub access. It reports what's missing and suggests alternatives before using the network or installing anything. The [asset catalog](skills/github-post/references/resources.md) lists sources and attribution checks for icons, badges and images. The skill asks for approval before creating a repo or pushing.

You can also ask for a README directly:

> Use `github-post` to write the README for this repo in the ramonsdev register. Render a cover, capture the test run, and lint it before showing me.

Or for a single diagram:

> Use `github-post-diagrams` to draw an ERD from `migrations/`, dark and light, and embed it with a caption.

> Use `github-post-stack` to draw a small logo map of the web app, API and worker. Verify their connections in the repo.

<details>
<summary>Run the scripts directly</summary>

From the root of the repository you are documenting:

```bash
skill_dir=~/.agents/skills/github-post
python3 "$skill_dir/scripts/readme_lint.py" README.md --json
python3 "$skill_dir/scripts/render.py" docs/assets/src/cover.htm docs/assets/cover.png --size 1600x800
python3 "$skill_dir/scripts/diagram.py" docs/diagrams/src/orders.erd.json docs/diagrams/orders \
  --archify-dir ~/.agents/skills/archify
~/.cargo/bin/oxipng -o 4 --strip safe --alpha docs/assets/cover.png
~/.local/bin/markdownlint-cli2 README.md 'docs/**/*.md'
~/.cargo/bin/lychee README.md 'docs/**/*.md'
```

Copy the templates from `$skill_dir/assets/templates/` and replace every `{{PLACEHOLDER}}`.

</details>

## Screenshots

Terminal output from the 2026-11-28 build, rendered with `render.py` from the [capture sources](docs/assets/src/). Click a preview for full size.

<table>
  <tr>
    <td width="50%"><a href="docs/assets/lint-fail.png"><img src="docs/assets/lint-fail.png" alt="readme_lint.py run on tests/fixtures/fail.md, exit 1, with 11 findings: tagline 130 characters, hero without caption, missing missing.png and missing.md, unresolved anchor #wrong, #install, #license and #credits missing from the index, two images without alt text, and License not the last H2."></a></td>
    <td width="50%"><a href="docs/assets/lint-clean.png"><img src="docs/assets/lint-clean.png" alt="readme_lint.py run on this README.md with --json, printing an empty JSON array and exit 0."></a></td>
  </tr>
  <tr>
    <td><b>Lint the failing fixture.</b> Recorded output of the installed <code>readme_lint.py</code> on <code>tests/fixtures/fail.md</code>, which exists to trigger every rule.</td>
    <td><b>Lint this README.</b> Recorded output of the same script on the final README: no findings.</td>
  </tr>
  <tr>
    <td><a href="docs/assets/unittest.png"><img src="docs/assets/unittest.png" alt="unittest run with ARCHIFY_DIR set, listing 9 tests, all ok: Archify example validation, six readme_lint tests, render capture and usage, and diagram rejecting an unknown type. Ran 9 tests in 1.801s, OK."></a></td>
    <td><a href="docs/assets/doctor.png"><img src="docs/assets/doctor.png" alt="archify doctor output: 28 checks marked ok, from Node.js v24.21.0, including all ten diagram renderers, ending with Archify is ready."></a></td>
  </tr>
  <tr>
    <td><b>Run the tests.</b> Recorded unittest run with the Archify example test enabled.</td>
    <td><b>Check Archify.</b> Recorded <code>archify doctor</code> run against the pinned checkout.</td>
  </tr>
  <tr>
    <td><a href="docs/assets/freeze.png"><img src="docs/assets/freeze.png" alt="freeze window with GitHub dark syntax colors showing lines 1 to 30 of publish.workflow.json: schema_version 2, the meta block, three lanes Author, Checks and Owner, the mainPath, eight nodes and the first two edges."></a></td>
    <td></td>
  </tr>
  <tr>
    <td><b>Capture with freeze.</b> freeze wrote an SVG of the workflow IR, which <code>render.py</code> turned into this PNG; freeze's PNG output crashes on this machine.</td>
    <td></td>
  </tr>
</table>

## Research

[`docs/research/`](docs/research/README.md) holds the analysis behind the skills: the [style catalog](docs/research/style-catalog.md) of recent READMEs from RamonsDka's repos and the storytold forks, the [tools survey](docs/research/tools-survey.md) with the Linux probe of Archify export, and the [decisions](docs/research/decisions.md) on which patterns and tools to adopt.

## Methodology

[How Post-GitHub was built and verified](docs/methodology.md) covers the ODD task record, the test-first suite, the real install check, the Archify Flatpak finding, and the command that produced each asset on this page.

## Proposals

[Optional publication work](skills/github-post/references/proposals.md) lists extras the skills offer without doing them on their own: social preview, topics, releases, a changelog, contributing and security files, VHS demos and issue templates, each with its cost and when to adopt it. This repo has adopted the changelog and the social preview ([`docs/assets/social-preview.png`](docs/assets/social-preview.png), 1280×640).

## Credits

- [Archify](https://github.com/tt-a1i/archify) by tt-a1i, Apache-2.0, pinned to [`d6b0f71`](https://github.com/tt-a1i/archify/tree/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify). It draws all three diagrams on this page.
- [stack-diagram](https://github.com/caru-ini/stack-diagram) by caru-ini, MIT, pinned to [`7165b89`](https://github.com/caru-ini/stack-diagram/tree/7165b892bfabc6541da626d64e2821d6e007f971/skills/stack-diagram). It supplies the stack-map template and rendering scripts.
- The storytold craft READMEs ([SoundCraft](https://github.com/storytold/soundcraft) and its sibling apps) are the style reference for the craft register. Their names and brand marks belong to their authors and are not used here.
- [Shields.io](https://shields.io/) serves the badges.
- [freeze](https://github.com/charmbracelet/freeze) (MIT), [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli), [shot-scraper](https://github.com/simonw/shot-scraper) (Apache-2.0), [lychee](https://github.com/lycheeverse/lychee) (Apache-2.0/MIT), [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) (MIT) and [oxipng](https://github.com/shssoichiro/oxipng) (MIT) are installed separately and keep their own licenses.

## License

Post-GitHub is released under the [MIT License](LICENSE). The Archify and stack-diagram checkouts in `vendor/` retain their own licenses and notices. Stack-diagram's fonts and logos have [separate terms](skills/github-post-stack/references/stack-diagram.md#github-embed-and-attribution).
