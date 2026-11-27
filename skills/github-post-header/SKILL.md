---
name: github-post-header
description: "Trigger: README header, badge row, contents index, cabecera, insignias, índice, post de GitHub. Assemble craft and ramonsdev README headers."
license: Apache-2.0
metadata:
  author: RamonsDka
  version: "1.0"
---

## Activation Contract

Use to build or repair the first screen of a GitHub README. Use `github-post` for the whole post.

## Hard Rules

Keep the exact header sequence in [Header recipes](references/headers.md). Center the link row and index. Caption the hero directly under the image and include every H2 in the index.

## Decision Gates

Use semantic flat-square badges for craft and a separate Discord badge. Allow real GitHub counters and checks only in ramonsdev; use the dark label color and shared palette.

## Execution Steps

1. Copy the matching README skeleton from the Post-GitHub checkout and replace its placeholders.
2. Put the same visible tagline in the header and About. Keep it under 120 characters.
3. Compute index anchors after the body is written. Open every one on GitHub, including duplicate headings with suffixes.

## Output Contract

Return header assets, register, and any missing screenshot or badge evidence.

## References

- [Header recipes](references/headers.md)
