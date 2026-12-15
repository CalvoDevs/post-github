# Research decisions (S1, S2, S5)

Post-GitHub will document two README registers, use archify for standalone diagram SVGs, and keep capture and checks in local tools. These records describe choices, not installed tooling. See the [style catalog](style-catalog.md) and [tools survey](tools-survey.md) for evidence and gaps.

## 1. Keep two README templates (S1)

- **Decision:** Use the [craft and CalvoDev header orders](style-catalog.md#header-anatomy-in-order) as separate templates. Use an English hybrid in the public Post-GitHub README, following the [Agent-Youtube example](https://github.com/RamonsDka/agent-youtube).
- **Context:** [obs] The sampled craft layout comes from upstream storytold. The sampled CalvoDev-owned repos use illustrated banners, a community row and a tested-scope alert. Agent-Youtube is an English hybrid.
- **Consequence:** Choose a register before placing the header, hero and index. Keep the tested-scope and screenshot privacy disclosures when borrowing from CalvoDev, and use the current [CalvoDev community row](style-catalog.md#calvodev). Attribute the craft layout to storytold.

## 2. Use archify for standalone diagrams (S2)

- **Decision:** Use pinned [archify](https://github.com/tt-a1i/archify/tree/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify) for ERD, architecture and sequence diagrams. Use [GitHub-native Mermaid](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) as the fallback.
- **Context:** [obs] Archify supports all three types and produces browser-exported SVGs; the Linux probe exercised ERD only. [obs] GitHub renders Mermaid fences without a local renderer.
- **Consequence:** Keep source JSON next to the generated asset where practical. [inf] Use native Mermaid when a fenced diagram is sufficient or archify's browser path is unavailable; `mmdc` is only needed if a Mermaid asset must be exported.

## 3. Call the direct Flatpak Chrome binary for archify export (S2)

- **Decision:** On the probed setup, point `ARCHIFY_CHROME` at the direct `files/extra/chrome` binary and set `ARCHIFY_CHROME_NO_SANDBOX=1` for the export invocation. Follow the exact override in the [Linux probe](tools-survey.md#parent-run-linux-probe-2026-11-28).
- **Context:** [obs] Without an override, the exporter could not find Chrome. The Flatpak wrapper could not navigate to the temp HTML; the direct binary exported a 212 KB SVG.
- **Consequence:** Document this as a machine-specific workaround. Use the no-sandbox setting only for trusted local diagram HTML, scoped to the export command; it is not a default for general browsing or other installations.

## 4. Render covers and screenshot fixtures from HTML (S1, S5)

- **Decision:** Keep the source HTML and render local covers and screenshot fixtures with headless Chrome.
- **Context:** [obs] [Agent-youtube's methodology](https://github.com/RamonsDka/agent-youtube/blob/main/docs/methodology.md#screenshot-sources) records this method and includes a Flatpak fallback. [inf] Existing Chrome covers static fixtures without a Playwright installation.
- **Consequence:** Label illustrated covers and fixture screenshots as such. Use a real capture for UI evidence; audit pixels and metadata for private data before publishing. Reserve shot-scraper for a page that needs scripted interaction.

## 5. Use freeze for terminal stills (S5)

- **Decision:** Use [freeze](https://github.com/charmbracelet/freeze) to render code or ANSI into PNG or SVG stills.
- **Context:** [obs] freeze accepts file, command or tmux output without a browser. [obs] It was not installed on the probed machine.
- **Consequence:** Keep the command or fixture that produced the image. [inf] Add no recorder for a still; use VHS only when animation explains something, or asciinema and agg when a playable cast is also needed.

## 6. Require three README checks (S5)

- **Decision:** Gate publication on [lychee](https://github.com/lycheeverse/lychee) for broken links, [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) for Markdown formatting, and a project-local standard-library README linter for structure.
- **Context:** [obs] The off-the-shelf tools cover links and formatting. [inf] Register-specific structure belongs in the local linter rather than in prose rules. [obs] [standard-readme](https://raw.githubusercontent.com/RichardLitt/standard-readme/main/spec.md) provides a section and link reference.
- **Consequence:** Keep the checks separate so a failure identifies what to fix. External links need a networked check. Vale remains optional and must not duplicate the formatting gate.

## 7. Optimize PNGs with oxipng (S5)

- **Decision:** Run [oxipng](https://github.com/shssoichiro/oxipng) on final PNG covers and screenshots.
- **Context:** [obs] Upstream documents `-o 4 --strip safe --alpha` for its pre-commit use. [gap] No savings were measured on Post-GitHub assets.
- **Consequence:** Optimize after the final render and inspect the resulting image. For the [GitHub social preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview), check the recommended 1280 × 640 dimensions and the under-1-MB limit before uploading.

## 8. Leave overlapping tools out of the default setup (S5)

- **Decision:** Skip PlantUML, DBML/dbdocs, Graphviz, SchemaSpy, prisma-erd-generator, Excalidraw, Silicon, alex and textlint in the default setup.
- **Context:** [inf] PlantUML adds a JVM or container where archify and Mermaid suffice. DBML/dbdocs adds a schema format or hosted workflow; Graphviz adds a layout format; SchemaSpy and prisma-erd-generator are stack-specific. There is no freeform drawing requirement for Excalidraw. Silicon duplicates freeze; alex and textlint overlap with optional Vale. [gap] The survey did not fetch Graphviz, SchemaSpy, prisma-erd-generator, Excalidraw, alex or textlint, so these skips are scope judgments, not comparative test results.
- **Consequence:** Install only tools used by the chosen artifacts and gates. The optional tools in the [survey](tools-survey.md#tools-by-role) stay out of the default setup.
