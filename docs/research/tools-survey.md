# README tools survey (S2, S5)

Use archify for diagram SVGs, GitHub-native Mermaid when a fenced diagram is enough, and a small set of file-based tools for capture and checks. The tables rate tools by whether an agent can drive them from a Linux shell and produce reviewable artifacts without requiring a hosted service. [Decisions](decisions.md) records what Post-GitHub will use; a survey ADOPT rating need not make a tool a default.

`[obs]` means read in a source or reported in the parent-run probe, `[inf]` means a judgment from that evidence, and `[gap]` means not verified. Project links identify sources or, for gaps, starting points for verification. Install commands are references; no installs were run for T3.

## Archify: JSON to HTML to SVG

[obs] [Archify's source](https://github.com/tt-a1i/archify), [installer notes](https://raw.githubusercontent.com/tt-a1i/archify/main/llms.txt) and [skill at the probed revision](https://github.com/tt-a1i/archify/blob/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify/SKILL.md) describe an agent skill, not a published runtime package or an MCP server. The private `archify/package.json` declares Node ≥18; renderer and vendor files are checked in, so no runtime package install is needed. The current license is Apache-2.0; historical MIT terms are retained in `LICENSE-MIT`. No API key is required. Optional update checks and notices can be disabled with `ARCHIFY_UPDATE_CHECK_DISABLED=1` and `ARCHIFY_UPDATE_NOTICE_DISABLED=1`.

[obs] Use typed JSON IR, with schemas under `archify/schemas/` and examples under `archify/examples/`. The ten types are architecture, workflow, sequence, dataflow, lifecycle/state, ERD, class, tree, timeline and waterfall. Mermaid input needs manual translation; the tool does not parse Mermaid automatically. The primary output is interactive, self-contained HTML with light/dark themes and presentation controls. The HTML offers image and print exports; for README delivery the skill recommends a static SVG via Chrome or Chromium.

### Documented commands

[obs] The upstream skill installer example below is unpinned; the probe used the pinned sparse checkout described next. Omit `--global` for a project install. For installed copies, run `node <installed>/bin/archify.mjs doctor`.

```bash
npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent codex --global --copy --yes
```

[obs] Run the CLI examples from the `archify/` skill directory. The angle-bracket arguments in `code-analysis prepare` are placeholders, and `[--locale en]` is optional.

```bash
node bin/archify.mjs doctor
node bin/archify.mjs demo /tmp/archify-demo
node bin/archify.mjs guide "Show CI/CD checks, approval, deploy, and rollback" --json
node bin/archify.mjs validate workflow examples/agent-tool-call.workflow.json --quality showcase --json
node bin/archify.mjs preview  workflow examples/agent-tool-call.workflow.json /tmp/workflow.html --quality showcase
node bin/archify.mjs finalize architecture candidate.json out.html --quality showcase --json
node bin/archify.mjs deliver  workflow examples/agent-tool-call.workflow.json /tmp/workflow.html --quality showcase --open --json
node bin/archify.mjs compare  architecture base.json head.json architecture-delta.html --json
node bin/archify.mjs code-analysis prepare <repo-root> --out <analysis-dir> [--locale en]
```

[obs] `finalize` runs schema validation, delivery, a strict check and a real-browser check. Use `--repo-root <root>` for code-backed diagrams; inspect `diagnostics[].supportedFixes` on failure. The documented export syntax is `node <skill-dir>/bin/export-svg.mjs <diagram.html> <image.svg> [auto|light|dark]`.

### Parent-run Linux probe, 2026-11-28

[obs] A sparse checkout of [`tt-a1i/archify@d6b0f71f25a3337ed2fcd09c973cacf67be7baba`](https://github.com/tt-a1i/archify/tree/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify), limited to `archify/`, occupied 25 MB. The parent ran:

```bash
node bin/archify.mjs doctor
node bin/archify.mjs preview erd examples/orders.erd.json /tmp/ay-erd.html --quality showcase
```

[obs] `doctor` reported all 10 renderers plus explainer and story OK. `preview` wrote `/tmp/ay-erd.html` (960 KB). The table records the exact environment overrides and errors supplied for `export-svg.mjs`; `/tmp/ay-erd.svg` in the commands is an example destination because the parent did not provide the original output path.

| Export command | Parent-observed result |
| --- | --- |
| `node bin/export-svg.mjs /tmp/ay-erd.html /tmp/ay-erd.svg` (no overrides) | [obs] Failed: `Chrome or Chromium not found; set ARCHIFY_CHROME` |
| `ARCHIFY_CHROME=$CHROME_PATH node bin/export-svg.mjs /tmp/ay-erd.html /tmp/ay-erd.svg` | [obs] The Flatpak wrapper launched Chrome, but navigation to the temporary file failed: `Chrome navigation failed: net::ERR_FILE_NOT_FOUND` |
| `ARCHIFY_CHROME=~/.local/share/flatpak/app/com.google.Chrome/current/active/files/extra/chrome ARCHIFY_CHROME_NO_SANDBOX=1 node bin/export-svg.mjs /tmp/ay-erd.html /tmp/ay-erd.svg` | [obs] The direct Flatpak binary exported a 212 KB SVG with a legend and PK/FK/UK markings. |

[obs] The rendered ERD has six tables: `customer`, `order`, `payment`, `inventory`, `product` and `order_item`. The probe summary's “5-table ERD” was a miscount, corrected after the parent opened the rendered PNG. [gap] This probe established ERD export only; it did not exercise architecture or sequence export. [obs] On 2026-11-28 the Post-GitHub README build exported architecture, workflow and ERD SVGs through `scripts/diagram.py`; see [methodology](../methodology.md).

## Tools by role

[obs] The parent reported `node`/`npx`, `cargo`, `pipx`, `uv`, `ttyd` and Pillow 10.2 present. `mmdc`, `d2`, `freeze`, `vhs`, `shot-scraper`, `lychee`, `markdownlint-cli2`, `vale`, `oxipng`, `svgo`, `gifsicle`, `agg` and `asciinema` were absent. No availability claim is made for tools outside that inventory.

### Diagrams

| Tool | Purpose | Install or access | License | Verdict | Reason and evidence |
| --- | --- | --- | --- | --- | --- |
| [Archify](https://github.com/tt-a1i/archify) | ERD, architecture and sequence diagrams | Pinned `archify/` sparse checkout or skill installer above | Apache-2.0; historical MIT | ADOPT | [obs] README SVG export worked in the ERD probe. [inf] Prefer it when a standalone visual is needed; JSON and Chrome add setup. |
| [GitHub-native Mermaid](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) | Fenced diagrams | No local install; use a `mermaid` fence | GitHub feature | ADOPT | [obs] Renders in GitHub Markdown; `info` reports the supported Mermaid version. [inf] Default fallback when a standalone asset is unnecessary. |
| [Mermaid CLI (`mmdc`)](https://github.com/mermaid-js/mermaid-cli) | SVG/PNG/PDF exports; replace Markdown fences with images | `npm install -g @mermaid-js/mermaid-cli` | [gap] License text unread | ADOPT | [obs] `mmdc -i input.mmd -o output.svg -t dark -b transparent`; uses Puppeteer with a documented Linux sandbox issue. [inf] Use for standalone Mermaid exports; native GitHub rendering needs no CLI. |
| [D2](https://github.com/terrastruct/d2/blob/master/docs/INSTALL.md) | Text to diagram SVG | `uv tool install d2lang` or `uvx d2lang input.d2 output.svg` | [inf] MPL reported; [gap] not verified | OPTIONAL | [obs] Script installer: `curl -fsSL https://d2lang.com/install.sh \| sh -s --` (use its dry run first). [inf] Adds a second diagram language. |
| [PlantUML](https://plantuml.com/starting) | Text to UML | `java -jar plantuml.jar` or `docker run plantuml/plantuml-server:jetty` | [inf] GPL reported; [gap] not verified | SKIP | [obs] Java or container entry point. [inf] Archify and Mermaid cover the current diagrams without adding a JVM. |
| [Kroki](https://kroki.io/) | HTTP API over diagram libraries | Self-host for local use; [gap] Docker recipe not checked | MIT | OPTIONAL | [obs] Self-hostable; supports 30+ libraries. [inf] Consider it only if several formats need a shared endpoint. |
| [DBML](https://github.com/holistics/dbml) | Schema language and ERD tooling | [dbdiagram.io](https://dbdiagram.io/) / [dbdocs.io](https://dbdocs.io/); [gap] CLI install not checked | [gap] Not checked | SKIP | [obs] Hosted docs workflow is available. [inf] Archify or Mermaid covers local ERDs without a hosted upload. |
| [Graphviz](https://graphviz.org/) | Graph layout | [gap] Not checked | [gap] Not checked | SKIP | [inf] A layout engine adds a separate authoring format for this workflow. |
| [SchemaSpy](https://schemaspy.org/), [prisma-erd-generator](https://github.com/keonik/prisma-erd-generator) | Schema-derived diagrams | [gap] Not checked | [gap] Not checked | SKIP | [inf] No database- or Prisma-specific generator is needed for the selected workflow. |
| [Excalidraw](https://excalidraw.com/) | Freeform drawings | [gap] Not checked | [gap] Not checked | SKIP | [inf] No general drawing tool is needed for the selected diagram roles. |

### Terminal capture

| Tool | Purpose | Install or access | License | Verdict | Reason and evidence |
| --- | --- | --- | --- | --- | --- |
| [freeze](https://github.com/charmbracelet/freeze) | Code or ANSI to PNG/SVG/WebP | `brew install charmbracelet/tap/freeze` or `go install github.com/charmbracelet/freeze@latest` | MIT | ADOPT | [obs] Examples: `freeze artichoke.hs -o artichoke.png` and `freeze --execute "eza -lah"`. Also accepts tmux captures; no browser. [inf] Use for stills. |
| [VHS](https://github.com/charmbracelet/vhs) | `.tape` scripts to animated GIFs | `brew install vhs`, `pacman -S vhs` or `go install github.com/charmbracelet/vhs@latest` | MIT | OPTIONAL | [obs] Requires `ttyd` and `ffmpeg` on PATH. [inf] Use when movement explains something a still cannot. |
| [asciinema](https://github.com/asciinema/asciinema) and [agg](https://github.com/asciinema/agg) | Record `.cast`; convert to GIF | Record with `asciinema rec demo.cast`; [gap] recorder install not captured. `cargo install --git https://github.com/asciinema/agg` installs agg. | GPL-3.0+ (both) | OPTIONAL | [obs] agg has GitHub dark/light themes. [inf] Use when a text cast is also a deliverable. |
| [Silicon](https://github.com/Aloxaf/silicon) | Code to images | `cargo install silicon` or `pacman -S silicon` | [gap] Not checked | SKIP | [obs] Needs expat, harfbuzz and fontconfig development libraries for source build. [inf] Duplicates freeze for this workflow. |

### Web and app screenshots

| Tool | Purpose | Install or access | License | Verdict | Reason and evidence |
| --- | --- | --- | --- | --- | --- |
| Headless Chrome | Render local HTML to PNG | Existing Chrome via `CHROME_PATH`; see [screenshot examples](style-catalog.md#how-screenshots-were-produced) | [gap] Distribution terms not checked | ADOPT | [obs] Used by agent-youtube. [inf] Avoid installing another browser for static fixtures. The archify export command has separate Flatpak requirements. |
| [shot-scraper](https://github.com/simonw/shot-scraper) | Script page captures over Playwright | `pip install shot-scraper && shot-scraper install` | Apache-2.0 | ADOPT | [obs] Supports scripted captures. [inf] Useful if the fixture needs page interaction; no need to install it for plain HTML. |
| [Playwright](https://playwright.dev/) | Browser automation | [gap] Not checked | [gap] Not checked | OPTIONAL | [inf] Use only if raw Chrome or shot-scraper cannot cover the capture. |

### Social preview

| Tool | Purpose | Install or access | License | Verdict | Reason and evidence |
| --- | --- | --- | --- | --- | --- |
| [GitHub social preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) | Set the repo's share image | Upload in repository Settings | GitHub feature | ADOPT | [obs] PNG/JPG/GIF under 1 MB; minimum 640 × 320, recommended 1280 × 640. Images are shareable from a public repo. |
| [Satori](https://github.com/vercel/satori) | JSX/CSS subset to SVG for generated previews | Node ≥16; `resvg` for PNG | MIT | OPTIONAL | [obs] Supports programmatic SVG generation. [inf] Use if previews need per-repo data; HTML and Chrome cover designed covers. |

### Markdown features and references

| Tool | Purpose | Install or access | License | Verdict | Reason and evidence |
| --- | --- | --- | --- | --- | --- |
| [GitHub Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) | Native rendered diagrams and maps | Markdown fences: `mermaid`, `geojson`, `topojson`, ASCII `stl` | GitHub feature | ADOPT | [obs] The docs list these for Markdown files, issues, discussions, PRs and wikis. Alerts appear in sampled READMEs; archify uses `<picture>` for dark/light assets. [gap] Math, footnotes, `<details>` and attachment documentation were not fetched in T2. |
| [standard-readme](https://raw.githubusercontent.com/RichardLitt/standard-readme/main/spec.md) | README section order and lint reference | Read the spec | [gap] Not checked | ADOPT | [obs] Title → optional banner/badges → short description → TOC → Security/Background → Install → Usage → extras/API/maintainers/thanks → Contributing → License. Spec calls for a description under 120 characters matching package and repo About, TOC for files of 100 lines or more covering every H2, license last with SPDX ID or `SEE LICENSE IN …`, and no broken links. [inf] Use as a reference beneath the chosen register. |
| Art of README, [readme.so](https://readme.so/), [awesome-readme](https://github.com/matiassingers/awesome-readme) | Examples and prose references | Read or browse | [gap] Not checked | OPTIONAL | [gap] Not fetched in T2. [obs] On 2026-11-28 lychee got 404 for the Art of README URL `github.com/hackergrrl/art-of-readme`; the link was removed and no replacement was verified. [inf] Inspiration only; not a gate. |

### Lint and QA

| Tool | Purpose | Install or access | License | Verdict | Reason and evidence |
| --- | --- | --- | --- | --- | --- |
| [lychee](https://github.com/lycheeverse/lychee) | Broken-link gate | `cargo install lychee`; also Snap, pacman or Homebrew | Apache-2.0/MIT | ADOPT | [obs] CLI link checker. External URL checks need network access. |
| [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) | Markdown formatting gate | `npm install markdownlint-cli2 --global`; also Docker or pre-commit | MIT | ADOPT | [obs] CLI and hook options. [inf] Leave project-specific checks to the README linter. |
| Post-GitHub stdlib README linter | Register-specific structure gate | Project-local; not implemented in this research | N/A | ADOPT | [inf] Check structural rules general-purpose Markdown lint cannot express. |
| [Vale](https://vale.sh/) | Prose style checks | `sudo apt install vale`, Snap or Go; then configure styles and run `vale sync` | MIT | OPTIONAL | [obs] Runs locally with configurable styles. [inf] Needs a curated config to avoid noisy results. |
| [alex](https://alexjs.com/), [textlint](https://textlint.github.io/) | Prose linting | [gap] Not checked | [gap] Not checked | SKIP | [inf] Vale is the optional prose checker; no second checker is needed. |
| [Shields.io](https://shields.io/) | Badges | Link or host static badge files | [gap] Not checked | OPTIONAL | [gap] Service not fetched. [obs] standard-readme prefers locally hosted static badges to avoid external requests and tracking. |

### Asset optimization

| Tool | Purpose | Install or access | License | Verdict | Reason and evidence |
| --- | --- | --- | --- | --- | --- |
| [oxipng](https://github.com/shssoichiro/oxipng) | PNG optimization | `cargo install oxipng` | MIT | ADOPT | [obs] Upstream pre-commit example uses `-o 4 --strip safe --alpha`. [inf] Run after the final render. |
| [gifsicle](https://www.lcdf.org/gifsicle/) | GIF size reduction | [gap] Install command not captured | GPL-2.0-only; alternative license by arrangement | OPTIONAL | [obs] `--lossy` available. [inf] Use only when a demo GIF needs it; inspect visual output. |
| [SVGO](https://github.com/svg/svgo) | SVG size reduction | [gap] Not checked | [gap] Not checked | OPTIONAL | [inf] Consider for large SVGs; no local export/optimization comparison was run. |

[gap] In addition to the license and install gaps in the tables, the [archify API](https://api.github.com/repos/tt-a1i/archify) snapshot was not independently verified. [inf] Repository popularity is not evidence of export quality; the ERD probe is the basis for the machine-specific finding above.
