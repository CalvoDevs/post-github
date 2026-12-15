<!-- CalvoDev cover: use #050b1a navy and #0a1428 for panels, #22d3ee for the cyan glow,
     and #2563eb / #3b82f6 for blue accents. Use white text and the CalvoDev wordmark
     (Calvo in white, Dev in blue). Use docs/brand/calvodev-logo.png in the cover design
     once available. Approved taglines: "TECH & CODE", "SOFTWARE DEVELOPER",
     and "Learn · Build · Grow · Connect". Keep the README tagline specific to the project. -->
<div align="center">
  <img src="docs/assets/banner.svg" width="100%" alt="{{PROJECT_NAME}}: {{LITERAL_BANNER_DESCRIPTION}}">
  <br>
  <sub>{{BANNER_PROVENANCE}}</sub>
  <h1>{{PROJECT_NAME}}</h1>
  <b>{{EXACT_ABOUT_TAGLINE_UNDER_120_CHARACTERS}}</b>
  <br>
  {{SUBTITLE_WITH_SCOPE}}
  <br><br>
  <a href="CHANGELOG.md"><img alt="Version {{VERSION}}" src="https://img.shields.io/badge/version-{{VERSION_BADGE_VALUE}}-2563eb?style=for-the-badge&amp;labelColor=050b1a"></a>
  <br>
  <img alt="Stack: {{STACK}}" src="https://img.shields.io/badge/stack-{{STACK_BADGE_VALUE}}-3b82f6?style=for-the-badge&amp;labelColor=050b1a">
  <a href="#license"><img alt="License: {{SPDX_ID}}" src="https://img.shields.io/badge/license-{{LICENSE_BADGE_VALUE}}-22d3ee?style=for-the-badge&amp;labelColor=050b1a"></a>
  <br>
  <a href="https://github.com/{{OWNER}}/{{REPO}}/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/{{OWNER}}/{{REPO}}?style=for-the-badge&amp;labelColor=050b1a&amp;color=2563eb"></a>
  <a href="https://github.com/{{OWNER}}/{{REPO}}/actions/workflows/{{WORKFLOW}}"><img alt="CI workflow status" src="https://img.shields.io/github/actions/workflow/status/{{OWNER}}/{{REPO}}/{{WORKFLOW}}?style=for-the-badge&amp;labelColor=050b1a&amp;color=3b82f6"></a>
  <a href="https://github.com/{{OWNER}}/{{REPO}}/commits"><img alt="Last commit" src="https://img.shields.io/github/last-commit/{{OWNER}}/{{REPO}}?style=for-the-badge&amp;labelColor=050b1a&amp;color=22d3ee"></a>
  <br>
  <a href="https://discord.gg/gbRjqCsv7"><img alt="Discord: CalvoDev" src="https://img.shields.io/badge/Discord-CalvoDev-2563eb?style=for-the-badge&amp;labelColor=050b1a&amp;logo=discord&amp;logoColor=white"></a>
  <a href="https://www.youtube.com/@Calvo-Dev"><img alt="YouTube: @Calvo-Dev" src="https://img.shields.io/badge/YouTube-%40Calvo--Dev-3b82f6?style=for-the-badge&amp;labelColor=050b1a&amp;logo=youtube&amp;logoColor=white"></a>
  <a href="https://wiki.rdktech.us/"><img alt="CalvoDev Wiki" src="https://img.shields.io/badge/Wiki-CalvoDev-22d3ee?style=for-the-badge&amp;labelColor=050b1a&amp;logo=readthedocs&amp;logoColor=white"></a>
  <br><br>
  <a href="docs/install.md"><b>Install</b></a> &nbsp;•&nbsp;
  <a href="docs/usage.md">Usage</a> &nbsp;•&nbsp;
  <a href="docs/troubleshooting.md">Troubleshooting</a>
</div>

---

> [!IMPORTANT]
> - **What was tested:** {{EXACT_SCENARIO_AND_RESULT}}.
> - **Where and when:** {{OS_RUNTIME_VERSION_PROJECT_REVISION_AND_DATE}}.
> - **Scope:** {{FIXTURE_OR_LIVE_DATA_AND_OMITTED_ACTIONS}}.

