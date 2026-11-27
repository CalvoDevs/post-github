# Mermaid in GitHub Markdown

Sources: [GitHub's diagram docs](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), [the tools survey](https://github.com/RamonsDka/post-github/blob/main/docs/research/tools-survey.md#diagrams), and [Agent-Youtube's README flowchart](https://github.com/RamonsDka/agent-youtube#how-it-works). These portable snippets use the basic Mermaid grammars; check the rendered destination on GitHub. The last three illustrate their grammar, not observed implementation details.

## Component flowchart

Use explicit, stable identifiers and label edges when direction alone is ambiguous. This excerpt simplifies the Agent-Youtube diagram; it leaves the other skills and inputs out.

```mermaid
flowchart LR
  Pi["Pi / Gentle Shell"] --> Agent["agent-youtube"]
  Agent --> Watch["watch-video: transcript and frames"]
  Agent --> MCP["TubeMaster MCP over stdio"]
  MCP --> YouTube["YouTube account after manual OAuth login"]
```

## Sequence

Use a solid arrow for the request and a dotted return for the result. Keep a fallback only when its condition matters to the reader.

```mermaid
sequenceDiagram
  participant Client
  participant API as Report API
  Client->>API: GET /report
  API-->>Client: 200 JSON
```

## Entity relationships

Keep the FK in the child table and use `||--o{` for exactly one order to zero or many payments in this illustrative schema. Don't copy the cardinality onto a real schema without inspecting its constraints.

```mermaid
erDiagram
  ORDERS ||--o{ PAYMENTS : has
  ORDERS {
    bigint id PK
  }
  PAYMENTS {
    bigint id PK
    bigint order_id FK
  }
```

## Branch history

Show branch creation, commits and merge only where readers need to understand the history. This example is illustrative; supply names from actual history if describing a real release.

```mermaid
gitGraph
  commit id: "base"
  branch release
  checkout release
  commit id: "prepare notes"
  checkout main
  merge release
```

## Theming and fallback

Run a temporary `mermaid` fence containing `info` on GitHub to check its supported version. Prefer defaults that adapt to GitHub light and dark mode. Don't rely on custom JavaScript, CSS overrides, HTML labels or configuration that works only in a local preview. Verify semantics without relying on color as the sole cue and put the takeaway in nearby prose. For portable, explicitly themed diagrams use `mmdc` plus [SVG embedding](embedding.md), not a screenshot of the GitHub rendering.