# GitHub README style catalog (S1)

Use **craft** for the English, screenshot-led storytold register and **calvodev** for CalvoDev’s illustrated register with a test receipt. [obs] The [soundcraft fork record](https://api.github.com/repos/RamonsDka/soundcraft) points to storytold; the sampled craft patterns are upstream work. The [agent-youtube repo record](https://api.github.com/repos/RamonsDka/agent-youtube) identifies an original repo, and its [English README](https://github.com/RamonsDka/agent-youtube) is a hybrid.

`[obs]` is a source observation, `[inf]` an interpretation, and `[gap]` an item the sample did not verify. The research snapshot is dated 2026-11-28.

## Header anatomy, in order

### Craft

[obs] Order from [soundcraft](https://github.com/storytold/soundcraft), with variants in the visible portions of [filmcraft](https://github.com/storytold/filmcraft) and [gridcraft](https://github.com/storytold/gridcraft). [Artcraft](https://github.com/storytold/artcraft) uses an older variant.

1. Centered `<p>` with a link to `https://getartcraft.com/` and a `<picture>`: dark theme uses `docs/brand/artcraft-logo-white.svg`; the fallback is `docs/brand/artcraft-logo.svg` with `alt="ArtCraft"` and `width="200"`.
2. App icon from `assets/app-icon/hicolor/256x256/apps/ai.storyteller.<app>.png`, at 128 × 128 with literal alt text such as “SoundCraft icon: a singing bird on a blue tile”.
3. Centered `<h1>` with the app name.
4. Centered bold tagline with a semicolon between the job and the app category: “Recording, editing and mixing audio; an open-source, modern digital audio workstation (DAW), built in pure Rust.”
5. Subtitle paragraph of two to four sentences. The filmcraft and gridcraft examples close it with “By the ArtCraft team.”
6. Static `flat-square` badges for language, UI toolkit, platforms, license and status, then a `<br>` and SonarCloud and CodeRabbit badges. No stars, CI or last-commit badges in the inspected headers.
7. Standalone Discord badge in `for-the-badge` style at height 40.
8. Link row: bold app link on `getartcraft.com`, then ArtCraft and All Crafting Apps, separated by `·`.
9. `<br>`, a real app screenshot at `width="100%"`, then a centered `<sub>` caption (italic in filmcraft).
10. `[!NOTE]` alert with a bold community welcome and a Discord link.
11. Centered anchor index covering every H2 in the soundcraft example, with `·` separators and `&amp;` in labels where needed.

### CalvoDev

The recommended order below adapts the historical pattern in [notebooklm-gentle-mcp](https://github.com/RamonsDka/notebooklm-gentle-mcp), [gs3-sidebar](https://github.com/RamonsDka/gs3-sidebar) and [gentle-supervisores](https://github.com/RamonsDka/gentle-supervisores).

1. Open `<div align="center">`; show the illustrated `docs/assets/banner.svg` at `width="100%"`.
2. Add `<br>`, a bold tagline, another `<br>`, then the subtitle.
3. Use `for-the-badge` with navy `labelColor=050b1a` or `0a1428` and the brand accents `#2563eb`, `#3b82f6` and `#22d3ee`. Link a real version to `CHANGELOG.md` and use live endpoints for stars, workflow status and last commit when useful.
4. Add [CalvoDev Discord](https://discord.gg/gbRjqCsv7), [YouTube @Calvo-Dev](https://www.youtube.com/@Calvo-Dev) and the [CalvoDev Wiki](https://wiki.rdktech.us/).
5. Add the bold-link index, separated by `&nbsp;•&nbsp;` (for example, `[**Instalar**](docs/install.md)`), then close the centered `</div>`.
6. Add `---`, then the hero screenshot at `width="92%"` with a `<sub>` caption.
7. Add an `[!IMPORTANT]` alert covering what was tested, where, and when. The “Qué se probó” / “Dónde se hizo” examples give OS, version, date and a sample answer where relevant.

## Body patterns

[obs] Craft READMEs use a feature gallery followed by practical sections. Soundcraft pairs two 50%-width screenshots, with captions in the next row and an empty final cell when needed. Gridcraft keeps each image and its centered `<sub>` caption in the same top-aligned cell. Artcraft and filmcraft use a `Feature | Preview` table with a 180 px preview linked to the full image.

[obs] Feature-tour bullets start with bold labels. An agents section starts with a `claude mcp add <app> -- <cli> mcp` example, then commented shell examples and links to CLI, MCP and control-protocol docs. Architecture sections use crate or layer tables (L0–L7 in a layered example) and point to `AGENTS.md`, `ATTRIBUTION.md` and `docs/releasing.md`. Status sections give measured gaps and link to parity or roadmap docs. Downloads group files by OS or channel, mention `SHA256SUMS.txt` and explain troubleshooting settings such as `WGPU_BACKEND` and `RUST_LOG`.

[obs] The shared Crafting Apps table uses small decorative icons and ends with a Discord invitation. License and credits sections link the dual code licenses, `NOTICE`, `ATTRIBUTION.md` and the separate brand terms in `docs/brand/LICENSE-brand.txt`. Check the brand terms before reusing assets in a fork.

[obs] The sampled CalvoDev-owned READMEs use centered screenshot galleries, 50%/50% captioned pairs, data-source tables, fenced `text` repo trees, and a “Quiero… | Leé” guide table, followed by credits and license. Across the sample, `<details>` holds longer material: model catalogs, installer file changes, direct tool commands and extra test captures.

## Visual assets

[obs] Craft puts screenshots in `docs/images/` (soundcraft `edit.png` and `mix.png`, filmcraft `filmcraft-hero.png`, gridcraft `hero-sales.png`). The soundcraft sample images were 457–575 KB. Wide shots fill the row; detail crops can use smaller widths. [Soundcraft's brand directory](https://github.com/storytold/soundcraft/tree/main/docs/brand) includes light/dark SVGs, PNG fallbacks and separate licensing. App icons have 64 px and 256 px variants.

[obs] Alt text names what a reader needs to identify, including panels, values or the visible verdict. For example, a filmcraft alt description names the Saturn V in the Program monitor and its Launch Complex 39A lower third. Decorative table icons use `alt=""`. Captions explain provenance: SoundCraft synthesized the demo audio; the filmcraft images use public-domain footage such as NASA Apollo 11.

[obs] The sampled CalvoDev-owned READMEs distinguish illustrated `docs/assets/banner.svg` covers from real screenshots such as `notebook-azul.png`. The sample also includes a `flow.svg` diagram and `terminal-gentle-shell.svg` terminal output. Captions identify blur applied to private data.

## Diagrams and docs

[obs] No Mermaid blocks were found in the inspected craft READMEs. [Gridcraft's architecture doc](https://github.com/storytold/gridcraft/blob/main/docs/architecture.md) uses prose, a layer table and a numbered data flow; its README uses screenshots. [Agent-youtube](https://github.com/RamonsDka/agent-youtube) uses a `mermaid` `flowchart LR` for Pi → Agent → Skills/Watch/MCP → YouTube. [Notebooklm-gentle-mcp](https://github.com/RamonsDka/notebooklm-gentle-mcp) embeds `docs/assets/flow.svg` as an image. [gap] No ERD or archify output was observed in the sampled repos. [inf] ERD and archify enter the workflow through S2 rather than a sampled convention.

[obs] Craft keeps flat, kebab-case docs by topic: `architecture.md`, `cli.md`, `mcp.md`, `control-protocol.md`, `releasing.md` and parity notes. The root holds `AGENTS.md`, `ROADMAP.md`, attribution and licenses; support files include `xtask/` and `packaging/`. No `adr/` directory was seen in the inspected repos. The sampled CalvoDev-owned repos use guides such as `install.md`, `usage.md`, `troubleshooting.md` and `configuration.md`, with images under `docs/assets/`; root files and directories may include `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `prompts/`, `scripts/` and `tests/`. [Agent-youtube's methodology doc](https://github.com/RamonsDka/agent-youtube/blob/main/docs/methodology.md) links its public `odd/` task file.

## How screenshots were produced

| Mechanism | Evidence |
| --- | --- |
| App captures its own UI | [obs] Soundcraft documents `soundcraft-cli app --port 7801 ui.screenshot '{"path":"shot.png"}'`. Gridcraft exposes screenshots in its control channel. Options such as `--demo` or `--sample sales` load demo content. |
| Headless Chrome captures written HTML | [obs] [Agent-youtube's screenshot sources](https://github.com/RamonsDka/agent-youtube/blob/main/docs/methodology.md#screenshot-sources) are in `docs/assets/src/*.htm`. The command uses `"$CHROME_PATH" --headless --disable-gpu --screenshot="$PWD/docs/assets/$name.png" --window-size=1200,800 "file://$PWD/docs/assets/src/$name.htm"`. The cover uses a `cover.htm` source at 1600 × 800 and `--user-data-dir=/tmp/ay-chrome-cover`; the documented Flatpak fallback grants access with `--filesystem="$PWD/docs/assets"`. |
| TUI component renderer rasterizes a fixture | [obs] [Gentle-supervisores](https://github.com/RamonsDka/gentle-supervisores/blob/main/docs/screenshots.md) uses `npm run screenshots` → `scripts/screenshots.mjs` → `scripts/render-terminal.py`. Real advisor components supply ANSI; Pillow rasterizes cells with DejaVu Sans Mono. Tests check all five frames, labeled `DEMOSTRACIÓN · SIN PROVEEDOR`. |
| Real captures are redacted | [obs] The gs3-sidebar and notebooklm examples disclose blur in captions; terminal output appears as SVG. [gap] Their capture or export commands were not established. |

[obs] The gentle-supervisores publishing checklist uses fake data, opens the rendered PNG to check paths, usernames, keys, conversations and metadata, labels fixtures versus real sessions, then checks that links resolve.

## Tone and comparison

[obs] Craft uses declarative English, bold feature labels, measured numbers with method tags and scope words such as “pre-alpha”. Second person appears mainly in instructions. The CalvoDev samples use Rioplatense voseo (“Creá”, “Mirá”, “Leé”) and explicit limits, such as “Consejo no significa permiso.” The English agent-youtube hybrid keeps the pattern of explaining scope.

| Element | CalvoDev | Craft |
| --- | --- | --- |
| Header wrapper | Centered `<div>` and `---` divider | Centered `<p>` blocks and `<br>` spacers |
| Badges | `for-the-badge`, custom dark labels, live repo badges and community row | `flat-square` semantic and scan badges; standalone larger Discord badge |
| Hero | Illustrated banner plus 92%-width real screenshot | 100%-width real app screenshot |
| Alert | `[!IMPORTANT]`: what, where and when tested | `[!NOTE]`: community welcome |
| Docs | Install, usage, troubleshooting and security; prompts and public `odd/` when present | Architecture, CLI, MCP, parity and roadmap; `AGENTS.md` |
| Diagrams | Native Mermaid or a standalone SVG in examples | No diagrams found in inspected READMEs |
| Language | Spanish voseo; agent-youtube is an English hybrid | English |

## Uncertainty

- [gap] Filmcraft's tail (status, docs and credits) and gridcraft's tail were not fully checked. Gentle-supervisores was read mostly, not exhaustively.
- [gap] Cadcraft, designcraft, wordcraft, vectorcraft, photocraft and docscraft were not read. [inf] The repeated Crafting Apps block suggests a family resemblance; it does not establish a uniform template or authorship for every fork.
- [gap] No ERD, Mermaid ERD or archify artifact was identified in this sample; this is not a claim about unread repos or files. The `banner.svg` and `docs/brand/` SVG internals were not inspected, so their production methods are unknown.
