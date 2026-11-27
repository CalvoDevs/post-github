# Draft and verify a GitHub post

Use the Post-GitHub checkout for `templates/` and `scripts/`: the installer copies the skills and their references, not the authoring toolkit. If invoked from an installed skill, locate the checkout first or ask for its path.

From that checkout, run `bash install.sh --dry-run` to see its actions, then `bash install.sh` to copy skills into `~/.agents/skills` and `~/.claude/skills` and install the pinned Archify checkout. Set `SKIP_ARCHIFY=1` for the five Post-GitHub skills alone. Override destinations with `POST_GITHUB_AGENTS_SKILLS_DIR` and `POST_GITHUB_CLAUDE_SKILLS_DIR`. Existing and locally edited skill directories are kept. Start a new host session or use `/skill-registry:refresh` where available.

Optional tools require `bash install.sh --with-tools`. This uses a user npm prefix (`~/.local`), `uv tool install` for shot-scraper, Cargo under `~/.cargo` for lychee and oxipng, and a pinned, checksum-verified freeze tarball on Linux x86_64 or arm64. Add `~/.local/bin` and `~/.cargo/bin` to your shell PATH as needed. Run `shot-scraper install` separately if you need its Playwright browser. Preview removal with `bash uninstall.sh --dry-run`; use the same destination and `XDG_STATE_HOME` overrides with `bash uninstall.sh`. The scripts keep pre-existing files and edited skills; uninstall uses ownership markers and receipts for installed items.

Use `templates/README.craft.md` for an upstream-style tour. SoundCraft is authored by [storytold](https://github.com/storytold/soundcraft), not by the owner of the fork. Use `templates/README.ramonsdev.md` for an own-repo post. Rioplatense voseo is the original register when writing in Spanish; keep English when the brief asks for it. [Agent-Youtube](https://github.com/RamonsDka/agent-youtube) is the accepted English hybrid: craft-style opening, illustrated demo cover, and a small native diagram.

After the header and index, start with what the project does and evidence readers can inspect. Put installation and the first usable example next. Add background, security, API or architecture only where the reader needs them. Craft typically follows with agent/CLI commands, crate or layer tables, measured status, OS downloads with checksums, and credits. For a ramonsdev repo, link install, usage and troubleshooting guides, show what was tested, and link public `odd/` records when the project already publishes them. Keep contributors and acknowledgements before the final License H2, or combine credits there. Use literal section names and link each H2, including License.

Before writing image markup, list each asset with its output path, reproducible source, intended size, alt text and provenance caption. Put source HTML in `docs/assets/src/`; put screenshots under `docs/assets/` or `docs/images/`. Keep brand assets separate under `docs/brand/` and honor their license. Keep wide shots for primary evidence; use pairs of equally legible details rather than shrinking a dense screen into a thumbnail. Keep verified commands and supporting files in the repo.

## Publish checklist

- Open the rendered README on GitHub in light and dark mode and at mobile width. Follow every index link and try the first install/use example in a clean environment.
- Set GitHub About to the exact visible tagline, under 120 characters. Match the package description if one is present. Add topics readers actually search for, such as a platform, language or task the repo supports.
- Upload a 1280×640 PNG or JPG under 1 MB through repository Settings → Social preview. Inspect the crop and text at thumbnail size. A README cover is not a social preview upload.
- Check the last License section, SPDX identifier and links to source, notice and asset licenses. Do not reuse upstream-exclusive marks.
- Open every image at full size. Review pixels, captions, alt text and metadata for private paths, names, secrets or conversations; inspect SVG source and links too. Disclose any blur or redaction and distinguish fixtures, recorded runs and illustrations.
- Run the local, remote-link and Markdown gates. Report genuine findings rather than weakening checks to make a badge green. Ask for permission before publishing.
