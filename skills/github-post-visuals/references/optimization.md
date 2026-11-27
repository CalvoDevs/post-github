# Asset optimization

Sources: [tool survey: asset optimization](https://github.com/RamonsDka/post-github/blob/main/docs/research/tools-survey.md#asset-optimization), [style catalog: visual assets](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#visual-assets) and [GitHub social preview requirements](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview). Check the exported image, not only the bytes saved.

| Asset | Working budget | What to do above it |
| --- | --- | --- |
| Social preview | GitHub requirement: under 1 MB; 1280×640 recommended, 640×320 minimum. | Remove detail or export as PNG/JPG and recheck the crop. |
| PNG README cover or screenshot | Proposed 600 KB per image, based on SoundCraft's observed 457–575 KB screenshots. | Crop irrelevant panels before reducing resolution. Link the full view if a wider view is necessary. |
| Diagram SVG | Proposed 250 KB per theme, informed by the 212 KB ERD probe, not a limit. | Check embedded fonts and repeated nodes; simplify the diagram instead of losing labels. |
| Demo GIF | Proposed 1 MB, checked alongside total README image weight. | Cut idle frames, narrow the viewport or link the larger demo alongside a still. |

Keep the source. Run PNG optimization after final export with the documented oxipng settings. Work on copies for optional SVG and GIF compression, inspect visually, then replace the intended README asset. Pre-create output directories.

```sh
oxipng -o 4 --strip safe --alpha docs/assets/cover.png
svgo -i docs/diagrams/flow-light.svg -o /tmp/flow-light.optimized.svg
gifsicle -O3 docs/assets/demo.gif -o /tmp/demo.optimized.gif
wc -c docs/assets/cover.png /tmp/flow-light.optimized.svg /tmp/demo.optimized.gif
```

- For SVG optimization, verify the `viewBox`, IDs used by references, labels, colors and fonts in both themes. If a preset changes behavior, keep the original rather than applying it blindly. SVGO was optional and not compared in the survey.
- GIF `--lossy` is an optional next step, not the starting point. Check small text, cursor trails, delay and loop after any conversion.
- PNG `--strip safe` is not a privacy control. Do review exported pixels and metadata; don't assume an optimized image cannot contain private data. See [privacy checklist](privacy-checklist.md).
