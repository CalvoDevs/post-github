---
name: github-post-diagrams
description: "Trigger: README architecture diagram, workflow diagram, ERD, Mermaid, Archify, diagrama, entidad relación, gráfico para post de GitHub. Choose and render repository diagrams."
license: MIT
metadata:
  author: RamonsDka
  version: "2.0"
---

## Activation Contract

Use when a diagram answers a concrete question about the repository. Skip diagrams in a screenshot-led craft tour unless the brief needs one.

## Hard Rules

- Embed at most one architecture, one workflow, and one ERD per README. Skip any kind that answers no reader question; the dark and light versions count as one figure. Keep other Archify views in linked docs.
- Follow the [compact, colorful Archify rules](references/compact-colorful.md): at most 8 nodes, 3 lanes or groups, and 720 px of README display width per figure. Target a canvas no larger than 900 × 560 px and at most 60 KB per SVG.
- Derive ERDs from the real migrations or effective schema. Keep JSON IR beside the diagram sources. Publish static dark and light SVGs with a literal fallback alt and a caption.

## Decision Gates

| Need | Route |
| --- | --- |
| Short flow for GitHub | Native Mermaid |
| Offline SVG from Mermaid | `mmdc` |
| Architecture, ERD, or workflow with lanes or branches | Archify |

## Execution Steps

1. Use the [question-to-diagram table](references/choosing.md). Read the matching schema before copying a starter.
2. Encode only facts you can verify. For an ERD, reconcile keys, nullability and uniqueness with database constraints.
3. Export both themes with `diagram.py`, address or report budget warnings, and read the static diagram at README width before embedding.

## Output Contract

Return source, render commands, light and dark outputs, and any omitted, unverified, or over-budget details.

## References

- [Archify setup and export](references/archify.md) · [Validated IR starters](references/archify-ir.md)
- [GitHub-native Mermaid](references/mermaid.md) · [Embed dark/light assets](references/embedding.md)
