# Alt text and captions

Use alt text for the meaning a reader loses when the image is unavailable. Use the visible caption for provenance and scope. Neither should duplicate useful adjacent text. Sources: [Agent-Youtube](https://github.com/RamonsDka/agent-youtube), [SoundCraft](https://github.com/storytold/soundcraft), [FilmCraft](https://github.com/storytold/filmcraft), [style catalog: visual assets](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md#visual-assets). Examples below are excerpts or condensed from those references; the bad pairs illustrate mistakes.

| Figure | Don't | Do |
| --- | --- | --- |
| Agent-Youtube cover | Alt: “Cover”. Caption: “Actual channel performance.” | Alt: “Drafting pipeline: hook 67 (WORKABLE), title 98/100, draft only.” Caption: “Illustrated from recorded scores; authenticated channel operations were not tested.” |
| Hook score | Alt: “A console”. Caption: “Output”. | Alt: “Hook score breakdown, verdict 67 (WORKABLE).” Caption: “Recorded hook output rendered as a terminal-style image.” |
| Title lint | Alt: “98!!!”. Caption: “Good to go.” | Alt: “Title and thumbnail lint returned 98/100 and a mobile truncation warning.” Caption: “Local drafting check, not YouTube analytics.” |
| Skill discovery | Alt: “Install OK”. Caption: “Works everywhere.” | Alt: “Eleven installed Pi skill paths.” Caption: “The real-home skill discovery check; not a test of another host.” |
| Installer test | Alt: “Terminal screenshot”. Caption: “Production install.” | Alt: “Three passing installer checks.” Caption: “Temporary home, with npm skipped.” |
| SoundCraft hero | Alt: “Music app”. Caption: “Recording session.” | Alt: “SoundCraft Edit window with nine tracks, a reverb aux and a master fader.” Caption: “Built-in demo song, synthesized by SoundCraft.” |
| SoundCraft MIDI editor | Alt: “MIDI”. Caption: same as alt. | Alt: “Piano roll with a lead melody and a velocity lane.” Caption: add only new context, e.g. that it is a view of the demo session if verified. |
| FilmCraft launch shot | Alt: “Video”. Caption: “Our footage.” | Alt: “Saturn V clearing the tower in the Program monitor, with a Launch Complex 39A lower third.” Caption: identify the NASA Apollo 11 footage as public domain, as the FilmCraft README does. |
| Related-app icon next to name | Alt: “PhotoCraft PhotoCraft”. Caption: “PhotoCraft.” | Alt: `""` because the adjacent text already names PhotoCraft. No caption needed. |
| Gentle-supervisores test frame | Alt: “Chat screenshot”. Caption: “A live provider run.” | Alt: name the visible advisor state and `DEMOSTRACIÓN · SIN PROVEEDOR` label. Caption: “Fixture rendered from real advisor components without a provider.” |

```html
<p align="center">
  <img src="docs/assets/hookscore.png" alt="Hook score breakdown with a verdict of 67, WORKABLE">
  <br>
  <sub>Recorded hook output rendered as a terminal-style image.</sub>
</p>
```

If the screenshot contains a long command or result readers need, link a checked, sanitized transcript or write the relevant result in text. Don't turn the entire transcript into an alt attribute. If the author redacted part of a real capture, disclose the type of information removed, without repeating the information in the caption or alt text. Use the [privacy checklist](privacy-checklist.md) for the source and final file.
