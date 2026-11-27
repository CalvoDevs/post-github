---
name: github-post-diagrams
description: "Trigger: README architecture diagram, ERD, Mermaid, Archify, diagrama, entidad relación, gráfico para post de GitHub. Choose and render repository diagrams."
license: MIT
metadata:
  author: RamonsDka
  version: "1.0"
---

## Activation Contract

Use when a diagram answers a concrete question about the repository. Skip diagrams in a screenshot-led craft tour unless the brief needs one.

## Hard Rules

Derive ERDs from the real migrations or effective schema. Keep JSON IR beside the diagram sources. Publish static dark and light SVGs with a literal fallback alt and a caption.

## Decision Gates

Use native Mermaid for small GitHub flows, `mmdc` for offline SVG from Mermaid, and Archify for architecture, ERDs or richer layouts.

## Execution Steps

1. Use the [question-to-diagram table](references/choosing.md). Read the matching schema before copying a starter.
2. Encode only facts you can verify. For an ERD, reconcile keys, nullability and uniqueness with database constraints.
3. Export both themes and read the static diagram at README width before embedding.

## Output Contract

Return source, render commands, light and dark outputs, and omitted or unverified details.

## References

- [Archify setup and export](references/archify.md) · [Validated IR starters](references/archify-ir.md)
- [GitHub-native Mermaid](references/mermaid.md) · [Embed dark/light assets](references/embedding.md)
