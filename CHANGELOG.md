# Changelog

## 2.0.0 - 2026-12-15

- Added `github-post-stack` for compact logo maps with light and dark PNGs and generated SVG monograms for missing icons. The installer fetches the pinned stack-diagram subtree unless `SKIP_STACK_DIAGRAM=1`; the uninstaller removes owned, unmodified checkouts.
- Limited README Archify embeds to one small, colorful figure per diagram kind, with budget warnings on export.
- Added a README structure blueprint, asset-source catalog, incremental audit mode and capability preflight. Requests such as "sube esto a GitHub" start the checks; publishing still needs explicit approval.

## 0.1.0 - 2026-11-28

First public version.

- Five skills: `github-post`, `github-post-header`, `github-post-visuals`, `github-post-diagrams` and `github-post-lint`, with 19 reference guides.
- Toolkit shipped inside the installed `github-post` skill: `readme_lint.py`, `render.py`, `diagram.py`, two README templates and three HTML capture templates.
- `install.sh` and `uninstall.sh` for `~/.agents/skills` and `~/.claude/skills`, with `--dry-run` and `--with-tools`; Archify pinned to `d6b0f71`.
- Research notes in `docs/research/` and a README built with the skills themselves.
