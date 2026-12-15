# Pre-publish review rubric

Use during the initial [DIFF-AUDIT](audit-mode.md) and again after authorized edits and `github-post-lint`. Score only observed evidence; mark unavailable checks as unverified. When an item has no evidence for a higher score, score it at 0 and note which evidence would change it. The scoring scale is a proposed editorial aid; criteria follow [research decisions](https://github.com/RamonsDka/post-github/blob/main/docs/research/decisions.md), the [style catalog](https://github.com/RamonsDka/post-github/blob/main/docs/research/style-catalog.md), and the [Agent-Youtube](https://github.com/RamonsDka/agent-youtube) and [SoundCraft](https://github.com/storytold/soundcraft) READMEs.

| Item | 0 | 1 | 2 |
| --- | --- | --- | --- |
| First screen | Job unclear | Job clear, scope or About differs | Same short, literal tagline and scope in README and About |
| Register | Badge and header choices conflict | Recognizable register, unexplained exceptions | Chosen register or explicit hybrid, badges back real claims |
| Navigation | Broken or absent index | Some H2s unlisted | Every H2 directly linked and checked |
| First use | No runnable example | Example with implicit prerequisites | Clean-run example gives prerequisites and expected result |
| Evidence | Claims without a receipt | Results with incomplete scope | Shows what, where, when and what wasn't tested |
| Illustrations | Mockups presented as evidence | Labeled but hard to read | Legible at README width; alt and caption have distinct jobs |
| Privacy | Private data or unchecked source | Output checked but sources or metadata unreviewed | Public-safe fixtures, assets and sources reviewed |
| Checks | Checks omitted or failing | Local checks only; remote/render check pending | Structure, links, formatting and actual GitHub rendering checked |
| Rights | License or attribution uncertain | Code license clear, asset terms pending | Last License H2, upstream credits and separate rights verified |

Record a score from 0–18. Do not award full credit for an unverified claim. Judge whether an optional asset earns its place; never add misleading visuals or badges to raise a score. Do not average away a privacy leak, uncertain rights, broken first-use path or failed gate. Fix or report each unresolved item before asking for publication approval.

```text
Register: [craft / ramonsdev / explicit hybrid]
Score: [0–18], with [item] at [0/1/2] because [observed evidence]
Gate failures: [exact command and finding, or none]
Publish decision: [blocked / ready for owner approval]
```

Example of evidence: Agent-Youtube's Testing section distinguishes the temporary-home installer test from the live drafting demo linked under Methodology. Don't award full evidence credit to a screenshot with no provenance line.