<p align="center">
  <a href="#what-it-is">What it is</a> · <a href="#what-it-does">What it does</a> ·
  <a href="#how-it-works">How it works</a> · <a href="#use-cases">Use cases</a> ·
  <a href="#how-to-use">How to use</a> · <a href="#why-use-it">Why use it</a> ·
  <a href="#advantages">Advantages</a> · <a href="#disadvantages-and-limitations">Limitations</a> ·
  <a href="#requirements">Requirements</a> · <a href="#installation">Installation</a> ·
  <a href="#whats-included">What's included</a> · <a href="#acknowledgements">Acknowledgements</a> ·
  <a href="#license">License</a>
</p>

## What it is

{{PROJECT_TYPE_AND_INTENDED_READER}}

## What it does

{{SPECIFIC_TASK_AND_RESULT}}

<p align="center">
  <img src="docs/assets/hero.png" width="92%" alt="{{LITERAL_RESULT_DESCRIPTION}}">
  <br>
  <sub>{{FIXTURE_OR_CAPTURE_PROVENANCE_AND_ANY_REDACTION}}</sub>
</p>

<table>
  <tr>
    <td width="50%"><img src="docs/assets/before.png" alt="{{LITERAL_BEFORE_DESCRIPTION}}"><br><sub>{{BEFORE_PROVENANCE}}</sub></td>
    <td width="50%"><img src="docs/assets/after.png" alt="{{LITERAL_AFTER_DESCRIPTION}}"><br><sub>{{AFTER_PROVENANCE}}</sub></td>
  </tr>
</table>

## How it works

{{COMPONENTS_AND_THE_DATA_THEY_HANDLE}}

![{{DIAGRAM_DESCRIPTION}}](docs/assets/workflow.svg)

## Use cases

- {{TASK_CONTEXT_AND_RESULT}}

## How to use

After [installation](#installation), run:

```sh
{{FIRST_USE_COMMAND}}
```

{{EXPECTED_OUTPUT_AND_WHAT_TO_DO_WITH_IT}}

### Guides

| To | Read |
| --- | --- |
| Install and uninstall | [Installation](docs/install.md) |
| Run an example | [Usage](docs/usage.md) |
| Diagnose an error | [Troubleshooting](docs/troubleshooting.md) |
| Check scope and decisions | [ODD task](odd/tasks/{{REPO}}.md) |

### Testing

```sh
{{REPRODUCIBLE_TEST_COMMAND}}
```

{{OBSERVED_RESULT_AND_LIMITS}}

## Why use it

{{WHEN_THIS_APPROACH_IS_A_GOOD_FIT}}

## Advantages

- {{VERIFIABLE_BENEFIT_AND_EVIDENCE}}

## Disadvantages and limitations

- {{KNOWN_LIMIT_AND_WHO_IT_AFFECTS}}

## Requirements

{{SUPPORTED_PLATFORMS_HOST_VERSIONS_AND_PERMISSIONS}}

## Installation

### Manual

```sh
{{MANUAL_INSTALL_COMMANDS}}
```

### With an AI agent

```text
Install {{PROJECT_NAME}} at {{PINNED_SOURCE_URL}} for {{SUPPORTED_HOST}}. Read the manual installation steps first and tell me which files and tools they affect. Ask before network access, installing dependencies or using an account. After approval, install only to {{EXPECTED_DESTINATION}}, run {{READ_ONLY_SMOKE_CHECK}}, and report what changed.
```

### Installers and one-liners

Verify the pinned installer from {{INSTALLER_SOURCE_AND_CHECKSUM}} before running:

```sh
{{VERIFIED_INSTALLER_COMMAND}}
```

## What's included

{{SHIPPED_COMPONENTS_AND_WHERE_TO_FIND_THEM}}

## Acknowledgements

{{SOURCE_PROJECTS_PINNED_REVISIONS_AND_LICENSES}}

## License

[{{SPDX_ID}}](LICENSE).
