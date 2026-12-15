# Capability preflight

Inventory what this session can call before drafting, editing, or checking the README. Inspect the host's enabled tools for web search/fetch, image generation, browser/screenshots, and GitHub access. Treat a tool as unavailable if the host denies it; a listed connector does not mean an account is authorized. Check only names and exposed capabilities; don't open credential stores, start login flows or run remote probes.

With a shell, check local CLI presence without running the tools:

```sh
for tool in curl obscura playwright shot-scraper chromium google-chrome google-chrome-stable flatpak freeze vhs oxipng mmdc lychee markdownlint-cli2 gh; do
  if command -v "$tool" >/dev/null; then
    printf '%s: on PATH\n' "$tool"
  else
    printf '%s: not found on PATH\n' "$tool"
  fi
done
```

PATH presence is provisional: a browser or browser download may still be missing, a service may need authorization, and package managers may put tools outside PATH. Check approved host configuration and existing user bin directories without inspecting credentials. The shipped `render.py` can also use a configured `POST_GITHUB_CHROME` or a Chrome Flatpak; see `github-post-visuals`. Report what is available, missing or unverified, which gaps affect the requested work, the local alternative, and any permission needed.

## Missing capability → fallback or proposed install

Commands below are proposals, not preflight actions. Say what the command will install, where it writes, what it will contact, or which account it will use. Ask for approval **before** installing, using the network (including lookups, remote link checks and hosted rendering), accessing an account, or sending data to an external service. Continue with local checks if the user declines. Select only the tools the job needs; do not bulk-install them by default.

| Capability | Alternative without it | If approved |
| --- | --- | --- |
| Web search or fetch | Use repo docs and sources supplied by the user. For a known URL, an approved browser or `curl` can fetch without a search connector. Otherwise mark links and asset rights unverified. | Enable the host's approved search/fetch connector. For URL fetch only, install curl if needed (e.g. Debian/Ubuntu: `sudo apt install curl`). Don't substitute fetching for search. |
| Image generation | Use real captures, licensed assets, or a local HTML illustration. | Enable a host-supported image tool or an approved provider; there is no portable install command. Confirm terms, costs and what may leave the machine. |
| Browser or screenshot | Use an existing host browser such as Obscura, a product-native export, a user-provided capture or installed Chrome/Chromium. Without a working renderer, provide the HTML source or use a verified existing image. | [Shot-scraper](https://shot-scraper.datasette.io/): `uv tool install shot-scraper` then `shot-scraper install` for its browser. For a checkout already using Playwright: `npx --no-install playwright install chromium`. Or use the platform's packaged Chromium (e.g. Debian: `sudo apt install chromium`). |
| Terminal still or recording (`freeze`, `vhs`) | Render a sanitized transcript with the HTML screenshot template or use a fenced text block. Keep a transcript instead of motion when it answers the same question. | macOS/Homebrew: `brew install freeze` or `brew install vhs`. The checkout's `install.sh --with-tools` has a pinned Linux freeze download but also installs other tools; ask separately before using that bundle. |
| PNG optimization (`oxipng`) | Crop or resize with an existing local image tool; check legibility and file size. Report when lossless compression was skipped. | `cargo install --locked oxipng`. |
| Mermaid SVG (`mmdc`) | Use a GitHub-native Mermaid fence with a text summary. If no diagram renderer is available, offer the source and don't claim an SVG. | `npm install -g --prefix "$HOME/.local" @mermaid-js/mermaid-cli`; check browser prerequisites. |
| Link check (`lychee`) | Run `readme_lint.py` for local paths and same-file fragments. Record remote status as unverified until approved and actually checked. | `cargo install --locked lychee`. |
| Markdown check (`markdownlint-cli2`) | Use the bundled linter and inspect rendered Markdown locally if possible. The bundled linter does not replace formatting checks. | `npm install -g --prefix "$HOME/.local" markdownlint-cli2`. |
| GitHub CLI (`gh`) | Prepare the README and changes locally. An approved GitHub connector or the user's browser can handle remote actions later. | Use [GitHub CLI's platform instructions](https://github.com/cli/cli#installation), e.g. `brew install gh`. Ask separately before `gh auth login` or using any existing account. |

## Image sourcing order

1. **Real product screenshots first.** Reproduce a task with a safe fixture or public demo; use the native capture tool or an available browser. For a CLI, a real sanitized terminal run counts. Use an existing real capture if you can verify provenance and permission. Report whether the capture was live or fixture-based and what was omitted.
2. **Official assets from the web.** With permission to fetch, use the product or vendor's own source and verify asset license and brand terms. Consult the [resource catalog](resources.md). Link and credit the source; label it as official artwork, not your own capture.
3. **AI-generated image.** With permission before any network or account use, use a generic illustration when it explains the project. Label it as AI-generated in the caption. Never fabricate a product screen, observed result, benchmark or logo endorsement.
4. **Local HTML-rendered cover.** Use the toolkit's cover template and label the result as an illustration (or as rendered recorded output when that is what it contains). If rendering is unavailable, hand over the source and report the missing export.

At every step, inspect full-size pixels, sources, text and metadata for private data. Preserve a usable caption and alt text. A designed cover does not verify a product claim.
