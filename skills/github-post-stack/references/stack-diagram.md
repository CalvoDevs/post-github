# Stack diagram recipe

## Resolve the pinned upstream

The installer checkout belongs at `<post-github-root>/vendor/stack-diagram`, with the `skills/stack-diagram/` subtree from [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram) at `7165b892bfabc6541da626d64e2821d6e007f971`. Run the scripts there; the wrapper does not ship a copy or register the upstream skill separately. Set `SKIP_STACK_DIAGRAM=1` to install the wrapper without fetching the checkout. Set `skill_dir` to the absolute directory of this skill. Resolve the vendor path from the installer marker (which holds the Post-GitHub root) or from the in-repo skill path. Do not resolve it relative to the repo whose README you are editing.

```sh
if [ -f "$skill_dir/.post-github-owned" ]; then
  IFS= read -r post_github_root < "$skill_dir/.post-github-owned"
else
  post_github_root=$(cd "$skill_dir/../.." && pwd)
fi
stack_checkout="$post_github_root/vendor/stack-diagram"
stack_dir="$stack_checkout/skills/stack-diagram"
git -C "$stack_checkout" rev-parse HEAD
```

Verify the commit above and check for `fetch_icons.py`, `build.py` and `render_png.py` under `$stack_dir/scripts/`. If the vendor checkout is missing, use an existing checkout at the exact commit (set `stack_checkout` to its path, then derive `stack_dir` again), or ask to provision it. Do not substitute the latest revision.

## Preflight

- Check for Python 3.9 or later (`python3 --version`) and network access to the required icon sources. A timeout or blocked network does not mean a logo is missing.
- Check `python3 -c 'from playwright.sync_api import sync_playwright'`. If the import fails, ask to install Playwright in the chosen Python environment (`python3 -m pip install playwright`) before using the pinned renderer. It also needs Playwright-managed Chromium; ask before running `python3 -m playwright install chromium` or installing missing system dependencies. Confirm with a successful launch and screenshot.
- Check `command -v oxipng`. Ask before installing it; do not report an unoptimized PNG as ready.
- A local Chrome or Chromium executable at `CHROME_PATH` can work through the Post-GitHub toolkit's headless Chrome renderer (see below). The pinned upstream renderer does **not** read `CHROME_PATH` and still needs Playwright and its browser.

## Resolve icons and record provenance

Use a fresh icon working directory for each diagram. For normal brands the bare-slug chain is **svgl → devicon → gilbarbara/logos**. For vendor-specific or community resources check the applicable pack. After a miss, check alternate slugs and the project's official site or repo for a logo. For unbranded roles, use a matching pictogram from `assets/generic/` (user, browser, device, internet, server) or `name:lucide/<icon>`. Don't pass a generic pictogram off as a brand mark.

```sh
python3 "$stack_dir/scripts/fetch_icons.py" "$icons" nextjs 'auth:better-auth' 'run:gcp/cloud-run'
```

Use `name`, `name:slug`, or `name=URL` for an official file found directly. The name becomes the filename stem and must match `[A-Za-z0-9_-]+`. See the upstream skill for pack slugs: `aws/`, `gcp/`, `azure/`, `k8s/`, `cncf/`, `databricks/`, `tencent/` and `aliyun/`. Several pack prefixes bypass the bare-slug chain; known CNCF names can try CNCF first. The fetcher writes `manifest.json` and exits nonzero on a miss even when other icons succeeded. Resolve every miss and verify each icon matches its node. For white marks use a dark tile; for group labels use the supplied dark variant or a white-backed tile if the logo disappears on dark backgrounds. Never recolor or redraw brand artwork.

Generate a monochrome tile for a named technology with no official logo or for an unbranded role with no matching pictogram. Use a brand or role color that contrasts with the tile background. Save the SVG beside the draft (here, in its adjacent `icons/` folder). The stdlib-only CLI takes a name, a quoted `#RRGGBB` color, and a new `.svg` path in an existing directory. It uses up to two word initials and does not overwrite an existing icon. Exit 0 writes the SVG without printing; exit 2 is invalid usage, exit 1 is an output error.

