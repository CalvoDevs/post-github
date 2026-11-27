# Post-GitHub

Skills, tools and docs that encode RamonsDka's preferred style for GitHub repository "posts" (README cover, index, screenshots, generated images, diagrams/ERD), installed globally, then published as a public repo built with its own techniques.
Workspace: ~/p/post-github (git, branch main).

## Specs

- S1: "revise todos los ultimos post de mi gh y vea como estan construidos con sus indices, capturas, generacion de imagenes, graficos tipo ERD" — style analysis of RamonsDka's recent public repos (own + favored forks: soundcraft, filmcraft, artcraft, gridcraft, designcraft, wordcraft, vectorcraft, photocraft, cadcraft, agent-youtube, notebooklm-gentle-mcp, gentle-supervisores, gs3-sidebar) saved as docs/research/.
- S2: "puedes usar archify [https://github.com/tt-a1i/archify] para esto" — archify evaluated and integrated for architecture/ERD diagrams.
- S3: "quiero que generes skills de esto como me gustan los posts de gh todas esas reglas, instrucciones, recomendaciones, ect... alfo super surrado, detallado, con herramientas, recomendaciones, tecnicas, propuestas, tools, ect..." — skill set (SKILL.md with valid frontmatter) with rules, checklists, templates, tooling scripts; installed globally (~/.agents/skills).
- S4: "en este directorio guarde todo lo retacionado a esto ... se llamaria Post-GitHub /home/rdk/p/post-github/ aqui tendriamos todo, las skills, documentacion, git, todo"
- S5: "puedes hacer una investigacion a ver si encuentras otras cosas que se peudan agregar, integrar, ect..." — research of additional tools/techniques, documented with adopt/skip decisions.
- S6: "luego cundo tengamos algo super currado y bueno pues creamos otro post de gitub sobre esto con esas mismas tecnicas, publico." — public GitHub repo RamonsDka/post-github whose README follows the skills.

## Tasks

- T1 [S1] research: user's repos style analysis — explore — commit:
- T2 [S2,S5] research: archify + external tools/techniques — explore — commit:
- T3 [S1,S2,S5] save research docs — writer — commit: 67c477f
- T4 [S3,S4] skills + scripts + templates + tests — writer — commit: 8c2bbc1
- T4b [S3] enrich skills (self-contained toolkit, snippet library, examples, techniques, proposals) — writer — commit: 066d04e
- T5 [S3] global install + verify — parent
- T6 [S6] README (dogfooding skills), cover, diagrams, screenshots — writer — commit: 3b7b41d
- T7 [S6] publish public repo — parent

## Log

- L2: Evidence/decisions (parent): research handoffs at /tmp/post-github-research/T1-style-catalog.md and T2-tools-survey.md. Two registers: "craft" (storytold upstream, EN, flat-square static badges, real screenshot hero, [!NOTE], anchor index, 2-col screenshot tables, no diagrams) and "ramonsdev" (user's own, ES voseo, banner.svg, for-the-badge rows labelColor 1a1020 palette #ff8fc3 #c77dff #7ee0a0, community row, [!IMPORTANT] what/where/when tested, public odd/, privacy checklist for screenshots). archify pinned tt-a1i/archify@d6b0f71f25a3337ed2fcd09c973cacf67be7baba (sparse dir `archify/`, 25 MB); `archify doctor` OK; ERD export works ONLY with ARCHIFY_CHROME=<flatpak>/files/extra/chrome direct binary + ARCHIFY_CHROME_NO_SANDBOX=1; the Flatpak wrapper fails (ERR_FILE_NOT_FOUND for /tmp files). Public Post-GitHub README: English, hybrid like agent-youtube (accepted by user).
- L3: Correction (parent, from the rendered PNG): the archify orders ERD export shows 6 tables (customer, order, payment, inventory, product, order_item), not 5. docs/research/tools-survey.md:54 must say 6 (fix in T6).
- L4: Parent review of T4 (commit after tests green): skills total ~700 lines, too thin for S3 "super currado, detallado"; installed skills depend on locating the checkout for templates/scripts. Decision: T4b makes the installed github-post skill self-contained (templates + scripts shipped inside the skill dir) and adds a rich reference library. Repo license MIT (frontmatter license must match).
- L5: T5 real install (parent, 2026-11-28): skills in ~/.agents/skills and ~/.claude/skills (5 github-post* + archify symlink to vendor/archify/archify); installed github-post/scripts/readme_lint.py runs from /tmp (agent-youtube README -> []); archify doctor 'Archify is ready.'; mmdc 12.2.0, markdownlint-cli2 0.24.2, shot-scraper 1.12, freeze v0.2.2 on PATH; lychee 0.24.2 and oxipng 10.2.1 in ~/.cargo/bin which is NOT on PATH in agent shells. freeze PNG output crashes on this machine (Go 'fatal error: runtime: split stack overflow', also with --execute); freeze SVG output works (fz.sh -> 367 KB SVG) and Chrome renders it to PNG. T6 must document both workarounds (freeze -> SVG -> scripts/render.py; call ~/.cargo/bin/* or add to PATH).
- L1: cuando termines de todo eso, quiero que revise todos los ultimos post de mi gh y vea como estan construidos con sus indices, capturas, generacion de imagenes, graficos tipo ERD, puedes usar archify [https://github.com/tt-a1i/archify] para esto, ect.. y quiero que generes skills de esto como me gustan los post de gh todas esas reglas, instrucciones, recomendaciones, ect... alfo super surrado, detallado, con herramientas, recomendaciones, tecnicas, propuestas, tools, ect... esto ahora se me ocurrio una idea y quiero que en este directorio guarde todo lo retacionado a esto que te acabo de pedir, se llamaria Post-GitHub /home/rdk/p/post-github/ aqui tendriamos todo, las skills, documentacion, git, todo, y luego cundo tengamos algo super currado y bueno pues creamos otro post de gitub sobre esto con esas mismas tecnicas, publico. / puedes hacer una investigacion a ver si encuentras otras cosas que se peudan agregar, integrar, ect... / procede
