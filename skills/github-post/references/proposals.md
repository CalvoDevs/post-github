# Optional publication work

These are proposals, not steps to execute automatically. Sources: [research decisions](https://github.com/RamonsDka/post-github/blob/main/docs/research/decisions.md), [tools survey](https://github.com/RamonsDka/post-github/blob/main/docs/research/tools-survey.md), [SoundCraft releases](https://github.com/storytold/soundcraft/releases) and the [ramonsdev sample](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#diagrams-and-docs). Cost and adoption thresholds below are editorial judgments, not measurements.

| Proposal | Benefit | Cost | Adopt when |
| --- | --- | --- | --- |
| Social preview | Shared URLs have a recognizable thumbnail. | Design, export, upload and inspect the crop. | The public repository will be shared. Use 1280×640 and keep it under 1 MB. |
| Topics and About | Searchers see the job and platform without opening the README. | Keep About synchronized with the bold tagline; prune stale topics. | The project has a stable name and a supported task worth searching for. |
| GitHub Releases with notes | Readers find a versioned download and know what changed. | Tag, attach artifacts and checksums, document upgrade or rollback when relevant. | Users install builds outside the checkout. Start with one supported release channel. |
| `CHANGELOG.md` | Upgrade history remains accessible from the version badge. | Update it with each tag; avoid maintaining two divergent histories. | Users need to compare versions over several releases. |
| `CONTRIBUTING.md` / `SECURITY.md` | Contributors can reproduce checks; reporters know the private reporting route. | Maintain real commands and a monitored contact; never promise conditions you cannot meet. | You accept outside changes or need to handle confidential reports. |
| VHS demo GIF | Motion can explain a transition that a still cannot. | Maintain a tape and fixture; dependency and image-weight costs. | The order or timing of a short interaction matters. Link a transcript or still. |
| Dark/light `<picture>` for every exported diagram | Both GitHub themes get legible labels. | Keep two outputs in sync and inspect both. | The README relies on standalone diagrams; keep native Mermaid if it meets the need without assets. |
| Docs site later | Adds navigation and search to a large guide collection. | Hosting, links, versions and deployment become another maintenance job. | Flat guides have become hard to navigate and somebody owns updates. |
| Issue templates | Reports arrive with the version, reproduction steps and expected result. | Extra fields can deter reports; ask only for actionable data. | Maintainers repeatedly request the same missing information. |

Start a release note with copyable fields (adapt SoundCraft's split between builds, notes and checksums):

```md
## Changes

- [Reader-visible change and affected workflow]

## Downloads and verification

[Platform/architecture]: [asset]. Verify it against `SHA256SUMS.txt` for this tag.

## Known limits

[Untested platforms or prerequisites]
```

For an issue form, request version, OS, exact command, expected/actual output and sanitized logs. Do link to the reporting instructions for sensitive issues; don't ask people to post credentials or private data. Treat a new site, new repository setting, release or upload as a proposal until the owner authorizes it.
