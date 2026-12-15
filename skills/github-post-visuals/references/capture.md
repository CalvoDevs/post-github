# Capture recipes

The [Agent-Youtube sources](https://github.com/RamonsDka/agent-youtube/tree/main/docs/assets/src) show the accepted cover and terminal treatment. Its cover uses a dark radial background, a thin header rule, large type and ordered cards with one accent. Its terminal pages keep the captured text in `<pre>` with a title and scope line. Use `assets/templates/` inside installed `github-post` (or `templates/` in the checkout) and substitute `{{PLACEHOLDERS}}`, escaping HTML in inserted text. Do not pass live credentials to a capture command.

For every register, start with a real product capture when possible. Use the core `github-post` preflight for sourcing order, browser alternatives and permission before network, installs or account use.

## Local HTML

Set `skill_dir` to the installed `github-post` directory or the checkout root. From the target repository, edit the source files in `docs/assets/src/`, then render with:

```sh
python3 "$skill_dir/scripts/render.py" docs/assets/src/cover.htm docs/assets/cover.png --size 1600x800
python3 "$skill_dir/scripts/render.py" docs/assets/src/social-preview.htm docs/assets/social-preview.png --size 1280x640
python3 "$skill_dir/scripts/render.py" docs/assets/src/screenshot.htm docs/assets/screenshot.png --size 1200x800
```

The wrapper tries `POST_GITHUB_CHROME`, `chromium`, `google-chrome`, the Linux user Flatpak binary, then `flatpak run` with source and scratch directories shared. The raw command for a local file without spaces is:

```sh
profile=$(mktemp -d)
chromium --headless --disable-gpu --user-data-dir="$profile" \
  --screenshot="$PWD/docs/assets/screenshot.png" --window-size=1200,800 \
  "file://$PWD/docs/assets/src/screenshot.htm"
```

Use `--window-size=1600,800` or `--window-size=1280,640` for the other two templates. Clean up the temporary profile afterwards or let the wrapper manage it. On Linux, the fallback form is `flatpak run --filesystem="$PWD/docs/assets" --filesystem="$profile" com.google.Chrome` followed by the browser flags. Prefer a working native browser over the fallback. The wrapper uses `--no-sandbox` for the direct Flatpak binary, the Flatpak fallback and root execution; only render trusted local HTML in those modes.

## Terminal and web

Use a plain, already sanitized transcript for freeze, or capture a known-safe command:

```sh
freeze docs/assets/src/demo.txt --window --theme github-dark -o docs/assets/terminal.png
freeze --execute 'git --version' --window -o docs/assets/tool-version.png
shot-scraper 'http://127.0.0.1:8000/demo' --width 1200 --height 800 -o docs/assets/web.png
```

If shot-scraper needs its browser, propose `shot-scraper install` and wait for approval before any downloads. For a web fixture, wait for fonts and content rather than taking the first frame. Set viewport and theme, disable animations for stills, and capture the same state after schema/fixture changes. If the app exposes a screenshot command, prefer that for product evidence; use a demo project rather than an account with private content. Inspect the actual PNG dimensions and crop before use.

Pair feature screenshots in a two-column table, with the description underneath each image or a caption row. Link narrower crops to the full-size asset. Write alt text long enough to describe concrete panels, values and visible labels (often 30–70 words for a dense capture), without copying the caption. Use `alt=""` for redundant decoration, such as a family-table icon immediately beside its app name.

State how the result was produced in one short caption: fixture or real run, recorded output rendered in HTML, illustrated cover, source of footage, or what was blurred. A polished simulation is not proof of live execution.

## Privacy and optimization

1. Seed fake data before capturing; remove chats, usernames, personal paths, keys, URLs with credentials and identifiers. Prefer re-capture over blur for secrets.
2. Open the complete output at full size, including corners, status bars, browser tabs and notifications. Inspect source HTML, SVG text, metadata and alt/caption text as well. For anything intentionally blurred, disclose what was obscured.
3. Run `oxipng -o 4 --strip safe --alpha docs/assets/cover.png docs/assets/social-preview.png` and repeat on each intended PNG. Verify the final social asset is under 1 MB. Metadata stripping is not a privacy audit.
4. Confirm published links resolve, screenshots still read at their rendered width, and evidence claims match the actual run.
