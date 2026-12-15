# Choose the diagram by the reader's question

Read [Archify's type router at the pinned revision](https://github.com/tt-a1i/archify/blob/d6b0f71f25a3337ed2fcd09c973cacf67be7baba/archify/SKILL.md#type-router) and the [research survey](https://github.com/RamonsDka/post-github/blob/main/docs/research/tools-survey.md#diagrams). These options are available techniques, not evidence that the sampled repos use all of them.

| Reader asks | Show | Tool and source of facts |
| --- | --- | --- |
| What can I do in the interface? | A labeled screenshot or short gallery | Capture the actual app state. SoundCraft's Edit window does this. |
| What is the service made of? | Architecture (components and ownership) | Archify architecture for standalone SVG; use a crate/layer table if clearer. Check source imports, deployment config or runtime registration. |
| Which steps run and where can work stop? | Workflow (branches, decisions, roles) | Native Mermaid flowchart for a short flow; Archify workflow when lanes or an explicit decision path help. Trace the actual conditions. |
| Who calls whom, in what order? | Sequence (messages and responses) | Mermaid `sequenceDiagram` or Archify sequence. Confirm calls and failure responses against code or traces. |
| What can reference what? | ERD (keys, optionality, cardinality) | Archify ERD or Mermaid `erDiagram`; derive from DDL/migrations, not UI labels. |
| Where does this value originate and go next? | Data flow and lineage | Archify dataflow; trace producer, transforms and sinks. |
| Which states and retries are legal? | Lifecycle/state | Archify lifecycle; use the actual transition rules. |
| What contains this module? | Single-parent tree | Archify tree or a fenced text tree from the current repo. |
| What changed between branches? | Branch/merge story | Mermaid `gitGraph`; verify actual history before publishing. |
| When did things happen or where did time go? | Timeline for events; waterfall for overlapping spans | Archify timeline/waterfall; use timestamped events or measured traces, not invented timings. |
| How are code types related? | Class relationships | Archify class; consult definitions and include only members needed for the answer. |

[Agent-Youtube](https://github.com/RamonsDka/agent-youtube#how-it-works) uses a Mermaid flowchart to explain dependencies and keeps screen-like results for the feature tour. Craft READMEs in the sample didn't use diagrams. Don't add an ERD to a project with no schema just to imitate the toolkit.

```text
Reader question: Which paths need OAuth?
Evidence to inspect: runtime registration, client calls and documentation
First choice: short README flowchart
Caption: public metadata and authenticated operations are separate; omit unverified routes
```

Only architecture, workflow, and ERD get Archify figures in the README. Use the other Archify views in linked docs. Apply the [figure and size limits](compact-colorful.md) before choosing a second view. If the figure must work outside GitHub, export both themes to assets; see [embedding](embedding.md). Use [validated Archify IR starters](archify-ir.md) or [Mermaid snippets](mermaid.md) to get the syntax, not the project facts.