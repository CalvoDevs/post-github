---
name: github-post-stack
description: "Trigger: README stack diagram, tech stack, service topology, what is it built with, how services connect, diagrama de stack, stack tecnológico. Render a compact logo-first map."
license: MIT
metadata:
  author: RamonsDka
  version: "2.0"
---

## Activation Contract

Use for a GitHub README map of the technologies a repo uses and how its services connect. Verify nodes and links against the repo. Skip this skill when logos do not help answer the reader's question.

## Hard Rules

- Use at most 8 nodes. Fit the canvas to the content. Prefer rounded logo or silhouette tiles, short roles, and labeled arrows over prose in the image.
- Use verified brand artwork as supplied. Never recolor or redraw it. If no usable icon exists after checking the sources, generate a monochrome SVG with a role or brand color. Keep it beside the diagram source and credit it as `generated` in the footer.
- Ship light and dark PNGs via `<picture>`. Optimize both with `oxipng`: at most 250,000 bytes each, displayed at no more than 720 px.

## Decision Gates

| Reader's question or condition | Route |
| --- | --- |
| What is this built with? How do these services connect? | `github-post-stack` for a logo-first stack map |
| What steps happen? How does a process or workflow run? How is the data related? | `github-post-diagrams` for Mermaid or Archify |
| Required network access, `oxipng`, or a working rendering route is missing | Report what's missing. Ask before installing anything; don't claim an unverified render. |

## Execution Steps

1. Resolve the pinned upstream and run the preflight in the [stack-diagram recipe](references/stack-diagram.md). Check for Playwright; if missing, ask before installing it for the pinned renderer. Use the documented `CHROME_PATH` route if a compatible local browser is already available.
2. Resolve icons and generate any missing ones. Lay out the map using the upstream template and geometry rules. Add footer credits for the sources used.
3. Build, render and optimize both themes. Open both at README width; fix overlaps, clipping, contrast and unreadable labels before embedding.

## Output Contract

Return the draft and generated icon paths, PNG paths and byte counts, README embed with literal alt text, and the verification run or any blocker.

## References

- [Pinned upstream, icon sources, and export commands](references/stack-diagram.md)
