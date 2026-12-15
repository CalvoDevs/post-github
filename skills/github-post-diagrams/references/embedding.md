# Embed static diagrams

Use the same source for both exports. The [tools survey](https://github.com/RamonsDka/post-github/blob/main/docs/research/tools-survey.md#archify-json-to-html-to-svg) records the static-export decision and the [pinned Archify skill](https://github.com/tt-a1i/archify/blob/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify/SKILL.md#delivery) calls for readable SVG at the intended width. Dark/light `<picture>` follows the [SoundCraft logo](https://github.com/storytold/soundcraft) and the [Agent-Youtube logo](https://github.com/RamonsDka/agent-youtube); the storage convention here is proposed for diagrams.

```text
docs/diagrams/
  src/orders.erd.json
  orders-dark.svg
  orders-light.svg
```

Keep IR or `.mmd` plus regeneration notes under `docs/diagrams/src/`. Render light and dark from identical input; preserve the SVG `viewBox` so it scales proportionally. From the project root with the two skill locations resolved:

```sh
python3 "$skill_dir/scripts/diagram.py" docs/diagrams/src/orders.erd.json \
  docs/diagrams/orders --archify-dir "$archify_dir"
```

Set `skill_dir` to installed `github-post`, not `github-post-diagrams`. Set `archify_dir` to the installed `archify` sibling (or the pinned checkout's actual skill folder). In the checkout, `skill_dir` may be the Post-GitHub root for the Python scripts.

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/orders-dark.svg">
    <img src="docs/diagrams/orders-light.svg" width="592" alt="Each payment references one order; an order can have zero or more payments.">
  </picture>
  <br>
  <sub>Illustrative order/payment schema; only identifiers and references are shown. <a href="docs/diagrams/src/orders.erd.json">Source JSON</a>.</sub>
</p>
```

For a README diagram, set the `<img>` width to the smaller of its rendered width and 720 px. Keep one figure per kind as described in the [compact diagram rules](compact-colorful.md). At mobile width, follow the arrows and read the smallest labels. If the main takeaway requires zooming, narrow the scope or add a concise text equivalent. Link the detailed export instead of embedding a second figure of that kind. Use literal fallback alt and a caption that distinguishes verified code/schema from an illustration, lists omitted branches or fields, and links to the source where useful. Don't use a dark-only asset with low-contrast labels on GitHub light mode; open the actual README in both themes and check the fallback and both raw SVGs.