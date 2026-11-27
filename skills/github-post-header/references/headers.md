# Header recipes

Use the corresponding `assets/templates/README.*.md` inside installed `github-post` (or `templates/` in its source checkout). The order below follows [SoundCraft](https://github.com/storytold/soundcraft) and the [ramonsdev style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#ramonsdev). Fill in the placeholders before linting. Do not use an upstream product name, brand or badge without permission.

## Craft

1. Center the brand `<picture>` linked to its homepage: dark `<source>` before the light `<img>` fallback, 200 px wide.
2. Center the 128×128 app icon with literal alt text.
3. Put the project name in a centered `<h1>`.
4. Add a centered bold tagline. Use a semicolon clause if it helps name the purpose and what the software is; keep it under 120 characters.
5. Add a short subtitle with scope and attribution where applicable.
6. Add centered flat-square badges for language, toolkit, platforms, license and status. Separate the corroborating scan/review row with `<br>`. Prefer static semantic labels; no stars, forks, downloads, generic CI or last-commit indicators. Use truthful scan/review badges only when they link to real checks; the upstream CodeRabbit PR badge is an observed exception to static badges. Pick stable subject colors such as Rust `b7410e` and a neutral blue for license. Craft does not set a custom `labelColor` by default.
7. Put the community Discord badge alone (`style=for-the-badge`, `height="40"`) if there is a genuine invite.
8. Center the product, organization and related-app links separated by ` · `; bold the product link.
9. Add a `<br>` spacer and the real hero screenshot at `width="100%"`, followed by a centered `<sub>` caption.
10. Add a `[!NOTE]` with a specific community welcome and an invite, where available.
11. Center the anchor index; escape `&` as `&amp;` in HTML labels.

## Ramonsdev

1. Open `<div align="center">`, add a full-width illustrated `docs/assets/banner.svg` and `<br>`.
2. Add the bold tagline, `<br>` and short subtitle.
3. Use separate rows for version linked to CHANGELOG, the stack, and real repository status. All Shields badges use `style=for-the-badge&labelColor=1a1020` (or `14242d` for the blue-black variant). Use pink `ff8fc3`, violet `c77dff`, and green `7ee0a0` for static subject colors or `color` overrides on real stars, CI or last-commit badges; link to the real target. Never spell a made-up count into a static badge.
4. Add a row of actual community links, then a centered quick-link row of install and other guides. Close the div.
5. Add `---`, then the centered hero (often a 92%-wide terminal or web result) and `<sub>` provenance caption.
6. Add `[!IMPORTANT]` with what was tested, where, with which version/OS, and when. Name fixture data and omitted actions.
7. Place the complete centered H2 anchor index before the body. The quick links above the hero do not replace the index.

The index links to GitHub's rendered IDs (for example `#for-agents-and-scripts` or `#how-its-built`). Keep headings stable after publication. Check duplicate headings, accents and punctuation in the rendered page.
