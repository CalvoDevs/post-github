# Image privacy checklist

Follow the sample in [gentle-supervisores' screenshot docs](https://github.com/RamonsDka/gentle-supervisores/blob/main/docs/screenshots.md): fake data, open the rendered PNG, label fixture versus real, verify every link. The [style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#how-screenshots-were-produced) also records ramonsdev blur disclosures.

- **Before capture:** Start in a fake profile or demo workspace. Use invented fixture records, a clean prompt and no account session. Close unrelated tabs and windows; hide notifications. For terminal captures check the prompt, working directory, stdout and stderr. Prefer a new capture if a secret appears; metadata stripping or blur doesn't make a leaked secret safe.
- **Review pixels:** Open the entire output at full size. Check title bar, tabs, address bar, panel edges, miniatures, prompts, badge URLs and frames of any animation. Look for home directories, usernames, credentials, account IDs, internal hosts, QR codes, conversations and filenames.
- **Review sources:** Sanitizing the PNG is insufficient if the source HTML, cast, tape, JSON IR or raw export contains the data. Check SVG `<title>`, `<desc>`, comments, links and embedded resources. Inspect metadata and linked full-size versions separately.
- **Review text:** Alt text describes evidence without reproducing anything redacted. Label the workflow accurately: fixture, illustrated cover, transcript recreated from a recorded run or actual capture. Report the kind of data redacted, not its value.
- **Recheck derivatives:** Inspect after crop, conversion and optimization; re-open the file in both GitHub themes and follow every image and source link. If anything private remains, do not publish.

Use this receipt next to the image in the authoring notes:

```text
Asset: docs/assets/[name].png
Source: docs/assets/src/[name].htm
Provenance: component fixture / rendered recorded output / real capture / illustration
Reviewed: full pixels, source, metadata, links, alt and caption
Redactions: none / [category removed]
Excluded actions: [scope]
```

Do follow gentle-supervisores' `DEMOSTRACIÓN · SIN PROVEEDOR` label with a clear caption. Don't blur the prompt in a PNG and publish an original cast from the same session.
