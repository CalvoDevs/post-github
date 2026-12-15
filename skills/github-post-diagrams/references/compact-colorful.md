# Compact, colorful Archify SVGs

## Choose the figure worth embedding

Keep at most one architecture, one workflow, and one ERD in the README. Let each answer a different question: “What runs where?”, “Where does this process branch or stop?”, or “What can reference what?” Skip a kind when there is no question or a sentence or table answers it more clearly. If a Mermaid flow already answers the workflow question, reuse it or replace it; don't add a second workflow. Count the dark/light pair as one figure. Link detailed or alternate views from the caption instead of embedding them.

Budget at most 8 IR nodes (components, steps, or entities) and 3 visual groups in total (workflow lanes plus any phase/group panels, architecture boundaries, or ERD domain bands). Target a rendered `viewBox` at or below 900 × 560 px, an embedded width at or below 720 px, and at most 60,000 bytes per SVG. Scope to the reader's question before changing layout. Don't shrink type, clip the canvas, or omit a gate, relationship, or cardinality the answer depends on.

## Use the built-in palette and shapes

Omit `meta.visual_preset` or set it to `"classic"`. Export dark and light from the same IR. Classic dark gives the navy backdrop; classic light keeps the type hues on a light canvas. Archify chooses rounded cards and their tints and borders from `type` on workflow nodes and architecture components:

| Meaning in a workflow | `type` | Classic dark accent |
| --- | --- | --- |
| Author-facing step | `frontend` | Cyan `#22d3ee` |
| Automated check | `backend` | Green `#34d399` |
| Fix or warning | `messagebus` | Orange `#fb923c` |
| Gate or owner approval | `security` | Pink `#fb7185` |

Keep types literal in architecture: a browser is `frontend`, an API is `backend`, a store is `database` (violet), and an external system can be `external` (slate). Don't label an architecture component a message bus just to make it orange. In a workflow, rename legend entries with `meta.legend.entries.<type>.label` when roles differ from the default software-role wording, or use `meta.legend: { "mode": "hidden" }` if lanes and labels already explain the roles.

Use a short `label` for the bold title and a one-line `sublabel` for the small mono detail. The default corner icon comes from `type`; set `icon` to a supported symbol such as `flag`, `person`, or `decision` to clarify a role. Use short `edges[].label` or `connections[].label` values such as `revise`, `clean`, and `HTTPS`; the renderer styles those labels as pills. In a workflow, use `mainPath` and edge `role` (such as `main`, `error`, `return`, or `branch`) for actual routing semantics.

There is no arbitrary per-node `color`, `tone`, or `kind` field, nor an IR knob for pill shape, title weight, or a custom canvas color. Use the built-in tint closest to the requested role; an icon override does not change the node hue. ERD entities cannot set a card type or an icon: use real domain `tag` values for automatically tinted bands and headers, and let the renderer mark `pk`, `fk`, and `uk`. Architecture and ERD cannot draw numbered workflow lanes. Don't patch the Archify renderer for these effects.

## Fit the canvas without shrinking the text

- **Workflow:** Start at `schema_version: 2`. Order `lanes` and set their labels to `Author`, `Checks`, and `Owner` when those roles apply. Archify adds `01 /` and `02 /`; `"variant": "exception"` makes the external lane dashed and adds `EX /`. Place steps with `lane` and `col` (0–5); omit `width` and `height` first so short cards can fit naturally (width starts at 92 px). Use the fewest occupied columns and omit `meta.viewBox` so the renderer measures the drawing.
- **Architecture:** Start with `layout.mode: "auto"` and omit `meta.viewBox` and per-component `size`. Keep the main path short and group only real ownership, isolation, or deployment boundaries using `boundaries[].wraps` and a supported `kind` (`region` or `security-group`). If real row/column placement is needed, use `layout.mode: "grid"`, `row`/`col`, and measured `layout.gapX`/`gapY`; leave room for the edge labels.
- **ERD:** Use `layout.mode: "grid"` and place related entities in adjacent `row`/`col` cells. Keep every shared `tag` in a filled grid rectangle. Start with automatic table widths and canvas; use `layout.gapX`/`gapY` for measured routing space. When the full model is too large, scope the README to a named part of the schema and link the full model. Keep actual fields and constraints for the tables shown.

Start with the [validated IR examples](archify-ir.md). Inspect the resolved footprint with `node "$archify_dir/bin/archify.mjs" validate <kind> <source.json> --layout-json`. The [export wrapper](archify.md#preview-export-and-embed), `diagram.py`, warns on stderr when architecture, workflow, or ERD exceeds 8 source nodes or either SVG exceeds the viewBox or byte budget. Warnings leave both SVGs intact and do not change a successful exit status. Check the number of figures and groups yourself. Open both themes at the [README embed size](embedding.md) and verify that labels, arrows, and card roles still read at mobile width.

The pinned exporter embeds JetBrains Mono font subsets even for short English diagrams. The compact reference workflow in this repository is 843 × 528 but its raw dark SVG is about 192 KB, with about 150 KB in the main style block. The 60 KB target is a warning: smaller IR alone won't get the stock SVG below it. If a byte warning remains after simplifying the figure, report the actual size and font overhead. If the cap must be met, link the SVG from docs instead of embedding the over-budget export.
