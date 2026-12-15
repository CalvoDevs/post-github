---
name: github-post-header
description: "Trigger: README header, badge row, contents index, cabecera, insignias, índice, post de GitHub. Assemble craft and ramonsdev README headers."
license: MIT
metadata:
  author: RamonsDka
  version: "2.0"
---

## Activation Contract

Use to build or repair the first screen of a GitHub README. Use `github-post` for the whole post.

## Hard Rules

Keep the cover, badges and index in that order for new headers; repair existing headers without reordering sound copy. Caption the cover directly under the image and include every H2 in the index. Use the core skill's preflight and ask before fetching assets or opening GitHub.

## Decision Gates

Use semantic flat-square badges for craft and a separate Discord badge. Allow real GitHub counters and generic CI/last-commit badges only in ramonsdev; use the dark label color and shared palette. Consult the core skill's resource catalog for source and license notes.

## Execution Steps

1. For a new header, copy the matching header from the `github-post` toolkit (`assets/templates/`) and fill its placeholders. For a repair, retain the usable header and follow the [recipes](references/headers.md).
2. Put the same visible tagline in the header and About. Keep it under 120 characters.
3. Compute index anchors after the body is written. Open each on GitHub if permitted, including duplicate headings with suffixes. Report any unverified anchors.

## Output Contract

Return header assets, register, and any missing screenshot or badge evidence.

## References

- [Header order](references/headers.md)
- [Badge syntax, palettes and examples](references/badges.md)
- [Copyable header, alert and gallery blocks](references/snippets.md)
