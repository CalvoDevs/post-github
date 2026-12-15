---
name: github-post-lint
description: "Trigger: README lint, broken links, markdownlint, lychee, revisar README, enlaces rotos, validar post de GitHub. Run the repository post checks."
license: MIT
metadata:
  author: CalvoDev
  version: "2.0"
---

## Activation Contract

Use before a README handoff or when fixing its structure, links or image markup.

## Hard Rules

Do not disable a rule just to clear the report. A host failure is different from a broken link. Lint cannot prove privacy, alt-text quality or provenance. Follow the `github-post` preflight; ask before any install or remote check.

## Decision Gates

Set `--register craft` or `--register calvodev` for a single register. The deprecated `ramonsdev` alias applies the same policy as `calvodev`. Omit the flag for an explicitly approved hybrid; baseline checks still run.

## Execution Steps

1. Run `python3 <github-post-dir>/scripts/readme_lint.py README.md` with the target README path and register.
2. Run Markdown and offline link checks if the tools are available. Use [Lint gates](references/lint.md) for flags, rule IDs and exclusions.
3. With permission, check remote links and inspect the TOC and images on GitHub in both themes. Otherwise mark these checks unverified.

## Output Contract

Report the commands, exit codes, genuine findings and reasons for any exclusions.

## References

- [Rule IDs, repairs, tool configs and example Actions workflow](references/lint.md)
