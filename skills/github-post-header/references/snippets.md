# Header snippets

Choose a skeleton in the `github-post` toolkit before mixing these blocks. Sources: [SoundCraft](https://github.com/storytold/soundcraft), [Agent-Youtube](https://github.com/RamonsDka/agent-youtube), the [style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md), and [GitHub alert syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#alerts). Follow the current header order in [headers.md](headers.md); replace example paths, truth claims and brand marks before use.

## Brand, icon and title

The English hybrid's brand precedes its app icon and literal tagline. Use the light image as the `<picture>` fallback. Don't import SoundCraft's ArtCraft marks into a fork without checking its separate terms.

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/agent-youtube-logo-white.svg">
    <img src="docs/brand/agent-youtube-logo.svg" width="244" alt="Agent-Youtube logo">
  </picture>
</p>
<p align="center">
  <img src="docs/brand/agent-youtube-icon.svg" width="128" height="128" alt="Agent-Youtube icon: a red play tile with a spark">
</p>
<h1 align="center">Agent-Youtube</h1>
<p align="center"><b>Draft and check your YouTube content before you publish.</b></p>
```

## Cover, link row and centered index

The cover goes before the badge and link rows. The link row can jump to a guide or an external project. The index should still cover each README H2. These four index entries are examples, not the complete Agent-Youtube index.

```html
<p align="center">
  <img src="docs/assets/cover.png" width="100%" alt="Drafting pipeline: revised hook 67 (WORKABLE), title lint 98 out of 100, and no publication">
  <br>
  <sub>The drafting demo, illustrated with its recorded hook and title scores. No authenticated channel operations were tested.</sub>
</p>
<!-- Badge rows go here. -->
<p align="center">
  <a href="#getting-started"><b>Install</b></a> ·
  <a href="docs/methodology.md">Methodology</a>
</p>
<p align="center">
  <a href="#what-it-does">What it does</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#credits">Credits &amp; attribution</a> ·
  <a href="#license">License</a>
</p>
```

Do add a visible provenance caption. Don't use only an `alt` attribute to distinguish a designed cover from a live screenshot.

## All five alert types

Keep alerts outside HTML wrappers where GitHub can parse them. Use a blank line between alerts. NOTE is adapted from Agent-Youtube; IMPORTANT follows the ramonsdev test receipt. TIP, WARNING and CAUTION illustrate GitHub's alert roles; they are not a mandate to use them all.

```md
> [!NOTE]
> Drafting and local checks don't need Google OAuth.

> [!TIP]
> Click a terminal preview to read the complete output at full size.

> [!IMPORTANT]
> Tested: [check and result] on [environment/version], [date]. Omitted: [action].

> [!WARNING]
> This workflow changes the configured channel. Verify the destination before continuing.

> [!CAUTION]
> Never publish a screenshot containing credentials. Re-capture with fixture data.
```

Do use NOTE for orientation and IMPORTANT for a documented boundary or receipt. Don't use CAUTION as a decorative subtitle.

## Details with a summary

[Agent-Youtube](https://github.com/RamonsDka/agent-youtube#getting-started) uses this for its installer file-change table. Leave a blank line before and after Markdown inside the element. Keep prerequisites visible outside.

```md
<details>
<summary>What the installer changes</summary>

| Location | Change |
| --- | --- |
| Skills directory | Adds the selected skill copies. |

</details>
```

## Screenshot tables: three variants

**Paired image row with a caption row.** SoundCraft and Agent-Youtube use this for similarly sized scenes. Adjust both columns together; if the count is odd, keep an empty final cell rather than stretch the image.

```html
<table>
  <tr>
    <td width="50%"><a href="docs/assets/hookscore.png"><img src="docs/assets/hookscore.png" alt="Hook score 67 (WORKABLE)"></a></td>
    <td width="50%"><a href="docs/assets/title.png"><img src="docs/assets/title.png" alt="Title and thumbnail lint score 98 out of 100"></a></td>
  </tr>
  <tr>
    <td><b>Score a hook.</b> The recorded run identified specificity as the weakest property.</td>
    <td><b>Lint a title.</b> The recorded run warned about mobile truncation.</td>
  </tr>
</table>
```

**Paired caption-in-cell.** Adapt the gridcraft pattern when a pair needs to keep each caption immediately with its asset.

```html
<table><tr>
  <td width="50%" valign="top"><img src="docs/images/budget.png" alt="Budget spreadsheet"><p align="center"><sub>Budget view.</sub></p></td>
  <td width="50%" valign="top"><img src="docs/images/pivot.png" alt="Pivot table in GridCraft"><p align="center"><sub>Pivot view.</sub></p></td>
</tr></table>
```

**Feature plus small linked preview.** Adapt filmcraft's `Feature | Preview` pattern when names and descriptions carry the point and images are navigational.

```md
| Feature | Preview |
| --- | --- |
| **Timeline**<br>See the editing workspace. | <a href="docs/images/filmcraft-timeline.png"><img src="docs/images/filmcraft-timeline.png" width="180" alt="FilmCraft timeline and monitor"></a> |
```

Do inspect the pair at mobile width. Don't expect a dense settings panel to remain readable at 180 pixels; link the original or use a full-width crop.