```sh
python3 "$skill_dir/scripts/fallback_icon.py" 'Job Queue' '#3268AC' docs/diagrams/src/icons/job-queue.svg
```

Use `%%ICON_job-queue%%` in the draft. If `$icons` points to scratch space, copy the generated SVG there for the build. The fetcher's manifest covers fetched icons only. Credit the sources actually used, including `generic` and `generated` where applicable. For example, put `icons: svgl / generic / generated · made with stack-diagram` in the footer, retaining the upstream link in HTML. Keep the per-node source or fetch spec with the draft for rebuilds.

## Lay out and render a small diagram

1. Copy `$stack_dir/assets/template.html` to the diagram source (for example, `docs/diagrams/src/stack.html`). Replace the sample content with verified nodes (max 8), roles and links. Use a short breadcrumb, a title and a one-line description. Keep the grid-paper canvas, rounded tiles, vendor groups where they clarify ownership, and a compact legend for the arrow types used. Use blue labeled arrows for the main flow and neutral arrows for secondary links. A slim window-chrome strip can frame the view if it fits without crowding the map.
2. Read `$stack_dir/references/geometry.md`. Fit the canvas around the node boxes and groups rather than leaving the sample 1000×540 dimensions. Keep the CSS dimensions of `.canvas` and `svg.edges` in sync with the edge SVG's `viewBox`. Route vertical and elbow arrows around the full tile-and-label box. Remove secondary detail or add a row rather than shrinking text to squeeze in nodes.
3. Build standalone HTML from the draft. Set `built` to an HTML path in scratch space. Render with `--selector .page` to include the title, legend and footer; the pinned default `.canvas` omits them. Do not use `--single` for the README pair. Start with `--scale 2` for sharp text.

```sh
python3 "$stack_dir/scripts/build.py" docs/diagrams/src/stack.html "$icons" "$built" --fonts "$stack_dir/assets/fonts"
python3 "$stack_dir/scripts/render_png.py" "$built" docs/diagrams/stack.png --selector .page --scale 2
oxipng -o 4 docs/diagrams/stack.png docs/diagrams/stack-dark.png
wc -c docs/diagrams/stack.png docs/diagrams/stack-dark.png
```

For the `CHROME_PATH` route, set `toolkit` to the installed `github-post` directory (or the Post-GitHub checkout root for its scripts). Prepare a light and a dark copy of the built HTML in scratch space: leave the light `<html lang="en">` unchanged and set `data-theme="dark"` on the dark `<html>`. Run the following for each copy. Set `page_size` to the measured page size as `WIDTHxHEIGHT`, including body padding. This captures the viewport, not a selector. Verify it fits both themes without clipping or empty margins before optimizing and measuring the pair as above. If the browser can't launch or open local files, report the failure and use the approved Playwright setup instead.

```sh
POST_GITHUB_CHROME="$CHROME_PATH" python3 "$toolkit/scripts/render.py" "$theme_html" "$theme_png" --size "$page_size"
```

Require **at most 250,000 bytes per PNG** after optimization. If either file is larger, reduce render scale or simplify the layout, then render, optimize and measure again. Open both final PNGs at the actual embed width. Check that names and roles are readable, arrows avoid text, and logos, legend and footer show up on both themes. Edit the draft rather than the inlined HTML if you need to make changes.

## GitHub embed and attribution

Use local PNGs with a literal alt description and a width of at most 720 px. Use a smaller width for a narrower diagram rather than upscaling it.

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/stack-dark.png">
  <img src="docs/diagrams/stack.png" width="640" alt="The web app calls the API, which enqueues background jobs.">
</picture>
```

Keep the upstream MIT notice (copyright 2026 caru-ini) from `$stack_dir/LICENSE` when distributing the template or substantial parts of it. The embedded Geist and JetBrains Mono fonts use SIL OFL 1.1; keep the notices from `$stack_dir/assets/fonts/OFL-*.txt` when distributing the built HTML. Brand logos are trademarks of their owners and are not covered by the wrapper's or upstream's MIT license. Follow each icon source's terms; use scratch space for downloaded packs and loose assets that cannot be redistributed. This skill creates local README assets; it does not submit anything to the upstream gallery.
