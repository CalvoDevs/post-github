---
name: github-post-lint
description: "Trigger: README lint, broken links, markdownlint, lychee, revisar README, enlaces rotos, validar post de GitHub. Run the repository post checks."
license: Apache-2.0
metadata:
  author: RamonsDka
  version: "1.0"
---

## Activation Contract

Use before a README handoff or when fixing its structure, links or image markup.

## Hard Rules

Do not disable a rule just to clear the report. A host failure is different from a broken link. Open the final page and assets; lint cannot prove privacy, alt-text quality or provenance.

## Decision Gates

Set `--register craft` or `--register ramonsdev` for a single register. Omit the flag for an explicitly approved hybrid; baseline checks still run.

## Execution Steps

1. Run `python3 scripts/readme_lint.py README.md` from the Post-GitHub checkout, supplying the target README path and register as needed.
2. Run lychee and markdownlint-cli2 in the target repository. Use [Lint gates](references/lint.md) for flags, rule IDs and exclusions.
3. Follow the TOC and inspect the images on GitHub in both themes.

## Output Contract

Report the commands, exit codes, genuine findings and reasons for any exclusions.

## References

- [Lint gates](references/lint.md)
