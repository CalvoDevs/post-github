---
name: github-post
description: "Trigger: README, GitHub post, repository landing page, post de GitHub, portada, publicar repositorio. Plan a repository post and verify it before publication."
license: Apache-2.0
metadata:
  author: RamonsDka
  version: "1.0"
---

## Activation Contract

Use when drafting or refreshing a repository landing page. For a single header, image, diagram or lint fix, use the matching companion skill.

## Hard Rules

Match the register to the repo. Keep the tagline under 120 characters and the license last. Use real scope and provenance; do not publish on the strength of lint alone.

## Decision Gates

| Situation | Register |
| --- | --- |
| Upstream-style product tour built around real screens | `craft` |
| Own repo with a banner, community links and a test receipt | `ramonsdev` |
| Explicit hybrid brief | Name the base and exceptions; follow the English [Agent-Youtube example](https://github.com/RamonsDka/agent-youtube). |

## Execution Steps

1. Read the [workflow](references/workflow.md) and pick a skeleton from the Post-GitHub checkout.
2. Apply `github-post-header`; build an index covering every H2.
3. List the asset sources and captions. Use `github-post-visuals` for captures and `github-post-diagrams` only where a diagram answers a reader question.
4. Run `github-post-lint` and check both GitHub themes.
5. Finish the publish checklist: matching About and tagline, topics, 1280×640 social preview under 1 MB, license and privacy scan of every image. Ask before taking any publish action.

## Output Contract

Return the register, changed files, checks run and remaining publish steps.

## References

- [Workflow and publish checklist](references/workflow.md)
