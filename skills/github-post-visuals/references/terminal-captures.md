# Terminal capture recipes

Sources: [capture techniques in the style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#how-screenshots-were-produced), [tools survey](https://github.com/RamonsDka/post-github/blob/main/docs/research/tools-survey.md#terminal-capture), [Agent-Youtube terminal sources](https://github.com/RamonsDka/agent-youtube/tree/main/docs/assets/src) and [gentle-supervisores screenshot notes](https://github.com/RamonsDka/gentle-supervisores/blob/main/docs/screenshots.md). Commands are recipes, not claims that each optional tool is installed. Use the [privacy checklist](privacy-checklist.md) before capture.

## Freeze for a still

Keep the sanitized text or ANSI transcript and replay it instead of capturing an active prompt. Use `--execute` only for a known-safe command; it actually runs it. Prefer PNG if the ANSI renderer yields a busy SVG; verify output on the intended theme.

```sh
freeze docs/assets/src/demo.txt --window --theme github-dark -o docs/assets/demo.png
freeze --execute 'git --version' --window -o docs/assets/tool-version.png
```

Do take a still for a static result like `67 WORKABLE`. Don't ship a recording of a prompt waiting for input.

On the Linux machine used to build Post-GitHub (freeze v0.2.2, 2026-11-28), PNG output crashed with a Go runtime error (`SIGSEGV`, then `fatal error: runtime: split stack overflow`), including with `--execute`. SVG output worked. If PNG output crashes for you too, write an SVG, reference it from a local HTML page and render that page with Chrome:

```sh
freeze docs/assets/src/demo.txt --window --theme github-dark -o docs/assets/src/demo.svg
# docs/assets/src/demo.htm contains <img src="demo.svg" alt=""> plus a title and scope line.
python3 "$skill_dir/scripts/render.py" docs/assets/src/demo.htm docs/assets/demo.png --size 1200x760
```

The SVG embeds its font, so expect a few hundred KB; keep it under `docs/assets/src/` as the source, not as the README asset.

## VHS for movement

VHS uses a tape and needs `ttyd` and `ffmpeg`. The minimal tape below uses fixed sample text, not a claimed real run. Save the tape under `docs/assets/src/` and run `vhs docs/assets/src/demo.tape` from the repo root.

```text
Output docs/assets/demo.gif
Set Width 1000
Set Height 450
Set FontSize 22
Type "printf 'Draft only; no publication\n'"
Enter
Sleep 2s
```

Use when a transition needs time to be understood. Give the reader a transcript or still as well; inspect the last frame and ensure text has time to be read.

## Asciinema and agg for a reusable cast

Record in a dedicated shell. Run the safe demo command, exit the recording, inspect the `.cast` as text, then convert. Do not upload the cast; a local export is enough.

```sh
asciinema rec docs/assets/src/demo.cast
# In the recording shell, run the sanitized demo and exit.
agg --theme github-dark docs/assets/src/demo.cast docs/assets/demo.gif
```

Use this when the readable/replayable cast is itself useful. Don't assume the GIF is the only place where a prompt or token could be visible.

## HTML for replaying verified text

Agent-Youtube keeps an HTML `<pre>` with a small scope header. Start with `screenshot.htm` from the `github-post` toolkit, escape `&`, `<` and `>` in recorded text, and keep the source next to other authored captures:

```html
<header><h1>Hook score</h1><p>Drafting demo · recorded tool output</p></header>
<pre><span class="label">VERDICT       67  WORKABLE</span>
weakest      SPECIFICITY</pre>
```

Set `skill_dir` to the installed `github-post` directory before rendering.

```sh
python3 "$skill_dir/scripts/render.py" docs/assets/src/hookscore.htm docs/assets/hookscore.png --size 1200x800
```

Review the resulting crop. Caption it as rendered recorded output; don't label the HTML as a live terminal capture.

## Pillow for component-driven ANSI frames

Gentle-supervisores uses `npm run screenshots` in its own repository to feed real advisor components' ANSI to `scripts/render-terminal.py`. Pillow rasterizes terminal cells using DejaVu Sans Mono and handles color, bold and inverse. This is a technique for apps with a deterministic component renderer; it isn't a script shipped here.

```text
fixture state → real TUI component → ANSI cells → fixed monospace PNG
```

When adapting, render normal, colored, bold and inverse cells from known fixtures; assert expected output frames and put “fixture, no provider” on each. Don't emulate a production session by tracing screenshots or parsing a capture from a logged-in workspace.
