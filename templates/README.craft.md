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
  <img alt="Language: {{LANGUAGE}}" src="https://img.shields.io/badge/language-{{LANGUAGE_BADGE_VALUE}}-b7410e?style=flat-square">
  <img alt="Toolkit: {{TOOLKIT}}" src="https://img.shields.io/badge/toolkit-{{TOOLKIT_BADGE_VALUE}}-14a9c4?style=flat-square">
  <img alt="Platforms: {{PLATFORMS}}" src="https://img.shields.io/badge/platforms-{{PLATFORMS_BADGE_VALUE}}-0b7385?style=flat-square">
  <a href="#license-and-credits"><img alt="License: {{LICENSE}}" src="https://img.shields.io/badge/license-{{LICENSE_BADGE_VALUE}}-blue?style=flat-square"></a>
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

<br>

<p align="center">
  <img src="docs/images/hero.png" width="100%" alt="{{LITERAL_SCREEN_DESCRIPTION}}">
  <br>
  <sub>{{REAL_SCREENSHOT_PROVENANCE}}</sub>
</p>

> [!NOTE]
> **{{SPECIFIC_COMMUNITY_WELCOME}}** [Join the discussion]({{DISCORD_URL}}).

<p align="center">
  <a href="#what-it-does">What it does</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#for-agents-and-scripts">Agents &amp; scripts</a> ·
  <a href="#how-its-built">How it's built</a> ·
  <a href="#status-and-roadmap">Status</a> ·
  <a href="#downloads">Downloads</a> ·
  <a href="#related-projects">Related projects</a> ·
  <a href="#license-and-credits">License</a>
</p>

## What it does

{{WORKFLOW_AND_WHO_USES_IT}}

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

## Getting started

{{REQUIREMENTS_AND_WHAT_THE_EXAMPLE_PRODUCES}}

```sh
{{INSTALL_COMMAND}}
{{FIRST_USE_COMMAND}}
```

## For agents and scripts

{{SUPPORTED_INTERFACES_AND_LIMITS}}

```sh
{{AGENT_OR_CLI_COMMAND}}
```

See the [CLI guide](docs/cli.md) and [control protocol](docs/control-protocol.md).

## How it's built

| Layer | Responsibility |
| --- | --- |
| {{LAYER}} | {{WHAT_IT_DOES}} |

See [Architecture](docs/architecture.md).

## Status and roadmap

{{VERIFIED_STATUS_WITH_METHOD_AND_KNOWN_GAPS}} See [Roadmap](ROADMAP.md).

## Downloads

| Platform | Artifact |
| --- | --- |
| {{PLATFORM}} | [{{FILENAME}}]({{DOWNLOAD_URL}}) |

Verify the published [checksums]({{CHECKSUMS_URL}}).

## Related projects

[{{RELATED_PROJECT_NAME}}]({{RELATED_PROJECT_URL}}): {{RELATION_TO_THIS_PROJECT}}.

## License and credits

{{SPDX_ID}}. See [LICENSE](LICENSE), [NOTICE](NOTICE), and [asset attribution](ATTRIBUTION.md).
