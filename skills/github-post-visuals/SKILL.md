---
name: github-post-visuals
description: "Trigger: README cover, screenshot, social preview, portada, captura de terminal, imagen para post de GitHub. Capture and check README images."
license: MIT
metadata:
  author: RamonsDka
  version: "2.0"
---

## Activation Contract

Use when creating a cover, terminal still, product screenshot or social preview for a repository post.

## Hard Rules

Before fetching assets, generating with a hosted tool or installing anything, follow the `github-post` preflight and get the needed permission. Write literal alt text; use empty alt for decoration only. Caption provenance and check every exported image for private data.

## Decision Gates

Prefer a real product capture, then licensed official artwork, then a labeled AI illustration, then a local HTML-rendered cover. Use the core resource catalog to verify source and rights. Never present an illustration as a real screen.

## Execution Steps

1. Read [Capture recipes](references/capture.md). Use 1600×800 for covers, 1280×640 for social previews and 1200×800 for captures.
2. Save sources, use a fixture where possible, and render the images.
3. Inspect text and contrast at README width. If oxipng is available, optimize PNGs and recheck privacy and legibility; report any omitted optimization.

## Output Contract

Return source and output paths, exact render commands, provenance and any redaction or limits.

## References

- [Capture commands and installed templates](references/capture.md)
- [Cover design](references/cover-design.md) · [Alt text and captions](references/alt-and-captions.md)
- [Privacy checklist](references/privacy-checklist.md) · [Optimization](references/optimization.md)
- [Terminal stills, fixtures and recordings](references/terminal-captures.md)
