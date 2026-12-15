---
name: github-post
description: "Trigger: README, sube esto a GitHub, sube esto a gh, súbelo a gh, publica el repo, push to GitHub, upload to GitHub, crear repo, GitHub post, repository landing page, post de GitHub, portada, publicar repositorio. Preflight, audit or plan, recommend, and ask before publishing."
license: MIT
metadata:
  author: CalvoDev
  version: "2.0"
---

## Activation Contract

Use for a repository README, landing page or GitHub publication request, even when the user asks only to push. For standalone header, image, diagram or lint work, use the matching companion.

## Hard Rules

- Run preflight before work. Ask before installing tools, accessing the network or using accounts. Publication needs separate approval for the exact destination and action.
- Existing README: DIFF-AUDIT and score it before edits. Patch only findings; preserve the author's text, order and assets. State why a full rewrite is needed and get explicit approval before doing it.
- Back claims with evidence. Keep the bold tagline under 120 characters, index every H2, and put License last. Lint alone never clears a publish gate.

## Decision Gates

| Situation | Action |
| --- | --- |
| README exists | Follow [audit mode](references/audit-mode.md); do not apply the template wholesale. |
| No README | Plan from the [blueprint](references/structure-blueprint.md), then draft if authorized. |
| Register unspecified | Use `craft` for a product tour or `calvodev` for a CalvoDev-owned repository. Name the base and exceptions for an explicit hybrid. |
| Capability missing | Report what is affected, offer a fallback or an install, and wait for any needed permission. |

## Execution Steps

0. Run [capability preflight](references/capability-preflight.md) and report gaps before proposing actions.
1. DIFF-AUDIT with the [rubric](references/review-rubric.md), or plan a new README using the matching template in the [workflow](references/workflow.md).
2. Offer targeted fixes and relevant [proposals](references/proposals.md) with their costs. Distinguish corrections from optional work.
3. Make authorized edits. Use `github-post-header`, `github-post-visuals` and the [resource catalog](references/resources.md). Prefer real product screenshots. For diagrams use `github-post-diagrams` (Archify workflow/ERD/architecture) or `github-post-stack` (logo stack).
4. Run `github-post-lint` and verify commands, links, both themes and mobile as permitted. Report unverified checks. Before creating a GitHub repo, pushing, changing settings, or publishing, show the owner the target, visibility and intended changes; ask for approval.

## Output Contract

Report available and missing capabilities, register, audit score or new README plan, changes by section and file, checks and limits, relevant proposals, and the exact publish actions still awaiting approval.

## References

- [Workflow and publish checklist](references/workflow.md) · [Section catalog](references/section-catalog.md)
- [Blueprint and README proposals](references/structure-blueprint.md) · [Repository proposals](references/proposals.md)
- [DIFF-AUDIT](references/audit-mode.md) · [Review rubric](references/review-rubric.md)
- [Preflight](references/capability-preflight.md) · [Resources](references/resources.md)
