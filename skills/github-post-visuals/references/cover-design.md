# Cover design

Sources: [Agent-Youtube cover source](https://github.com/RamonsDka/agent-youtube/blob/main/docs/assets/src/cover.htm), [its README caption](https://github.com/RamonsDka/agent-youtube), [style catalog: header anatomy](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#header-anatomy-in-order). Start with `cover.htm` from the `github-post` toolkit. Use actual assets and a caption that identifies an illustration.

## Choose the first visual

- **Craft:** Use a real app screen with a seeded demo. Let the interface provide its color tokens; retain the screenshot's native UI background and text. SoundCraft leads with an Edit window and a caption about the built-in song; its enclosing header uses the viewer's background and dark/light ArtCraft marks. Its badge colors (`b7410e` Rust, `14a9c4` toolkit, `0b7385` platform) identify content; don't paint the screenshot with them.
- **CalvoDev:** Use an illustrated banner with navy `#050b1a`, panel navy `#0a1428`, a cyan glow `#22d3ee`, blue accents `#2563eb` and `#3b82f6`, and white text. Set the wordmark as ‘Calvo’ in white or a light neutral and ‘Dev’ in blue. Use the approved logo at `docs/brand/calvodev-logo.png` once available: a bald, bearded avatar with glasses and a circuit motif. Brand taglines are ‘TECH & CODE’, ‘SOFTWARE DEVELOPER’ and ‘Learn · Build · Grow · Connect’. Use a project-specific README tagline and show product evidence separately.
- **English hybrid:** Agent-Youtube uses its own red/pink brand on a dark cover. Its documented tokens are background `#121116`, foreground `#fff6f3`, secondary `#e4d5d9`, surface `#20191f`, border `#4d3b44` and accent `#ff9eae`. The last card separates the approval gate with a `#361824` surface and `#ff6684` border. Use that hierarchy, not those colors by default.

## Build the card grid

At 1600×800, Agent-Youtube uses 72 px side padding, four equal columns and 22 px gaps. The heading is `clamp(50px, 8vw, 120px)` with a 32 px tagline; each card has a 21 px mono label, 36 px title and 22 px body. It falls back to two columns at 1000 px and one at 520 px for viewing the source HTML; those breakpoints do not reflow an exported PNG.

```css
main { max-width: 1600px; margin: auto; padding: 48px 72px 40px; }
h1 { font-size: clamp(50px, 8vw, 120px); line-height: 1.06; }
.steps { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px; }
.steps > li { padding: 24px; min-height: 238px; border: 1px solid #4d3b44; }
.steps > li:last-child { border-color: #ff6684; background: #361824; }
@media (max-width: 1000px) {
  .steps { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 520px) { .steps { grid-template-columns: 1fr; } }
```

Put the project name and job first, then give each step an action label and an observable result. The observed cards run `01 / IDEA → 02 / HOOK SCORE → 03 / TITLE LINT → 04 / PUBLISH GATE`, with `67 · WORKABLE`, `98/100` and `Draft only` visible. The footer clarifies that scores are local checks, not YouTube analytics. Do put the approval boundary on the card when it matters; don't put made-up metrics or a screenshot frame around the illustration.

Preview at the target canvas and at a proposed 320 px thumbnail check. At 320 px a 120 px title on a 1600 px source scales to 24 px; a 22 px card body scales to about 4 px. Keep the project name and basic promise legible at that size; let the README caption and body carry detail. If the thumbnail needs card copy to make sense, shorten the copy or use a separate 1280×640 social preview. The [tools survey](https://github.com/RamonsDka/post-github/blob/main/docs/research/tools-survey.md#social-preview) records GitHub's social asset limits.
