<p align="center">
  <img src="docs/assets/cover.png" width="100%" alt="Post-GitHub v2 on a navy grid, with the circular CalvoDev logo and the words Six agent skills.">
  <br>
  <sub>Illustrated cover rendered from <a href="docs/assets/src/cover.htm">cover.htm</a> with CalvoDev's supplied logo.</sub>
</p>

<h1 align="center">Post-GitHub</h1>

<p align="center"><b>Plan, illustrate and check a GitHub README before you publish it.</b></p>

<p align="center">
  Six agent skills for Pi / Gentle Shell and Claude Code, with README templates and pinned Archify and stack-diagram checkouts. This README was built with them.
</p>

<p align="center">
  <a href="CHANGELOG.md"><img alt="Version 2.0.0" src="https://img.shields.io/badge/Version-2.0.0-2563eb?style=for-the-badge&amp;labelColor=050b1a"></a>
  <a href="#license"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-22d3ee?style=for-the-badge&amp;labelColor=050b1a"></a>
  <a href="#whats-included"><img alt="Python toolkit scripts" src="https://img.shields.io/badge/Stack-Python-2563eb?style=for-the-badge&amp;labelColor=050b1a&amp;logo=python&amp;logoColor=white"></a>
  <a href="#installation"><img alt="Bash installer" src="https://img.shields.io/badge/Stack-Bash-3b82f6?style=for-the-badge&amp;labelColor=050b1a&amp;logo=gnu-bash&amp;logoColor=white"></a>
  <a href="#requirements"><img alt="Node.js runs Archify" src="https://img.shields.io/badge/Stack-Node.js-2563eb?style=for-the-badge&amp;labelColor=050b1a&amp;logo=nodedotjs&amp;logoColor=white"></a>
</p>

<p align="center">
  <a href="https://discord.gg/gbRjqCsv7"><img alt="Discord: CalvoDev" src="https://img.shields.io/badge/Discord-CalvoDev-5865F2?style=for-the-badge&amp;labelColor=050b1a&amp;logo=discord&amp;logoColor=white"></a>
  <a href="https://www.youtube.com/@Calvo-Dev"><img alt="YouTube: @Calvo-Dev" src="https://img.shields.io/badge/YouTube-%40Calvo--Dev-FF0000?style=for-the-badge&amp;labelColor=050b1a&amp;logo=youtube&amp;logoColor=white"></a>
  <a href="https://wiki.rdktech.us/"><img alt="CalvoDev Wiki" src="https://img.shields.io/badge/Wiki-CalvoDev-22d3ee?style=for-the-badge&amp;labelColor=050b1a&amp;logo=readthedocs&amp;logoColor=white"></a>
</p>

<p align="center">
  <a href="#what-it-is">What it is</a> ·
  <a href="#what-it-does">What it does</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#where-its-used">Where it's used</a> ·
  <a href="#how-to-use">How to use</a> ·
  <a href="#why-use-it">Why use it</a> ·
  <a href="#advantages">Advantages</a> ·
  <a href="#limitations">Limitations</a> ·
  <a href="#requirements">Requirements</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#whats-included">What's included</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#resources-and-credits">Resources and credits</a> ·
  <a href="#community">Community</a> ·
  <a href="#license">License</a>
</p>

> [!IMPORTANT]
> On Linux with Python 3.12.3 and Node.js 24.21.0, the 2026-12-15 run passed all 20 Python tests with the pinned Archify checkout enabled. The local README checks and diagram exports ran from this checkout. This run did not reinstall the skills, check external links or render the page on GitHub.

## What it is

Post-GitHub is an agent skill pack for people who write, maintain or publish GitHub READMEs. It ships two registers: `craft` for a screenshot-led product tour, and `calvodev` for an illustrated cover, a test receipt and the author's community links. This page uses the CalvoDev register in English. The [style catalog](docs/research/style-catalog.md#header-anatomy-in-order) shows both layouts.

## What it does

Ask your agent for a README, a cover, a diagram or a lint pass. The skills tell it which header order to follow, which badges are allowed, how to caption a screenshot, when an ERD is worth drawing and which checks to run before you publish. The scripts do the mechanical parts: `readme_lint.py` checks structure, `render.py` turns local HTML into a PNG with headless Chrome, and `diagram.py` exports an Archify diagram as dark and light SVGs.

For a new README, the [structure blueprint](skills/github-post/references/structure-blueprint.md) sets the order: cover, verified badges and index, then purpose, usage, trade-offs and installation, with License last. It covers manual and agent-assisted setup. For an existing README, [incremental audit mode](skills/github-post/references/audit-mode.md) scores what's there and patches only authorized findings. A full rewrite needs a reason and separate approval.

## How it works

