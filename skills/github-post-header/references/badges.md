# Badge source book

Sources: [SoundCraft header](https://github.com/storytold/soundcraft), [Agent-Youtube header](https://github.com/RamonsDka/agent-youtube), and the [ramonsdev badge rows](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#ramonsdev). For endpoint and escaping syntax, see [Shields static badges](https://shields.io/badges/static-badge) and [Simple Icons](https://simpleicons.org/). Remote badge fetches are not validated by the local linter.

`https://img.shields.io/badge/<label>-<message>-<color>?style=flat-square&logo=rust` describes an editorial claim. Use `/badge/<message>-<color>` if it needs no separate label. Dynamic endpoints read provider data; for example `/github/actions/workflow/status/<owner>/<repo>/<workflow-file>` follows a real workflow, and `/github/last-commit/<owner>/<repo>` follows a repository's history. Link the badge to the evidence behind the claim, not to `img.shields.io` itself.

| Literal text | Path segment treatment | Example |
| --- | --- | --- |
| Space | `%20` (Shields also accepts single `_` as space) | `no%20deps`, `Scanned_by` |
| Hyphen | `--` inside a label/message; single `-` separates segments | `pre--alpha`, `Apache--2.0` |
| Underscore | `__` for literal `_` | `x86__64` |
| Middle dot | UTF-8 `%C2%B7`, with spaces encoded separately | `Linux%20%C2%B7%20Web` |
| Percent or slash | `%25` or `%2F` inside text | `100%25`, `Shell%20%2F%20Pi` |

Encode query values with URL encoding, not Shields path escaping. In HTML attributes use `&amp;` between query parameters. `logo` takes a Simple Icons slug, not a display name (`rust`, `discord`, `sonarqubecloud`); check the slug and contrast before using `logoColor=white`. An icon alone doesn't replace an informative alt label.

## Craft and English hybrid snippets

Craft uses `flat-square` with the default label background and semantic colors: Rust `b7410e`, toolkit `14a9c4`, platforms `0b7385`, blue license and orange pre-alpha in SoundCraft. The single larger Discord row is the exception. The first eight below match SoundCraft claims; the next six match Agent-Youtube's hybrid. Copy only claims you can verify; replace project references when adapting them.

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

## Ramonsdev snippets

Use `for-the-badge`, `labelColor=1a1020` (or `14242d` for blue-black), pink `ff8fc3`, violet `c77dff`, and green `7ee0a0`. Use the observed version, stars, CI and last-commit pattern. Replace `OWNER`, `REPO`, `TAG`, and `WORKFLOW.yml` with actual public values from the destination repository.

```html
<a href="CHANGELOG.md"><img alt="Version: TAG" src="https://img.shields.io/badge/version-TAG-ff8fc3?style=for-the-badge&amp;labelColor=1a1020"></a>
<a href="https://github.com/OWNER/REPO/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/OWNER/REPO?style=for-the-badge&amp;labelColor=1a1020&amp;color=c77dff"></a>
<a href="https://github.com/OWNER/REPO/actions/workflows/WORKFLOW.yml"><img alt="Build workflow status" src="https://img.shields.io/github/actions/workflow/status/OWNER/REPO/WORKFLOW.yml?style=for-the-badge&amp;labelColor=1a1020&amp;color=7ee0a0"></a>
<a href="https://github.com/OWNER/REPO/commits"><img alt="Last commit" src="https://img.shields.io/github/last-commit/OWNER/REPO?style=for-the-badge&amp;labelColor=1a1020&amp;color=c77dff"></a>
```

Do link Agent-Youtube's `11 skills` to the list while that number is true. Don't spell a made-up stars count into a static badge or borrow a CI badge from upstream. Don't use generic CI and last-commit rows to fill a craft header. If a static badge should render offline, keep an approved local asset and verify its claim by hand; the project linter only checks Shields URLs for register policy. Confirm all badges and links in the rendered page, including narrow-width wrapping.