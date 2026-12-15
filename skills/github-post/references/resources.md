# README asset sources

Consult [capability preflight](capability-preflight.md) before fetching or generating assets. Treat a catalog's code license, an individual artwork license, trademark policy and service terms as separate checks. Before embedding or copying an asset, record its exact source and version, usage terms, attribution, changes and destination path. Prefer local, versioned copies for permitted static assets. If rights are unclear, use a generic icon, ordinary text, or a source the owner can authorize.

## Icons and logo sets

| Source | Use | License and rights notes |
| --- | --- | --- |
| [svgl](https://svgl.app/) ([source](https://github.com/pheralb/svgl)) | Tech and vendor wordmarks, often with theme variants. | MIT project code; confirm each brand's terms. |
| [Simple Icons](https://simpleicons.org/) | Single-color brand marks and Shields logo slugs. | CC0 project collection; inspect per-icon source, license and brand guidelines. |
| [Devicon](https://devicon.dev/) | Language, framework and tool icons. | MIT project; consult the upstream brand rules for logos. |
| [Lucide](https://lucide.dev/) | Generic roles, controls and concepts. | ISC for Lucide; retained upstream Feather icons have MIT notices. Keep the applicable notice. |
| [Tabler Icons](https://tabler.io/icons) | Generic workflow, UI and infrastructure glyphs. | MIT; keep the notice when redistributing. |
| [Iconify](https://iconify.design/) | Find glyphs across named sets. | Check the selected set's license, not just Iconify's tooling license. |
| [gilbarbara/logos](https://github.com/gilbarbara/logos) | SVG logos for developer tools and services. | Check the cited logo source and brand terms; the repository license is not a trademark grant. |
| Vendor packs: [AWS](https://aws.amazon.com/architecture/icons/), [Azure](https://learn.microsoft.com/en-us/azure/architecture/icons/), [Google Cloud](https://cloud.google.com/icons), [Kubernetes](https://github.com/kubernetes/community/tree/master/icons) | Use the official service symbol when omitting the brand would make a diagram ambiguous. | Use the terms on the vendor download page or pack. Check restrictions on recoloring, cropping, and implications of endorsement. |

## Badges

| Source | Use | License and rights notes |
| --- | --- | --- |
| [Shields.io](https://shields.io/) | Static facts and live CI/release status. Link each badge to its evidence. | [Apache-2.0 project](https://github.com/badges/shields); provider data and included logos have separate terms. |
| [Badges4-README.md-Profile](https://github.com/alexandresanlim/Badges4-README.md-Profile) | Find ready-made Shields `for-the-badge` URLs for tech stacks and social rows. Start from its colors and Simple Icons slugs such as `gnu-bash`, `discord` and `youtube`, then apply the register's palette, alt text and real destinations. | [MIT catalog](https://github.com/alexandresanlim/Badges4-README.md-Profile/blob/master/LICENSE); verify brand terms separately. |
| [md-badges](https://github.com/inttter/md-badges) | Find static Shields snippets by category, including CI, coverage, databases and languages. Replace the sample `(#)` link with evidence or remove it. Add `style=flat-square` for craft; use a live endpoint if reporting CI status. | [MIT catalog](https://github.com/inttter/md-badges/blob/main/LICENSE); a snippet does not grant trademark rights. |
| [shieldcn](https://github.com/jal-co/shieldcn) ([docs](https://shieldcn.dev/docs)) | Shadcn/ui-style SVG badges for an approved variant outside the default header row. Use `https://shieldcn.dev/badge/{label}-{message}-{color}.svg` or a provider route such as `/github/{owner}/{repo}/license.svg`; set `variant`, `size`, `mode` and `logo` as needed. | [MIT project](https://github.com/jal-co/shieldcn/blob/main/LICENSE); check the hosted service and brand terms separately. |
| [Badgen](https://badgen.net/) | Alternative static or service badges. | [MIT project](https://github.com/badgen/badgen.net); verify provider service and logo terms. |
| [Skill Icons](https://skillicons.dev/) | Small tech stack strip, grouped by relevance. | [MIT project](https://github.com/tandpfun/skill-icons); individual marks have their own terms. |
| [Shields styles](https://shields.io/badges/static-badge) | Use `flat-square` for craft (except Discord) and `for-the-badge` for `calvodev`; follow the header skill's palette. | A style parameter changes shape, not the rights to the logo or claim. |

The bundled linter treats the last non-Shields header image as the cover candidate. In the standard cover → badges → index layout, use Shields in the badge row; place other badge images in the relevant body section or use text links. Verify their claims and accessibility by hand whichever provider you choose.

## Covers, images and widgets

| Source | Use | License and rights notes |
| --- | --- | --- |
| [Capsule Render](https://github.com/kyechan99/capsule-render) | Text banner when it adds orientation, not demo evidence. | MIT project; check any fonts, artwork and hosted service used. |
| [Readme Typing SVG](https://github.com/DenverCoder1/readme-typing-svg) | Optional animated tagline. Prefer readable static text; keep the same information available without motion. | MIT project; check font terms and renderer dependency. |
| [GitHub Readme Stats](https://github.com/anuraghazra/github-readme-stats) | Profile cards or public project pin cards when relevant. | MIT project; treat data, credentials for self-hosting and remote request limits separately. |
| [lowlighter/metrics](https://github.com/lowlighter/metrics) | GitHub Action that generates SVG cards. On a profile use relevant plugins such as languages or isocalendar; for a repository use `template: repository`, `user` and `repo` only if the data answers a reader question. Embed the generated `filename` with Markdown or HTML. | [MIT project](https://github.com/lowlighter/metrics/blob/latest/LICENSE); check token scopes and the rendered data before sharing. The Action can commit the SVG; get approval before enabling it. |
| [Star History](https://github.com/star-history/star-history) | Optional chart of a public repo's stars over time. | MIT project; check a hosted embed's availability and terms before relying on it. |
| [Unsplash](https://unsplash.com/license) | Licensed photo for an illustrative cover, never a stand-in for product evidence. | Follow the Unsplash License and, for API use, the separate API terms. Check depicted people, brands and property; credit the photographer and link the source. |

Add further verified sources to the relevant section above. Record any use or attribution instructions from the owner.
