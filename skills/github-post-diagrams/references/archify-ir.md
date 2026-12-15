# Archify JSON IR starters

These intentionally small examples use the pinned [Archify schemas](https://github.com/tt-a1i/archify/tree/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify/schemas) and [examples](https://github.com/tt-a1i/archify/tree/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify/examples). They are teaching fixtures, not descriptions of a deployed system. Copy the complete JSON linked below; the extracts explain the fields. Keep comments in Markdown, not JSON.

```sh
# From the Post-GitHub checkout; set ARCHIFY_DIR to the pinned Archify skill root.
examples=skills/github-post-diagrams/assets/examples
for kind in erd architecture sequence workflow; do
  node "$ARCHIFY_DIR/bin/archify.mjs" validate "$kind" "$examples/minimal.$kind.json" --json || break
done
```

A successful validator receipt says `ok: true`. The examples use `standard` for short, structural IR. Use the [compact, colorful rules](compact-colorful.md) for the README; the sequence starter is for linked docs. Validation checks the SVG structure and composition, but does not prove browser export or visual review; use [export and browser instructions](archify.md) before publishing. Use a portable relative `meta.output` such as `orders.html` in the working directory. Give each node and connection a stable ID.

## ERD · orders and payments

Copy [minimal.erd.json](../assets/examples/minimal.erd.json). Derived from `erd.schema.json` and the orders example. `row` and `col` place table boxes; `tag` gives the two domains distinct renderer accents. `references` names both a target entity ID and a column. The foreign key targets `orders.id` and isn't part of the payment key (`identifying: false`). The `from` side in this example has zero or more payments; the `to` side is exactly one order.

```json
{"name":"order_id","type":"bigint","key":"fk","references":"orders.id"}
```

Do derive `fromOptional` and `toOptional` from DDL and stated business constraints. Don't infer that orders must have payments because the payment column is non-null.

## Architecture · app and storage

Copy [minimal.architecture.json](../assets/examples/minimal.architecture.json). Derived from `architecture.schema.json`, `web-app.architecture.json` and the upstream auto-layout instructions. Components are responsibilities; edges are interactions named in the direction they occur.

```json
{"id":"query","from":"app","to":"store","label":"SQL"}
```

Do start with `layout.mode: "auto"` and named flows. Don't add grid coordinates to auto layout or add an undocumented boundary for visual balance.

## Sequence · fetch a report

Copy [minimal.sequence.json](../assets/examples/minimal.sequence.json). Derived from `sequence.schema.json` and `cache-miss-request.sequence.json`. The participants are columns; `y` sets order down the diagram, not elapsed time. `variant: "return"` makes the response visually distinct.

```json
{"id":"response","from":"api","to":"client","y":220,"label":"200 JSON","variant":"return"}
```

Do show the return when the output matters. Don't label an illustration's `y` coordinates as measured milliseconds.

## Workflow · draft approval

Copy [minimal.workflow.json](../assets/examples/minimal.workflow.json). Derived from `workflow.schema.json` and `agent-tool-call.workflow.json`. This uses schema version 2, not the version 1 of the three samples above. The lane names the responsible role, `col` positions each step, and `mainPath` lists the emphasized route. `type` gives the author, checks, fixes, and gate distinct hues. The owner uses an exception lane, and the branch has an actual edge for “No approval”.

```json
{"id":"decline","from":"gate","to":"hold","label":"No approval","role":"branch"}
```

Do show what happens without approval as well as with approval. Don't draw the sole path through `Publish` if the gate can stop it.