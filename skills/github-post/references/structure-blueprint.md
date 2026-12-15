# README structure blueprint

Use this order for a new README or an approved rewrite. For an existing README, [audit first](audit-mode.md): a different heading or order is not grounds to replace working copy. Apply the register with the matching template under `assets/templates/` in an installed toolkit or `templates/` in the source checkout. Remove unused sample links, rows, and placeholders.

**R** = required in this pack; **O** = optional when it answers a reader question. A required section can be short. State what is unsupported rather than inventing a badge, requirement, use case, or install channel.

| In order | Purpose | CLI | Library | Web app | Agent skill | Infra |
| --- | --- | --- | --- | --- | --- | --- |
| Cover (portada) | Show the product, its output, or an honest illustration. Caption the source. | R | R | R | R | R |
| Badges | Communicate verified release, platform, status, or license facts in the chosen register. | R | R | R | R | R |
| Index | Link every H2 from the header. Use GitHub's actual anchors. | R | R | R | R | R |
| What it is | Name the project type and intended reader in plain language. | R | R | R | R | R |
| What it does | Name the input, action and output. Show evidence when it helps. | R | R | R | R | R |
| How it works | Explain the workflow or system boundary. | R | R | R | R | R |
| ↳ Diagram | Show the main flow or architecture compactly. Give a text equivalent. | O | O | R | R | R |
| Use cases | Describe tasks in context. Distinguish verified deployments from illustrative examples. | R | R | R | R | R |
| How to use | Show a command, import, UI walkthrough, agent invocation, or deployment check with the expected result. Link to Installation. | R | R | R | R | R |
| Why use it | Say when this approach fits and when to pick another. | R | R | R | R | R |
| Advantages | Back claimed benefits with observed results or supported behavior. | R | R | R | R | R |
| Disadvantages and limitations | State unsupported platforms, operating costs, permissions, or other known trade-offs. | R | R | R | R | R |
| Requirements | List runtimes, versions, tools, platforms, permissions, and any account or cost prerequisites. | R | R | R | R | R |
| Installation | State scope and link any verification, upgrade, rollback, or uninstall instructions the repo supports. | R | R | R | R | R |
| ↳ Manual | Give supported install, integration, or deployment steps and a smoke check. For a hosted-only app say no local install is supported and link the entry point. | R | R | R | R | R |
| ↳ With an AI agent | Give a fenced copy-paste prompt that follows verified manual steps within permission and path limits. | O | O | O | R | O |
| ↳ Installers and one-liners | List supported package commands, release installers or bootstraps, with version/source and verification. | O | O | O | O | O |
| What's included | Name the commands, modules, UI surfaces, skills or deployed resources that the reader gets. | R | R | R | R | R |
| Acknowledgements | Credit upstream work and contributors where relevant. Keep required legal notices even if this heading is omitted. | O | O | O | O | O |
| License | Link the actual terms, name the SPDX identifier if applicable, and distinguish separate asset or dependency terms. Final H2. | R | R | R | R | R |

Use the most relevant repo-type column for hybrids; preserve each applicable requirement. Both templates show all three install routes. Offer an agent-assisted route wherever the agent can safely follow the manual steps; no separate integration is needed. Omit optional routes with no supported instructions and record the reason in the plan, not as an empty section. If an agent skill has no usable agent-assisted path, flag the gap instead of publishing a prompt that can't work. Keep install routes as H3s; no separate index entries are needed.

For diagrams, use `github-post-diagrams` for an Archify workflow, ERD or architecture view and `github-post-stack` for a logo-based stack diagram. Use a small native Mermaid diagram when it answers the same question without a rendered asset. For a small CLI or library with no meaningful flow to draw, use prose alone. If a required export is blocked, state the gap and provide diagram source or native Mermaid if available. See the [section catalog](section-catalog.md) for optional content patterns.

## Proposals to consider

These are choices for the owner, not additions to every README. Keep retained extras before License and index them if they are H2s. See [publication proposals](proposals.md) for release and repository settings.

| Proposal | When it earns its place |
| --- | --- |
| Quick start in three commands | If a first result takes three or fewer verified commands, show install, run and verify under How to use. Link to Requirements and Installation; keep mandatory setup visible. For a UI, use the shortest verified click path instead. |
| FAQ | Answer recurring selection or usage questions when they have different answers from the first-use example. Link out if it grows. |
| Troubleshooting | For known failures, list the exact symptom, likely cause and verified fix. Keep the common failure near its install step. |
| Roadmap | Link a maintained issue list or roadmap. Distinguish plans from shipped work. |
| Contributing | Link real setup, checks and submission rules when outside changes are welcome. |
| Star history | Propose a link or small chart for an owner who wants public adoption history. It measures stars, not quality; avoid the extra remote image if it distracts from the demo. |
| i18n links | Link maintained language editions near the title using their own language names, e.g. Français → `README.fr.md`. |
| Social preview | If the repo will be shared, propose a separate 1280×640 image under 1 MB. Inspect thumbnail crop and ask before changing settings. |
| Collapsible detail | Use `<details>` for long configuration matrices or secondary examples, with a descriptive `<summary>`. Keep the working example, prerequisites, and safety warnings visible. |

## Sources and what to borrow

- [Make a README](https://www.makeareadme.com/) recommends beginner-friendly install steps and the smallest useful example with expected output. Put detailed examples in linked docs; propose support, roadmap, and contributing sections only when the project can maintain them.
- [standard-readme](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) specifies a short description, H2 navigation and license placement. It permits skipping the index under 100 lines; this pack keeps an inline index for both registers. Use its locale naming and consider local static assets when they avoid external requests.
- [GitHub README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) explains the generated Outline and recommends relative links. Keep the explicit index as an entry point and link longer reference docs rather than duplicating them.
- GitHub documents [alerts](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#alerts), [the picture element](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#the-picture-element), [collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections), and [social previews](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview). Use alerts sparingly for consequences or evidence boundaries. Use a descriptive `<img>` fallback in `<picture>` and check both themes.
- [awesome-readme](https://github.com/matiassingers/awesome-readme#examples) is a source of examples, not a spec. Aimeos shows product evidence near the top; create-go-app shows a CLI quick start and terminal demo. Borrow the pattern if it serves the reader, not the original artwork or claims.
