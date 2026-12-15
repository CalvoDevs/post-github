# Badge source book

Sources: [SoundCraft header](https://github.com/storytold/soundcraft), [Agent-Youtube header](https://github.com/RamonsDka/agent-youtube), and the [calvodev badge rows](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#calvodev). For endpoint and escaping syntax, see [Shields static badges](https://shields.io/badges/static-badge) and [Simple Icons](https://simpleicons.org/). Remote badge fetches are not validated by the local linter.

`https://img.shields.io/badge/<label>-<message>-<color>?style=flat-square&logo=rust` describes an editorial claim. Use `/badge/<message>-<color>` if it needs no separate label. Dynamic endpoints read provider data; for example `/github/actions/workflow/status/<owner>/<repo>/<workflow-file>` follows a real workflow, and `/github/last-commit/<owner>/<repo>` follows a repository's history. Link the badge to the evidence behind the claim, not to `img.shields.io` itself.

| Literal text | Path segment treatment | Example |
| --- | --- | --- |
| Space | `%20` (Shields also accepts single `_` as space) | `no%20deps`, `Scanned_by` |
| Hyphen | `--` inside a label/message; single `-` separates segments | `pre--alpha`, `Apache--2.0` |
| Underscore | `__` for literal `_` | `x86__64` |
| Middle dot | UTF-8 `%C2%B7`, with spaces encoded separately | `Linux%20%C2%B7%20Web` |
| Percent or slash | `%25` or `%2F` inside text | `100%25`, `Shell%20%2F%20Pi` |

Encode query values with URL encoding, not Shields path escaping. In HTML attributes use `&amp;` between query parameters. `logo` takes a Simple Icons slug, not a display name (`rust`, `discord`, `sonarqubecloud`); check the slug and contrast before using `logoColor=white`. An icon alone doesn't replace an informative alt label.

## Choose a source

| Register or case | Use |
| --- | --- |
| `craft` | Use semantic Shields `flat-square` badges. Look up categories and logo slugs in [md-badges](https://github.com/inttter/md-badges); replace its sample link with evidence. Keep the separate Discord exception. |
| `calvodev` | Start from [Badges4-README.md-Profile](https://github.com/alexandresanlim/Badges4-README.md-Profile) for Shields `for-the-badge` logos and tech/social rows. Use the CalvoDev palette and the project’s actual stack and destinations. |
| Explicit hybrid | Keep the selected base register’s badge style. If the owner approves a shadcn look for a specific row, use [shieldcn](https://github.com/jal-co/shieldcn) in the relevant body section. Non-Shields header images can be mistaken for the cover by the linter. |
| Profile or repository metrics | Use [lowlighter/metrics](https://github.com/lowlighter/metrics) below the header when a chart answers a reader question. Profile language mix or contribution activity belongs on the profile; a repository may use its own contributor or issue/PR activity. Skip vanity charts in craft. |

Use real values and meaningful alt text. Open the badges and their destinations, and check light/dark rendering before shipping.

## Craft and English hybrid snippets

Craft uses `flat-square` with the default label background and semantic colors: Rust `b7410e`, toolkit `14a9c4`, platforms `0b7385`, blue license and orange pre-alpha in SoundCraft. The single larger Discord row is the exception. To adapt md-badges' Python snippet for craft, use `![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff&style=flat-square)` if the project uses Python.

The first eight examples below match SoundCraft claims; the next six match Agent-Youtube's hybrid. Copy only claims you can verify; replace project references when adapting them.

```html
<img alt="Rust" src="https://img.shields.io/badge/100%25-Rust-b7410e?style=flat-square&amp;logo=rust">
<img alt="UI: egui" src="https://img.shields.io/badge/UI-egui-14a9c4?style=flat-square">
<img alt="macOS, Windows, Linux, FreeBSD and Web" src="https://img.shields.io/badge/macOS%20%C2%B7%20Windows%20%C2%B7%20Linux%20%C2%B7%20FreeBSD%20%C2%B7%20Web-0b7385?style=flat-square">
<img alt="License: MIT OR Apache-2.0" src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue?style=flat-square">
<img alt="Status: pre-alpha" src="https://img.shields.io/badge/status-pre--alpha-orange?style=flat-square">
<a href="https://sonarcloud.io/project/overview?id=storytold_soundcraft"><img alt="Scanned by SonarCloud" src="https://img.shields.io/badge/Scanned_by-SonarCloud-4b9fd5?style=flat-square&amp;logo=sonarqubecloud&amp;logoColor=white"></a>
<a href="https://coderabbit.ai"><img alt="Reviewed by CodeRabbit" src="https://img.shields.io/coderabbit/prs/github/storytold/soundcraft?style=flat-square&amp;label=Reviewed%20by%20CodeRabbit&amp;logo=coderabbit"></a>
<a href="https://discord.gg/artcraft"><img alt="Join ArtCraft on Discord" src="https://img.shields.io/badge/Join%20us%20on%20Discord-5865F2?style=for-the-badge&amp;logo=discord&amp;logoColor=white" height="40"></a>
<a href="#license"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue?style=flat-square"></a>
<a href="#the-eleven-skills"><img alt="11 skills" src="https://img.shields.io/badge/11%20skills-FF0033?style=flat-square"></a>
<a href="#tubemaster-oauth"><img alt="MCP: TubeMaster" src="https://img.shields.io/badge/MCP-TubeMaster-FF0033?style=flat-square"></a>
<img alt="Gentle Shell / Pi subagent" src="https://img.shields.io/badge/Gentle%20Shell%20%2F%20Pi-subagent-24242a?style=flat-square">
<img alt="Claude Code skills" src="https://img.shields.io/badge/Claude%20Code-skills-24242a?style=flat-square">
<img alt="Python 3 tools: no third-party Python dependencies" src="https://img.shields.io/badge/Python%203%20tools-no%20deps-3776AB?style=flat-square">
```

## CalvoDev snippets

Use `for-the-badge` with navy `labelColor=050b1a` (or `0a1428`), blue `2563eb` and `3b82f6`, and cyan `22d3ee`. Include version, stars, CI or last commit only when the target exists and the information helps the reader. Replace `OWNER`, `REPO`, `TAG`, and `WORKFLOW.yml` with actual public values from the destination repository.

```html
<a href="CHANGELOG.md"><img alt="Version: TAG" src="https://img.shields.io/badge/version-TAG-2563eb?style=for-the-badge&amp;labelColor=050b1a"></a>
<a href="https://github.com/OWNER/REPO/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/OWNER/REPO?style=for-the-badge&amp;labelColor=050b1a&amp;color=3b82f6"></a>
<a href="https://github.com/OWNER/REPO/actions/workflows/WORKFLOW.yml"><img alt="Build workflow status" src="https://img.shields.io/github/actions/workflow/status/OWNER/REPO/WORKFLOW.yml?style=for-the-badge&amp;labelColor=050b1a&amp;color=22d3ee"></a>
<a href="https://github.com/OWNER/REPO/commits"><img alt="Last commit" src="https://img.shields.io/github/last-commit/OWNER/REPO?style=for-the-badge&amp;labelColor=050b1a&amp;color=3b82f6"></a>
```

### Tech stack and community

Post-GitHub uses Python and Bash. The Python logo is listed in md-badges; the Bash and social logo slugs below come from Badges4. Keep only the stack entries the destination project actually uses.

```markdown
![Python](https://img.shields.io/badge/Stack-Python-2563eb?style=for-the-badge&labelColor=050b1a&logo=python&logoColor=white) ![Bash](https://img.shields.io/badge/Stack-Bash-3b82f6?style=for-the-badge&labelColor=050b1a&logo=gnu-bash&logoColor=white)
```

For CalvoDev-owned repositories, use the real community links:

```html
<p align="center">
  <a href="https://discord.gg/gbRjqCsv7"><img alt="Discord: CalvoDev" src="https://img.shields.io/badge/Discord-CalvoDev-2563eb?style=for-the-badge&amp;labelColor=050b1a&amp;logo=discord&amp;logoColor=white"></a>
  <a href="https://www.youtube.com/@Calvo-Dev"><img alt="YouTube: @Calvo-Dev" src="https://img.shields.io/badge/YouTube-%40Calvo--Dev-3b82f6?style=for-the-badge&amp;labelColor=050b1a&amp;logo=youtube&amp;logoColor=white"></a>
  <a href="https://wiki.rdktech.us/"><img alt="CalvoDev Wiki" src="https://img.shields.io/badge/Wiki-CalvoDev-22d3ee?style=for-the-badge&amp;labelColor=050b1a&amp;logo=readthedocs&amp;logoColor=white"></a>
</p>
```

## Shieldcn variant

This body badge uses the static `/badge/{label}-{message}-{color}.svg` route, the `outline` variant, `size=sm` and the Python logo. Use `<picture>` for the two theme modes, with a descriptive `alt` on the fallback image.

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/badge/Stack-Python-2563eb.svg?variant=outline&amp;size=sm&amp;mode=dark&amp;logo=python">
  <img alt="Stack: Python" src="https://shieldcn.dev/badge/Stack-Python-2563eb.svg?variant=outline&amp;size=sm&amp;mode=light&amp;logo=python">
</picture>
```

## Metrics card

After approval, follow the [GitHub Action setup](https://github.com/lowlighter/metrics/blob/latest/.github/readme/partials/documentation/setup/action.md). In a profile workflow job’s `steps`, use the languages plugin and write the SVG at the repository root. A scheduled workflow can refresh the card. The default output commits to the target repository, so agree on the write permissions and use a least-privilege Actions secret. Review the rendered data for private information.

```yaml
- uses: lowlighter/metrics@65836723097537a54cd8eb90f61839426b4266b6 # upstream stable revision
  with:
    token: ${{ secrets.METRICS_TOKEN }}
    filename: github-metrics.svg
    base: ""
    plugin_languages: "yes"
```

Embed the generated file from the README at the repository root:

```markdown
![GitHub profile language breakdown](./github-metrics.svg)
```

For a repository card, set `template: repository`, `user` to the repository owner and `repo` to its name. Choose a repo-specific plugin such as `plugin_followup: "yes"` for issue and pull request activity. Update the alt text and add a text summary or evidence link if the card contains figures readers need.

## Before publishing

Link Agent-Youtube's `11 skills` to the list while that number is true. Don't spell a made-up stars count into a static badge or borrow a CI badge from upstream. Don't use generic CI and last-commit rows to fill a craft header. If a static badge should render offline, keep an approved local asset and verify its claim by hand; the project linter only checks Shields URLs for register policy. Confirm all badges and links in the rendered page, including narrow-width wrapping.