The skills hold the rules. The references, templates and scripts carry them out, and the external tools write or check the files that end up in your repository.

The agent checks which tools and permissions are available, audits an existing README or plans a new one, then recommends edits. After you agree on the edits, it checks the draft and revises any findings. Publishing requires separate approval of the exact action and destination; without it, the draft stays local.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/publish-dark.svg">
    <img src="docs/diagrams/publish-light.svg" width="720" alt="Workflow with Author, Checks and Owner lanes: Request, Preflight, Audit or plan, Recommend, Review draft, then Approve? Findings loop back through Fix findings; a no leads to Keep draft.">
  </picture>
  <br>
  <sub>Archify workflow generated from <a href="docs/diagrams/src/publish.workflow.json">publish.workflow.json</a> and based on the <a href="skills/github-post/references/workflow.md">skill workflow</a>.</sub>
</p>

## Where it's used

- First public README for a CLI, library or agent skill: plan the cover, first-use example and install steps.
- Existing README with stale commands or links: score it and patch the findings without replacing good copy.
- Release with a new workflow or screen: capture the new behavior from a real run or a labeled fixture.

The [research notes](docs/research/README.md) explain which examples informed the skills. [Methodology](docs/methodology.md) records the original Post-GitHub build and install checks.

## How to use

After [installation](#installation), open the repository you want to document in a fresh Pi or Claude Code session. Say **"sube esto a GitHub"** or **"upload this to GitHub"**. Expect a [capability preflight](skills/github-post/references/capability-preflight.md), an audit or plan, and recommendations. The trigger alone does not authorize a push.

You can also ask for a README or a diagram directly:

> Use `github-post` to write the README for this repo in the calvodev register. Render a cover, capture the test run, and lint it before showing me.
>
> Use `github-post-diagrams` to draw an ERD from `migrations/`, dark and light, and embed it with a caption.

From this checkout, try the linter without installing the skills:

```bash
python3 scripts/readme_lint.py --register calvodev --json README.md
```

A clean README prints `[]` and exits 0. See [Screenshots](#screenshots) for the clean output and the failing fixture.

## Why use it

Use the pack when an agent needs to inspect the repository before it can explain what the project does. For an isolated typo or link correction, edit the Markdown directly.

## Advantages

- The audit rubric ties proposed edits to findings instead of replacing the whole page.
- Local HTML and JSON sources let you rebuild images when the README changes.
- The bundled linter checks anchors, local targets, alt attributes and badge policy without a network request.

## Limitations

- The linter cannot verify whether a screenshot is private, whether its caption is true, or how GitHub renders the page.
- Image rendering needs a browser; fetching icons or checking external links may need network access. A missing tool is a preflight finding, not a reason to install it without asking.
- The documented real-home verification was on Linux. macOS and Windows installs were not verified here.

## Requirements

- Pi / Gentle Shell or Claude Code for skill discovery; Bash and Git to install from source. The default installer needs write access to the checkout, skill destinations and its state directory, and network access for missing vendor checkouts.
- Python 3 for the standard-library toolkit. Stack maps need Python 3.9+ and `oxipng`.
- Node.js 18+ for Archify (no `npm install`). HTML captures and Archify SVG exports need Chrome or Chromium. The pinned stack PNG renderer uses Playwright with Chromium; see the [local Chrome alternative](skills/github-post-stack/references/stack-diagram.md#lay-out-and-render-a-small-diagram).
- No GitHub account is needed for local lint or exports. Publishing needs access to the target repository and separate owner approval.

## Installation

### Manual

```bash
git clone https://github.com/RamonsDka/post-github
cd post-github
bash install.sh --dry-run
bash install.sh
```

Inspect the dry-run plan before installing. Start a new Pi or Claude Code session and ask it to find `github-post` and report its preflight without making edits. The six skills and toolkit should be present; the pinned checkouts appear unless skipped.

### With an AI agent

```text
Install Post-GitHub from https://github.com/RamonsDka/post-github using the README's manual steps.
Confirm the source revision and skill destinations with me before changing anything.
Ask before cloning, fetching vendor tools, installing optional CLIs or using an account.
Run bash install.sh --dry-run and show me the plan. Wait for approval before bash install.sh.
Then verify all six skill files in the approved destinations and run the bundled linter
on the project README. Report what changed and what was skipped. Do not publish anything.
```

### Installer flags and paths

| Setting | Effect |
| --- | --- |
| `--dry-run` | Print the install plan without writing files. |
| `--with-tools` | Install missing optional CLIs: Mermaid CLI, markdownlint-cli2, shot-scraper, lychee, oxipng and freeze. |
| `SKIP_ARCHIFY=1` | Skip the Archify checkout and skill link. |
| `SKIP_STACK_DIAGRAM=1` | Skip the stack-diagram checkout; the wrapper skill is still copied. |

lychee and oxipng land in `~/.cargo/bin`; the other optional tools use `~/.local/bin`. Call them by full path if those directories are not on PATH.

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

## What's included

### The six skills

Each skill is a `SKILL.md` with a short contract and links to its reference guides. Ask for one by name, or let the agent route from the trigger words.

| Skill | Use it to | References |
| --- | --- | --- |
| [`github-post`](skills/github-post/SKILL.md) | Plan or audit a README before publication; ships the toolkit | blueprint, preflight, audit mode, asset sources, proposals |
| [`github-post-header`](skills/github-post-header/SKILL.md) | Build the first screen: logo, tagline, badges, hero, index | header recipes, badges, snippets |
| [`github-post-visuals`](skills/github-post-visuals/SKILL.md) | Make covers, terminal stills, screenshots and social previews | capture, cover design, alt text and captions, privacy checklist, optimization, terminal captures |
| [`github-post-diagrams`](skills/github-post-diagrams/SKILL.md) | Render a compact architecture, workflow or ERD with Archify or Mermaid | diagram choice, size and palette, IR starters, embedding |
| [`github-post-stack`](skills/github-post-stack/SKILL.md) | Draw a logo-first technology map and generate fallback icons | [stack-diagram recipe](skills/github-post-stack/references/stack-diagram.md) |
| [`github-post-lint`](skills/github-post-lint/SKILL.md) | Run the structure, Markdown and link checks | lint rule IDs, configs, Actions example |

### Toolkit

The installer copies the scripts and templates into the installed `github-post` skill, so authoring does not need this checkout. The Python scripts use only the standard library.

| Script | What it does |
| --- | --- |
| [`readme_lint.py`](scripts/readme_lint.py) | Checks structure, anchors, relative targets, alt text, banner caption, badge policy, License placement and tagline length. |
| [`render.py`](scripts/render.py) | Renders local HTML to PNG with headless Chrome. |
| [`diagram.py`](scripts/diagram.py) | Exports dark and light SVGs from Archify JSON IR. |
| [`fallback_icon.py`](skills/github-post-stack/scripts/fallback_icon.py) | Generates a monochrome SVG monogram when no logo is usable. Ships with the stack skill. |

[Templates](templates/): `README.craft.md`, `README.calvodev.md`, `cover.htm` (1600×800), `social-preview.htm` (1280×640) and `screenshot.htm` (1200×800).

### Stack diagram

Python calls Node.js for Archify; stack-diagram builds the map and Chromium captures it. oxipng compresses the PNGs, and lychee and markdownlint-cli2 check the README before it reaches GitHub.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/stack-dark.png">
    <img src="docs/diagrams/stack-light.png" width="720" alt="Two rows of logo tiles show Python, Node.js and Archify generating SVGs, stack-diagram and Chrome generating PNGs that oxipng compresses, lychee and markdownlint checking the README, and GitHub displaying the assets.">
  </picture>
  <br>
  <sub>Rendered from <a href="docs/diagrams/src/stack.html">stack.html</a> with the pinned stack-diagram tools. Icons: svgl and generated monograms.</sub>
</p>

### Architecture and file model

The agent loads the skills locally. The skills tell it which scripts and render tools to run, and GitHub only receives the approved README and assets.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/toolkit-dark.svg">
    <img src="docs/diagrams/toolkit-light.svg" width="720" alt="Pi or Claude Code loads six skills, including github-post-stack. The skills guide local Python scripts and rendering tools. A separate arrow from the agent to GitHub is labeled with approval.">
  </picture>
  <br>
  <sub>Archify architecture generated from <a href="docs/diagrams/src/toolkit.architecture.json">toolkit.architecture.json</a>.</sub>
</p>

There is no database. The ERD models how a skill can bundle reference guides, templates and scripts. The keys stand for skill slugs and file paths rather than database columns.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/skill-pack-dark.svg">
    <img src="docs/diagrams/skill-pack-light.svg" width="720" alt="The Skill entity connects to zero or more Guide, Template and Script files. Each file has a path key and a skill_name reference.">
  </picture>
  <br>
  <sub>Conceptual Archify ERD generated from <a href="docs/diagrams/src/skill-pack.erd.json">skill-pack.erd.json</a>.</sub>
</p>

## Screenshots

Click a capture to see the full terminal text. The failing fixture and Archify doctor captures are from the 2026-11-28 build. The other captures use the v2 checkout.

<table>
  <tr>
    <td width="50%"><a href="docs/assets/lint-fail.png"><img src="docs/assets/lint-fail.png" alt="Terminal output listing 11 findings for tests/fixtures/fail.md, including an unresolved anchor and two images without alt text; exit 1."></a><br><sub>Recorded failing fixture, rendered from <a href="docs/assets/src/lint-fail.htm">lint-fail.htm</a>.</sub></td>
    <td width="50%"><a href="docs/assets/lint-clean.png"><img src="docs/assets/lint-clean.png" alt="The CalvoDev README linter prints an empty JSON array and exits 0."></a><br><sub>Recorded lint run on this README, rendered from <a href="docs/assets/src/lint-clean.htm">lint-clean.htm</a>.</sub></td>
  </tr>
  <tr>
    <td><a href="docs/assets/unittest.png"><img src="docs/assets/unittest.png" alt="Python unittest discovery with ARCHIFY_DIR set reports 20 tests and OK."></a><br><sub>Recorded suite output rendered from <a href="docs/assets/src/unittest.htm">unittest.htm</a>.</sub></td>
    <td><a href="docs/assets/doctor.png"><img src="docs/assets/doctor.png" alt="Archify doctor lists successful checks for Node.js and all ten diagram renderers, ending with Archify is ready."></a><br><sub>Recorded doctor run rendered from <a href="docs/assets/src/doctor.htm">doctor.htm</a>.</sub></td>
  </tr>
</table>

[Workflow source capture](docs/assets/freeze.png): freeze captured lines 14–30 of the workflow JSON as SVG; [freeze.htm](docs/assets/src/freeze.htm) renders it to PNG.

## Resources and credits

- [Archify](https://github.com/tt-a1i/archify) by tt-a1i, Apache-2.0, pinned to [`d6b0f71`](https://github.com/tt-a1i/archify/tree/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify). It draws all three diagrams on this page.
- [stack-diagram](https://github.com/caru-ini/stack-diagram) by caru-ini, MIT, pinned to [`7165b89`](https://github.com/caru-ini/stack-diagram/tree/7165b892bfabc6541da626d64e2821d6e007f971/skills/stack-diagram). It supplies the [stack-map template and rendering scripts](docs/diagrams/src/stack.html).
- The storytold craft READMEs ([SoundCraft](https://github.com/storytold/soundcraft) and its sibling apps) are the style reference for the craft register. Their names and brand marks belong to their authors and are not used here.
- [Shields.io](https://shields.io/) serves the badges.
- [freeze](https://github.com/charmbracelet/freeze) (MIT), [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli), [shot-scraper](https://github.com/simonw/shot-scraper) (Apache-2.0), [lychee](https://github.com/lycheeverse/lychee) (Apache-2.0/MIT), [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) (MIT) and [oxipng](https://github.com/shssoichiro/oxipng) (MIT) are installed separately and keep their own licenses.
- [Badges4-README.md-Profile](https://github.com/alexandresanlim/Badges4-README.md-Profile) and [md-badges](https://github.com/inttter/md-badges) are badge catalogs. The tech and community rows use Shields `for-the-badge` snippets with live destinations or local evidence.
- [shieldcn](https://github.com/jal-co/shieldcn) and [lowlighter/metrics](https://github.com/lowlighter/metrics) are cataloged alternatives for custom badges and repository cards. This README does not embed them or run a Metrics workflow.
- [svgl](https://svgl.app/) supplied the Python, Node.js, Chrome and GitHub marks in the stack map. See the [icon manifest](docs/diagrams/src/icons/manifest.json) for source URLs. Archify, stack-diagram, link and Markdown checks, and oxipng use generated monograms.

The [resource catalog](skills/github-post/references/resources.md) lists when to use each source and what rights to check. The [publication proposal guide](skills/github-post/references/proposals.md) includes options like repository topics and social previews. This checkout provides a [1280×640 social preview](docs/assets/social-preview.png) rendered from [its HTML source](docs/assets/src/social-preview.htm); no upload is implied.

## Community

Post-GitHub is maintained by [CalvoDev](https://github.com/RamonsDka). Join the [CalvoDev Discord](https://discord.gg/gbRjqCsv7), find videos on [YouTube](https://www.youtube.com/@Calvo-Dev), or visit the [Wiki](https://wiki.rdktech.us/).

<p align="center">
  <a href="https://discord.gg/gbRjqCsv7"><img src="docs/brand/calvodev-community.jpg" width="600" alt="Bienvenido artwork for the CalvoDev Discord server, with a cyan circuit-board portrait and the words Tech &amp; Code Community."></a>
  <br>
  <sub>Discord welcome artwork supplied by CalvoDev.</sub>
</p>

## License

Post-GitHub is released under the [MIT License](LICENSE). The Archify and stack-diagram checkouts in `vendor/` retain their own licenses and notices. Stack-diagram's fonts and logos have [separate terms](skills/github-post-stack/references/stack-diagram.md#github-embed-and-attribution). The CalvoDev artwork and third-party marks identify their respective owners; no trademark rights are granted by the code license.
