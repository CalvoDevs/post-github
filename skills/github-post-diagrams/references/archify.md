# Diagram recipes

Use a screenshot for a visible product feature, a small native Mermaid block for a short GitHub flow, and Archify when a schema, interaction or component map needs more structure or portable static assets. The craft READMEs surveyed use screenshots, layer tables and prose; an ERD is an additional tool, not a craft convention. [Agent-Youtube](https://github.com/RamonsDka/agent-youtube#how-it-works) shows the small Mermaid option.

## Archify installation and IR

`bash install.sh` acquires only the `archify/` skill subtree of `tt-a1i/archify` at `d6b0f71f25a3337ed2fcd09c973cacf67be7baba` in `vendor/archify`. The skill itself is in `vendor/archify/archify`, also exposed as `archify` in the Agents and Claude skill directories. `SKIP_ARCHIFY=1` skips it. Use Node.js 18 or later and a local Chrome/Chromium. No npm install is needed inside this skill. Verify the checkout with `node vendor/archify/archify/bin/archify.mjs doctor`.

Use the schema version specified by the type (for example, the pinned workflow starter uses version 2), the exact `diagram_type`, and `meta.title`. Set `meta.locale` to `en` for English. Use `meta.quality_profile: "showcase"` for publication or `"standard"` for a dense first pass. Set `meta.output` to a sensible output path relative to the working directory when using Archify directly. Read `schemas/<type>.schema.json` and any linked common definitions in the installed skill; don't treat this table as a substitute for validation.

| `diagram_type` | Main IR collections | Installed example in `examples/` |
| --- | --- | --- |
| `architecture` | `components`, `connections`; start with `layout.mode: "auto"` | `web-app.architecture.json` |
| `workflow` | `lanes`, `nodes`, `edges` | `agent-tool-call.workflow.json` |
| `sequence` | `participants`, `messages` | `cache-miss-request.sequence.json` |
| `dataflow` | `stages`, `nodes`, `flows` | `product-analytics.dataflow.json` |
| `lifecycle` | `states`, `transitions` | `deployment-release.lifecycle.json` |
| `erd` | `entities`, `relationships` | `orders.erd.json` |
| `class` | `types`, `relationships` | `payments.class.json` |
| `tree` | `nodes` for single-parent containment | `payment-platform.tree.json` |
| `timeline` | `events`, optional `lanes` | `payment-incident.timeline.json` |
| `waterfall` | `spans` for duration, overlap and nesting | `checkout-request.waterfall.json` |

These are native JSON types, not Mermaid or an automatic Mermaid conversion. Use stable IDs, reference those IDs in edges and views, and cite implementation files for factual claims. Note any omissions in the caption.

## ERD from a real schema

1. Check migrations in order or inspect a disposable schema built from them. Don't infer physical columns from UI labels or models alone. Capture each table's columns, SQL types, declared PKs, unique constraints, FK targets and nullability. Never put row values from a private database in the diagram.
2. Give each entity `id`, `label`, and `attributes`. For grid layout use `layout.mode: "grid"` and zero-based `row` and `col`; keep every shared `tag` in a filled rectangle. In `attributes`, set `name`, SQL `type`, and `key` as `"pk"`, `"uk"`, `"fk"`, or a list of roles such as `["pk", "fk"]`. An FK needs `references: "orders.id"` (entity ID and column name). If the schema has comments or composite constraints that can't be expressed faithfully in column markers, keep them in accompanying source notes instead of inventing JSON fields.
3. Use `relationships` with `id`, `from`, `to`, `fromCardinality` and `toCardinality` (`"one"` or `"many"`). Optionality uses `fromOptional` and `toOptional`; derive it separately for each end. For example, an order can have zero or many payments, while a non-null `payments.order_id` references exactly one order: `from: "payments"`, `to: "orders"`, `fromCardinality: "many"`, `fromOptional: true`, `toCardinality: "one"`. Mark a non-identifying relationship with `identifying: false` if appropriate. Compare the result with the DDL, especially junction tables and nullable unique FKs.
4. Keep source fidelity even when a large schema needs `standard` or smaller views. Check the pinned `examples/orders.erd.json`, `examples/checkout-ledger.erd.json`, and `examples/subscription-billing.erd.json` for field shape, not project facts.

## Preview, export and embed

From the target repo, set `skill_dir` to installed `github-post` (or the checkout root for the scripts) and `archify_dir` to the installed Archify skill root.

```sh
python3 "$skill_dir/scripts/diagram.py" docs/diagrams/src/orders.erd.json \
  docs/diagrams/orders --archify-dir "$archify_dir"
```

This produces `orders-dark.svg` and `orders-light.svg`, using the IR's `diagram_type` and quality. For architecture, workflow, and ERD, the wrapper warns on stderr for more than 8 source nodes or any SVG over 900 × 560 viewBox units or 60,000 bytes. A budget warning still exports both files and exits 0. See the [compact, colorful rules](compact-colorful.md) for repairs and the font overhead caveat. Use `--archify-dir` with another pinned checkout. The manual equivalent uses a local browser and preview in a scratch directory; wait for verified HTML, then stop preview with Ctrl-C before exporting:

```sh
archify="$archify_dir"
chrome=$(command -v chromium || command -v google-chrome || printf '%s\n' \
  "$HOME/.local/share/flatpak/app/com.google.Chrome/current/active/files/extra/chrome")
export ARCHIFY_CHROME="$chrome"
# Only when using the direct Flatpak binary, for trusted local files:
# export ARCHIFY_CHROME_NO_SANDBOX=1
node "$archify/bin/archify.mjs" preview erd x.erd.json out.html --quality showcase --no-open
node "$archify/bin/export-svg.mjs" out.html orders-dark.svg dark
node "$archify/bin/export-svg.mjs" out.html orders-light.svg light
```

The probed direct Flatpak binary needed `ARCHIFY_CHROME_NO_SANDBOX=1`. The shell's Flatpak `$CHROME_PATH` wrapper failed with `ERR_FILE_NOT_FOUND` on temporary HTML. Prefer `chromium` or `google-chrome` on PATH. The Python wrapper also honors `POST_GITHUB_CHROME` first and tries a Flatpak wrapper with `--filesystem` only as a last resort. If no browser works, report the error; don't substitute a screenshot and call it an SVG export. The upstream exporter needs a fresh output path. Use `archify finalize` when delivering checked standalone HTML and provenance receipts.

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/orders-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/diagrams/orders-light.svg">
    <img src="docs/diagrams/orders-light.svg" width="592" alt="Orders and payments tables; each payment references one order, while an order allows zero or more payments.">
  </picture>
  <br>
  <sub>Orders and payment references from the project migrations; no row values are shown.</sub>
</p>
```

## Mermaid alternatives

Use a native `mermaid` fence for a short `flowchart LR` readers can follow without zooming. Check GitHub's supported version with an `info` diagram and render the actual README. For docs or offline readers who need a static asset, keep `input.mmd` and render locally after installing mermaid-cli:

```sh
mmdc -i input.mmd -o diagram-dark.svg -t dark -b transparent
mmdc -i input.mmd -o diagram-light.svg -t default -b transparent
```

Open both SVGs at README width and on both backgrounds, and verify labels and arrows against the source.
