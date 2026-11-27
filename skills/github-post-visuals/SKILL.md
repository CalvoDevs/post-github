---
name: github-post-visuals
description: "Trigger: README cover, screenshot, social preview, portada, captura de terminal, imagen para post de GitHub. Capture and check README images."
license: MIT
metadata:
  author: RamonsDka
  version: "1.0"
---

## Activation Contract

Use when creating a cover, terminal still, product screenshot or social preview for a repository post.

## Hard Rules

Write literal alt text that names the visible panels, text and values readers need. Use explicit empty alt for decoration only. Put provenance in the visible caption and check every exported image for private data.

## Decision Gates

Capture real app screens for a craft hero. Use local HTML for covers or recorded terminal output, freeze for clean terminal text, and shot-scraper for a web page with deterministic state.

## Execution Steps

1. Read [Capture recipes](references/capture.md). Use 1600×800 for covers, 1280×640 for social previews and 1200×800 for captures.
2. Save sources, use a fixture where possible, and render the images.
3. Inspect text and contrast at README width. Optimize PNGs with oxipng, then repeat the privacy and legibility check.

## Output Contract

Return source and output paths, exact render commands, provenance and any redaction or limits.

## References

- [Capture commands and installed templates](references/capture.md)
- [Cover design](references/cover-design.md) · [Alt text and captions](references/alt-and-captions.md)
- [Privacy checklist](references/privacy-checklist.md) · [Optimization](references/optimization.md)
- [Terminal stills, fixtures and recordings](references/terminal-captures.md)
