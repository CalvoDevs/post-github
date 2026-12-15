<p align="center">
  <a href="{{BRAND_HOME}}">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/brand/logo-light.svg">
      <img src="docs/brand/logo-dark.svg" width="200" alt="{{BRAND_NAME}} logo">
    </picture>
  </a>
</p>

<p align="center">
  <img src="docs/brand/app-icon.png" width="128" height="128" alt="{{APP_ICON_LITERAL_ALT}}">
</p>

<h1 align="center">{{PROJECT_NAME}}</h1>

<p align="center"><b>{{EXACT_ABOUT_TAGLINE_UNDER_120_CHARACTERS}}</b></p>

<p align="center">{{SUBTITLE_WITH_SCOPE_AND_ATTRIBUTION}}</p>

<p align="center">
  <img src="docs/images/hero.png" width="100%" alt="{{LITERAL_COVER_DESCRIPTION}}">
  <br>
  <sub>{{COVER_PROVENANCE}}</sub>
</p>

<p align="center">
  <img alt="Language: {{LANGUAGE}}" src="https://img.shields.io/badge/language-{{LANGUAGE_BADGE_VALUE}}-b7410e?style=flat-square">
  <img alt="Toolkit: {{TOOLKIT}}" src="https://img.shields.io/badge/toolkit-{{TOOLKIT_BADGE_VALUE}}-14a9c4?style=flat-square">
  <img alt="Platforms: {{PLATFORMS}}" src="https://img.shields.io/badge/platforms-{{PLATFORMS_BADGE_VALUE}}-0b7385?style=flat-square">
  <a href="#license"><img alt="License: {{LICENSE}}" src="https://img.shields.io/badge/license-{{LICENSE_BADGE_VALUE}}-blue?style=flat-square"></a>
  <img alt="Status: {{STATUS}}" src="https://img.shields.io/badge/status-{{STATUS_BADGE_VALUE}}-orange?style=flat-square">
  <br>
  <a href="{{SCAN_REPORT_URL}}"><img alt="{{SCAN_STATUS}}" src="https://img.shields.io/badge/scan-{{SCAN_BADGE_VALUE}}-4b9fd5?style=flat-square"></a>
  <a href="{{REVIEW_REPORT_URL}}"><img alt="{{REVIEW_STATUS}}" src="https://img.shields.io/badge/review-{{REVIEW_BADGE_VALUE}}-4b9fd5?style=flat-square"></a>
</p>

<p align="center">
  <a href="{{DISCORD_URL}}"><img alt="Join {{COMMUNITY_NAME}} on Discord" src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&amp;logo=discord&amp;logoColor=white" height="40"></a>
</p>

<p align="center">
  <a href="{{PRODUCT_URL}}"><b>{{PROJECT_NAME}} website</b></a> ·
  <a href="{{BRAND_HOME}}">{{BRAND_NAME}}</a> ·
  <a href="{{RELATED_PROJECTS_URL}}">Related projects</a>
</p>

> [!NOTE]
> **{{SPECIFIC_COMMUNITY_WELCOME}}** [Join the discussion]({{DISCORD_URL}}).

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

{{INPUT_ACTION_AND_OUTPUT}}

<table>
  <tr>
    <td width="50%"><img src="docs/images/feature-one.png" alt="{{VISIBLE_FEATURE_ONE_DETAILS}}"></td>
    <td width="50%"><img src="docs/images/feature-two.png" alt="{{VISIBLE_FEATURE_TWO_DETAILS}}"></td>
  </tr>
  <tr>
    <td><b>{{FEATURE_ONE}}</b>: {{FEATURE_ONE_PROVENANCE_AND_RESULT}}.</td>
    <td><b>{{FEATURE_TWO}}</b>: {{FEATURE_TWO_PROVENANCE_AND_RESULT}}.</td>
  </tr>
</table>

## How it works

{{WORKFLOW_OR_COMPONENT_BOUNDARY}}

![{{DIAGRAM_DESCRIPTION}}](docs/images/workflow.svg)

See [Architecture](docs/architecture.md).

## Use cases

- {{TASK_CONTEXT_AND_RESULT}}

## How to use

After [installation](#installation), run:

```sh
{{FIRST_USE_COMMAND}}
```

{{EXPECTED_RESULT}}. See the [CLI guide](docs/cli.md) and [control protocol](docs/control-protocol.md) for supported interfaces.

## Why use it

{{WHEN_THIS_APPROACH_IS_A_GOOD_FIT}}

## Advantages

- {{VERIFIABLE_BENEFIT_AND_EVIDENCE}}

## Disadvantages and limitations

- {{KNOWN_LIMIT_AND_WHO_IT_AFFECTS}}

## Requirements

{{SUPPORTED_PLATFORMS_RUNTIME_VERSIONS_AND_PERMISSIONS}}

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

| Platform | Artifact |
| --- | --- |
| {{PLATFORM}} | [{{FILENAME}}]({{DOWNLOAD_URL}}) |

Verify the published [checksums]({{CHECKSUMS_URL}}) before running `{{VERIFIED_INSTALLER_COMMAND}}`.

## What's included

{{SHIPPED_COMPONENTS_AND_WHERE_TO_FIND_THEM}}

### Status and roadmap

{{VERIFIED_STATUS_WITH_METHOD_AND_KNOWN_GAPS}}. See [Roadmap](ROADMAP.md).

### Related projects

[{{RELATED_PROJECT_NAME}}]({{RELATED_PROJECT_URL}}): {{RELATION_TO_THIS_PROJECT}}.

## Acknowledgements

{{UPSTREAM_PROJECTS_CONTRIBUTIONS_AND_REVISIONS}}

## License

{{SPDX_ID}}. See [LICENSE](LICENSE), [NOTICE](NOTICE), and [asset attribution](ATTRIBUTION.md).
