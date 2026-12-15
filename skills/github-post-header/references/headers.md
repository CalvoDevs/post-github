# Header recipes

Use the corresponding `assets/templates/README.*.md` inside installed `github-post` (or `templates/` in its source checkout). The registers borrow from [SoundCraft](https://github.com/storytold/soundcraft) and the [ramonsdev style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#ramonsdev). In both, the cover precedes the badges and full H2 index. Fill in the placeholders before linting. Do not use an upstream product name, brand or badge without permission.

## Craft

1. Center the brand `<picture>` linked to its homepage: dark `<source>` before the light `<img>` fallback, 200 px wide.
2. Center the 128×128 app icon with literal alt text.
3. Put the project name in a centered `<h1>`.
4. Add a centered bold tagline. Use a semicolon clause if it helps name the purpose and what the software is; keep it under 120 characters.
5. Add a short subtitle with scope and attribution where applicable.
6. Add the captioned cover at `width="100%"` before the badge row. Prefer a real product screenshot; use the core preflight's sourcing order if one is unavailable.
7. Add centered flat-square badges for language, toolkit, platforms, license and status. Separate the corroborating scan/review row with `<br>`. Prefer static semantic labels; no stars, forks, downloads, generic CI or last-commit indicators. Use truthful scan/review badges only when they link to real checks; the upstream CodeRabbit PR badge is an observed exception to static badges. Pick stable subject colors such as Rust `b7410e` and a neutral blue for license. Craft does not set a custom `labelColor` by default.
8. Put the community Discord badge alone (`style=for-the-badge`, `height="40"`) if there is a genuine invite.
9. Center the product, organization and related-app links separated by ` · `; bold the product link.
10. Add a `[!NOTE]` with a specific community welcome and an invite, where available.
11. Center the anchor index; escape `&` as `&amp;` in HTML labels.

## Ramonsdev

1. Open `<div align="center">`, add a full-width cover (`docs/assets/banner.svg` in the template) and its `<sub>` provenance caption.
2. Add the project H1, bold tagline, `<br>` and short subtitle.
3. Use separate rows for version linked to CHANGELOG, the stack, and real repository status. All Shields badges use `style=for-the-badge&labelColor=1a1020` (or `14242d` for the blue-black variant). Use pink `ff8fc3`, violet `c77dff`, and green `7ee0a0` for static subject colors or `color` overrides on real stars, CI or last-commit badges; link to the real target. Never spell a made-up count into a static badge.
4. Add a row of actual community links, then a centered quick-link row of install and other guides. Close the div.
5. Add `---`. Place supplementary result shots (e.g. a 92%-wide terminal or web result) in What it does, with their own provenance captions.
6. Add `[!IMPORTANT]` with what was tested, where, with which version/OS, and when. Name fixture data and omitted actions.
7. Place the complete centered H2 anchor index before the body. The quick-link row does not replace the index.

The index links to GitHub's rendered IDs (for example `#for-agents-and-scripts` or `#how-its-built`). Keep headings stable after publication. Check duplicate headings, accents and punctuation in the rendered page.
