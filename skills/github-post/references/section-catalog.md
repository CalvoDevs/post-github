# README section catalog

Use these examples to fill or extend the [structure blueprint](structure-blueprint.md). Adapt heading levels to the target README; for existing copy, preserve order unless a specific finding justifies a change. Link the first use example to Installation, index each H2, and place License last. Sources: [style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md), [SoundCraft](https://github.com/storytold/soundcraft) and [Agent-Youtube](https://github.com/RamonsDka/agent-youtube). Replace bracketed slots; quoted lines are examples, not facts about your project.

## What it does

Follow What it is with the input, action and output; follow with evidence (see the header skill's screenshot table).

```md
## What it does

Give [tool] [input]. It [action] and returns [output].
[See a full-size example](docs/assets/example.png).
```

[Agent-Youtube](https://github.com/RamonsDka/agent-youtube#what-it-does): “Give the agent an idea, a draft, or a recording.” It then names three concrete outputs. Do name the inputs; don't open with “a powerful platform.”

## Feature tour

Use as an H3 when images cannot show the controls or output formats. Group by tasks; lead each bullet with the action.

```md
### Feature tour

- **[Action]:** [Control] produces [result and format].
- **[Action]:** [Limit or prerequisite]. See the [guide](docs/usage.md).
```

[SoundCraft](https://github.com/storytold/soundcraft#feature-tour): “**Bounce:** mix or stems to WAV, AIFF or FLAC”. Do name the formats; don't say “flexible exports.”

## For agents and scripts

Use when the repository has a supported CLI, MCP server or control protocol. Run the examples from a clean state; identify demo data and side effects.

````md
## For agents and scripts

```sh
claude mcp add APP -- CLI mcp
# Replace this with a verified read-only smoke check.
CLI --help
```

See the [CLI](docs/cli.md), [MCP](docs/mcp.md) and [control protocol](docs/control-protocol.md).
````

[SoundCraft](https://github.com/storytold/soundcraft#for-agents-and-scripts): `claude mcp add soundcraft -- soundcraft-cli mcp --demo`. Do give the demo flag and what can be inspected; don't imply a CLI command was exercised because MCP registered.

## How it's built

Use when contributors need module ownership or a dependency direction. Summarize modules, then link deeper architecture, contribution and release notes where present.

```md
## How it's built

| Module | What it owns |
| --- | --- |
| `[module]` | [Responsibility and dependency boundary] |

[Contributor rules](AGENTS.md) · [Release process](docs/releasing.md)
```

[SoundCraft](https://github.com/storytold/soundcraft#how-its-built): “`soundcraft-mix` | The mix engine (realtime and offline share it)”. Do name what is shared; don't paste a directory tree instead of explaining ownership.

## Status and roadmap

Use when coverage is incomplete or a maturity label affects adoption. Give a measured denominator and source, then distinguish estimates and missing work.

```md
## Status and roadmap

[Stage]. [N] of [total] [items] pass [method] at [version/date].
[Gap] is not supported. See the [measurement](docs/parity-checklist.md)
and [roadmap](ROADMAP.md).
```

[SoundCraft](https://github.com/storytold/soundcraft#status-and-roadmap): “94 % of the incumbent's menu items (measured)” is separate from its estimate of readiness for real work. Do keep the unit; don't promote a menu count to feature parity.

## Downloads

Use when shipping multiple platform builds. Repeat the H3 only for OSes or channels actually shipped; label architecture, file format and stable/nightly status. Give the release's checksum file and verification method appropriate to each OS.

```md
## Downloads

See the [release assets]([release-url]) and `SHA256SUMS.txt` for that tag.

### Linux

| Architecture | File |
| --- | --- |
| x86_64 | `[exact-file]` |

From the download directory on Linux: `sha256sum --ignore-missing --check SHA256SUMS.txt`.
Confirm the intended file says `OK` before installing.
```

[SoundCraft](https://github.com/storytold/soundcraft#downloads): `soundcraft-<ver>-macos-universal.dmg` is listed as “Signed and notarized.” Do specify what is signed; don't extrapolate to every OS. Keep troubleshooting tied to an observed failure; SoundCraft documents `WGPU_BACKEND` beside the Windows builds.

## Family or related apps

Use when a sibling project solves a different, adjacent job. Give each tool a distinct role. Add an icon only if licensed; use empty alt when the name is adjacent.

```md
## Related apps

| App | What it's for | Code |
| --- | --- | --- |
| **[App]** | [Task it handles] | [Repository]([url]) |
```

[SoundCraft's family table](https://github.com/storytold/soundcraft#the-crafting-apps): “**VectorCraft** | Vector illustration”. Do explain why it belongs; don't fill rows with unrelated forks.

## Guides

Use when readers arrive with different tasks and the index only gives headings. Give each question a guide that answers it. The sampled CalvoDev guide format is “Quiero… | Leé” ([style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#body-patterns)).

```md
## Guides

| I want to... | Read |
| --- | --- |
| Install from a clean home | [Installation](docs/install.md) |
| Diagnose a failed run | [Troubleshooting](docs/troubleshooting.md) |
```

[Agent-Youtube's real guide link](https://github.com/RamonsDka/agent-youtube#methodology): “[How Agent-Youtube was built and verified](https://github.com/RamonsDka/agent-youtube/blob/main/docs/methodology.md)”. Do use task verbs; don't make a second list of filenames.

## Tested receipt

Use to state exactly what supports the claims; the CalvoDev register puts an Important alert near the hero. When the procedure needs more space, add a Testing H2 and link to it from the receipt.

```md
> [!IMPORTANT]
> **What:** [command, fixture or real run, and result].
> **Where:** [OS, tool versions, permissions or test scope].
> **When:** [date and tag/commit].
> **Not tested:** [explicit omissions].
```

[Agent-Youtube](https://github.com/RamonsDka/agent-youtube): “No authenticated channel operations were tested.” Its [Testing section](https://github.com/RamonsDka/agent-youtube#testing) identifies a temporary home and skipped npm step. Do report both; don't imply a temporary-home test validates a real installation.

## Credits

Use in Acknowledgements before License. In an existing README, a combined final License and credits section can stay if it is accurate. Name upstream, contribution, license and revision where known.

```md
## Credits

- [Upstream]([source-url]), [SPDX ID], pinned to [revision]([revision-url]); used for [purpose].
```

[Agent-Youtube](https://github.com/RamonsDka/agent-youtube#credits): “Jake Schincariol's youtube-agent-skill, MIT” followed by its pin. Do distinguish fork authorship and your changes; don't claim borrowed work as original.

## License

Use as the final H2. Link the actual repository terms and any paths with separate notices or artwork restrictions.

```md
## License

[SPDX ID] ([license text](LICENSE)). See [notices](NOTICE) for separately licensed material.
```

[SoundCraft](https://github.com/storytold/soundcraft#license-and-credits): “SoundCraft is dual-licensed under MIT or Apache-2.0, at your option.” Its brand paragraph states separate terms. Do keep brand terms distinct; don't assume an open-source code license grants trademark rights.
