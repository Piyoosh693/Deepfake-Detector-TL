# Text-based diagram rules for study notes (Mermaid, ASCII, tables)

Method note: besides reading docs, I ran ~90 small test diagrams against the public renderer https://mermaid.ink on 2026-12-16 (raw base64 and `pako:` encodings, `/svg/` and `/img/` endpoints). The renderer reported Mermaid **v12.2.0** (`info` diagram). Docs site currently shows Mermaid **12.4.1**. Results marked "[tested]" come from these runs; a parse failure returns HTTP 400 with the parser message in the body, success returns 200 + image. "Silent corruption" means HTTP 200, but the rendered text differs from what was intended.

## Q1. Mermaid: current syntax, which types are stable, which render on mermaid.ink, and characters that break rendering

### Takeaway
The safe rule is: **quote every label with `"..."`**, write a lowercase `end` only inside quotes, use `#59;`/`#35;`/`#quot;` entity codes for `;`, `#` and `"`, and keep comments `%%` on their own line. On mermaid.ink (v12.2.0), all the needed types render: flowchart/graph, sequenceDiagram, stateDiagram-v2, mindmap, timeline, `block` **and** `block-beta`. Several mistakes don't fail. They render with wrong text (mindmap `Conv (3x3)`, timeline `a: b`, sequence `#`), so check the image after rendering.

### Cited Findings

**Versions / supported types**
- Docs show Mermaid 12.4.1 and list 33 diagram types: Flowchart, Grid Layout, Swimlanes (Beta), Sequence, Class, State, ER, User Journey, Gantt, Pie, Quadrant, Requirement, Use Case (Beta), GitGraph, C4, Mindmaps, Timeline, ZenUML, Sankey, XY Chart, Block, Packet, Kanban, Architecture (Beta), Radar (Beta), Event Modeling, Treemap, Venn (Beta), Ishikawa, Wardley (Beta), Cynefin (Beta), TreeView (Beta), Agentflow — [Mermaid intro](https://mermaid.js.org/intro/)
- v11.10.0 changelog: "Remove the '-beta' suffix from the XYChart, Block, Sankey diagrams to reflect their stable status" — [newreleases.io mermaid@11.10.0](https://newreleases.io/project/github/mermaid-js/mermaid/release/mermaid@11.10.0)
- Block docs now use the `block` keyword only — [Mermaid block](https://mermaid.js.org/syntax/block.html). [tested] On mermaid.ink both `block` and `block-beta` render. So do `xychart` and `xychart-beta`, `sankey` and `sankey-beta`, plus `architecture-beta`, `packet`, `kanban`, `radar-beta`, `treemap-beta` and `quadrantChart` — [mermaid.ink](https://mermaid.ink)
- An older bundled Mermaid (Obsidian) failed on `block-beta` with "No diagram type detected". Older renderers may not know newer keywords — [Obsidian forum](https://forum.obsidian.md/t/mermaid-block-diagram-issue/78454)
- mermaid.ink's package.json depends on `"mermaid": "^12.2.0"`, `@mermaid-js/layout-tidy-tree` and `@mermaid-js/mermaid-zenuml`. It has **no** `@mermaid-js/layout-elk` — [mermaid.ink package.json](https://raw.githubusercontent.com/jihchi/mermaid.ink/main/package.json). [tested] `config: layout: elk` frontmatter still returned 200, presumably falling back to the default layout (I couldn't confirm the layout used).
- GitHub renders ```` ```mermaid ```` fenced blocks. To see its Mermaid version, put a block containing only `info` — [GitHub Docs](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)

**mermaid.ink usage**
- Endpoints are `https://mermaid.ink/img/<encoded>` (raster), `/svg/<encoded>` and `/pdf/<encoded>`. The encoded string is the `pako:...` string from the Mermaid Live Editor URL (after `mermaid.live/edit#`) — [mermaid.ink](https://mermaid.ink/)
- Query params: `type=jpeg|png|webp` (`/img` only, jpeg default), `theme=default|neutral|dark|forest`, `bgColor=FF0000` or `bgColor=!white` (transparent by default), `width`, `height`, `scale` (1–3; works only with width or height set). PDF takes `fit`, `paper=a4|a3…` and `landscape` — [mermaid.ink](https://mermaid.ink/)
- Server limits: strict security mode, no callbacks, only named theme/layout/look values, no remote resources, MAX_WIDTH/HEIGHT 10000. Very long URLs can return HTTP 431 — [mermaid.ink GitHub](https://github.com/jihchi/mermaid.ink)
- [tested] Plain URL-safe base64 of the raw code also works (`/img/<base64>?type=png`). So does `pako:` + URL-safe base64 of zlib-compressed JSON `{"code": "...", "mermaid": {"theme": "default"}}`. pako gave URLs about 20–35% shorter for diagrams over ~250 chars (e.g. 500→381 chars) — [mermaid.ink](https://mermaid.ink)
- Mermaid defaults are `maxTextSize` 50000 and `maxEdges` 500. maxEdges is a "secure" config: you can't change it from inside the diagram. The usual workaround is to split the graph — [Mermaid config schema](https://mermaid.js.org/config/schema-docs/config.html); [Obsidian forum](https://forum.obsidian.md/t/is-there-a-way-to-increase-the-number-of-maxedges-for-mermaid-in-obsidian/81988)

**Flowchart syntax essentials (official)**
- Header: `flowchart` or `graph` + `TB`/`TD` (same), `BT`, `RL`, `LR` — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- Special characters: wrap the label in double quotes, e.g. `id1["This is the (text) in the box"]`. Entity codes are base-10: `#quot;`, `#9829;`, and `#35;` for `#` — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- Lowercase `end` as node text breaks the flowchart. Capitalise it (`End`). A node starting with `o`/`x` right after `---` becomes a circle/cross edge (`A---oB`), so add a space or capitalise (`dev--- ops`) — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- Subgraph: `subgraph id [Title] ... end`, with optional `direction LR` inside. **Limitation:** "if any of a subgraph's nodes link to nodes outside it, its direction is ignored and it inherits the parent graph's direction" — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- Edge labels: `A-->|text|B`, `A-- text -->B`, dotted `A-. text .-> B`, thick `A == text ==> B`. Extra dashes make links longer (`---->`) — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- Styling: `classDef name fill:#f9f,stroke:#333,stroke-width:4px;`, then `class n1,n2 name;` or `A:::name`. A class named `default` styles all unclassed nodes. External CSS is unreliable; use classDef — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- New shape syntax (v11.3.0+): `A@{ shape: cyl, label: "DB" }`. Shapes include rect, rounded, stadium, subproc, cyl, circle, diam, hex — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- Markdown labels use ``"`**bold** _it_`"``. They auto-wrap, and a newline breaks the line — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)
- Comments are `%%` and must be on their own line. Semicolons are optional — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)

**Sequence / state / mindmap / timeline / block essentials (official)**
- Sequence: `participant A as Alice`, `actor`. Arrows: `->>` solid, `-->>` dotted reply, `-x` lost, `-)` async. Activation uses `+`/`-` (`A->>+B`, `B-->>-A`). Notes: `Note over A,B: text`. Blocks `loop/alt…else/opt/par…and/critical…option/break/rect rgb()` all close with `end`. `autonumber` numbers messages. "end" can break it, so wrap it in `(end)`, quotes or brackets. A literal `;` must be written `#59;` (semicolon is a line separator). Line breaks use `<br/>` — [Mermaid sequence](https://mermaid.js.org/syntax/sequenceDiagram.html)
- State: `stateDiagram-v2`, `[*] --> s1`, `s1 --> s2: label`, `state "desc" as s2`, composite `state X { }`, `<<choice>>`, `<<fork>>`/`<<join>>`, `--` for concurrency, `direction LR`, notes. classDef **cannot** style start/end states or composite states. You can't draw transitions between internal states of different composites. For names with spaces, define `id: Description` and then use the id — [Mermaid state](https://mermaid.js.org/syntax/stateDiagram.html)
- Mindmap: hierarchy comes from indentation alone. Shapes are `[sq]`, `(rounded)`, `((circle))`, `))bang((`, `)cloud(`, `{{hex}}`. An inconsistent indent attaches the node to the nearest earlier node with a smaller indent. Icons/classes need integrator support. Mindmap is labelled experimental. v12.2.0+ supports `colorBy: depth` and `layout: tidy-tree` — [Mermaid mindmap](https://mermaid.js.org/syntax/mindmap.html)
- Timeline: `timeline` / `title` / `period : event : event`, `section name`, `<br>` for breaks, auto-wrap. `timeline TD` is v11.14.0+ (LR is the default). Colours cycle after 12 sections — [Mermaid timeline](https://mermaid.js.org/syntax/timeline.html)
- Block: `block` + `columns N`, width spans `b:2`, nested `block:id ... end`, `space`/`space:3`, block arrows `id<["Label"]>(right)`, `style`/`classDef`. Column width follows the widest block — [Mermaid block](https://mermaid.js.org/syntax/block.html)

**Breaking characters, tested on mermaid.ink v12.2.0** — [mermaid.ink](https://mermaid.ink)

| Input (flowchart unless noted) | Result |
|---|---|
| `A --> end` (lowercase end as node) | 400 parse error |
| `A --> endpoint`, `subgraph S [the end]` | OK |
| `A[Conv (3x3)]` unquoted parens | 400 |
| `A["Conv (3x3)"]` | OK |
| `A[shape [B,3]]` nested brackets unquoted | 400 |
| `A["shape [B, 3, 224, 224]"]` | OK |
| `A[f = {1,2}]` unquoted braces | 400 |
| `A[a \| b]` unquoted pipe | 400 |
| `A[/api/v1]` (leading `/` = parallelogram shape) | 400 lexical error |
| `A -->\|ReLU (x)\| B` parens in unquoted edge label | 400 |
| `A -->\|"ReLU (x)"\| B` | OK |
| `A --> B %% note` (end-of-line comment) | 400 |
| `class --> B` (reserved word as id) | 400 (`default` as id was OK) |
| `A[x: 28x28]`, `A[x * W + b]`, `A[y = Wx + b]`, `A[a @ b]`, `A[item #1]`, `A[B, 3, 224]`, `A[it's ok]`, `A[x > 0]`, `A[x → y × 2 ∑]` | OK |
| `A["say "hi""]` raw inner quotes | **silent**: renders `say hi` |
| `A["say #quot;hi#quot;"]` | OK, shows quotes |
| `A["a; b"]`, `A["#35; items"]`, emoji, Greek, superscripts (`σ(Wx+b) ∈ ℝ²`) | OK |
| markdown-string label starting `1. Load data` (backtick form) | OK (rendered literally) |
| sequence `A->>B: a; b` | 400; `a#59; b` OK |
| sequence `A->>B: item #1 done` | **silent**: only `item` shown |
| sequence `A->>B: x: y` (second colon) | OK |
| sequence `A->>B: the end` | OK (end inside message text is fine) |
| sequence `participant end` | 400 |
| state `A --> B: t: 1` | OK |
| state `[*] --> Waiting for input` (spaces in id) | **silent**: garbled into separate words |
| mindmap line `Conv (3x3)` | **silent**: node shows only `3x3` (parsed as id `Conv` + rounded shape) |
| mindmap `shape [B, 3]` | **silent**: shows `B, 3` |
| mindmap `id1["Conv (3x3) [B, 3]"]` | OK |
| mindmap with tab indentation | OK |
| timeline `2017 : Paper: Attention` | **silent**: split into 2 events |

- [tested] Long single-line labels wrap at a fixed width (~200 px), so `Conv2d 1→32, k3` broke mid-phrase. Use explicit `<br/>` where you want the break — [mermaid.ink](https://mermaid.ink)

### Inferences
- **Rule set that prevented every failure above:** (1) node ids should be short alphanumeric (`c1`, `enc`), never reserved words (`end`, `class`, `style`, `subgraph`, `graph`, `direction`, `click`). (2) Always quote labels: `id["..."]`, `-->|"..."|`, mindmap `id["..."]`. (3) Inside quotes, use `#quot;` for `"`. In sequence messages use `#59;` for `;` and `#35;` for `#`. (4) Put `%%` comments on their own line. (5) Timeline events can't contain `:`, so use `–` or `→` instead. (6) Don't start an unquoted label with `/`, `\`, `(`, `[`, `{`, `>`.
- For notes rendered via mermaid.ink, use only keywords confirmed above. Prefer `block-beta`/`xychart-beta` only if the notes must also render on older (v10/v11-era) viewers. Both work on mermaid.ink v12.
- Always fetch the image and check the HTTP status (400 = syntax error with a message). Also look at the image for the silent-corruption cases.

### Gaps
- I couldn't confirm whether mermaid.ink silently ignores `layout: elk` or uses another layout. The ELK package isn't a dependency.
- No exact URL-length limit for mermaid.ink is documented, only the HTTP 431 header-size warning.
- I found no official v12 changelog statement on `block-beta` aliasing. Behaviour is from tests only.

## Q2. Which diagram type for which content, and layout/readability rules

### Takeaway
Pick the diagram that matches the shape of the idea: process → flowchart, actors over time → sequence, modes + events → state, hierarchy/brainstorm → mindmap, dated events → timeline, spatial grid/layout → block. Then apply style-guide discipline: title, a legend for any colour or shape, a label on every arrow, every acronym explained, and nothing decorative.

### Cited Findings
- C4 diagram review checklist: Does the diagram have a title? Is the type and scope clear? Is there a key/legend? Does every element have a name and a clear type and purpose? Are all acronyms, colours, shapes, icons, border styles and element sizes understood? Does every arrow have a label describing intent? Does the label match the arrow direction? Are all arrowheads and line styles (solid vs dashed) understood? — [C4 model checklist](https://c4model.com/diagrams/checklist)
- Google dev docs style: use images/diagrams only when needed, and keep code/text/terminal output as text. Introduce each diagram with a complete sentence. Give complex images a longer description in the surrounding text. Prefer SVG, else PNG — [Google style: images](https://developers.google.com/style/images?authuser=3)
- Tufte: "Above all else show the data". Maximise the data-ink ratio, "Erase non-data-ink", "Erase redundant data-ink", avoid chartjunk ("ink that does not tell the viewer anything new") — [Stasko Tufte notes](https://faculty.cc.gatech.edu/~stasko/4460/Notes/tufte.pdf); [data.europa.eu guide](https://data.europa.eu/apps/data-visualisation-guide/chart-junk-and-data-ink-origins). Caveat: one study found embellished (Holmes-style) charts didn't hurt comprehension, and readers preferred them — [data.europa.eu](https://data.europa.eu/apps/data-visualisation-guide/chart-junk-and-data-ink-minimalistic-vs-rich-design)
- Mermaid's subgraph direction gets overridden when inner nodes link outside — [Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html). Link the **subgraph id** (`ENC --> OUT`) rather than inner nodes if you want the inner `direction` kept. [tested] a pattern like this rendered fine — [mermaid.ink](https://mermaid.ink)
- Mindmap colours each top-level branch by default. `colorBy: depth` colours by level (v12.2.0+) — [Mermaid mindmap](https://mermaid.js.org/syntax/mindmap.html). [tested] mermaid.ink v12.2.0 drew the mindmap radially, with one colour per branch.
- Timeline: sections each get their own colour scheme, cycling after 12 — [Mermaid timeline](https://mermaid.js.org/syntax/timeline.html)
- Google style guidance is "guidelines rather than strict rules", but stay consistent within a document — [Google style](https://developers.google.com/style/images?authuser=3)

### Inferences (practical rulebook)

**Type chooser**

| Content | Mermaid type | Notes |
|---|---|---|
| Steps, pipeline, decision logic, data flow, model architecture | `flowchart LR/TD` | default workhorse |
| Grouped layers / stages / tiers | `flowchart` + `subgraph` | one subgraph per layer |
| Who-talks-to-whom over time (HTTP, TLS, OAuth, RPC) | `sequenceDiagram` | `autonumber`, `alt`, `loop` |
| Modes and transitions (TCP, process lifecycle, FSM, parser) | `stateDiagram-v2` | label each transition with the event |
| Topic hierarchy, revision overview, taxonomy | `mindmap` | ≤3 levels, ≤~7 children per node |
| Chronology, history, versions | `timeline` | no `:` in event text |
| Grids, memory layout, matrix/kernel, fixed spatial layout | `block` | `columns N`, classDef highlight |
| Repeating cycle (training loop, PDCA) | `flowchart LR` with back-edge labelled `"next"` | or a state diagram |
| Bit/byte field layouts | `packet` | rendered OK on mermaid.ink |
| Numbers / quantities | xychart, pie, sankey, or a table | prefer a table for <~8 numbers |

**Layout and readability**
- Keep a diagram to about 5–12 nodes (hard cap ~20). If it's bigger, split it into an overview plus detail diagrams. (Inference from C4 scoping/checklist and the maxEdges split advice. No source gives a numeric node limit.)
- Direction: use `LR` for linear pipelines/sequences of ≤6 steps (they read like a sentence; wide pages). Use `TD` for hierarchies, decision trees and long chains (>6, which would otherwise get too wide). Use `TB` subgraphs stacked inside `LR` for "stages containing steps".
- Labels: aim for 1–4 words per line and ≤ ~25 chars per line. Use `<br/>` for a second line, e.g. the tensor shape. Put explanation in the surrounding text, not the node (Google style: describe complex diagrams in text).
- Label every edge whose meaning isn't obvious "next step" (C4). Keep edge labels to 1–3 words: verbs or data names (`"tokens"`, `"POST /login"`, `"on timeout"`).
- Colour: use at most 3–4 classDef classes. Every colour must mean a category (input/output, trainable layer, non-trainable op, loss), and you state it in a legend line under the diagram (C4 "are all colours understood"). Never colour for decoration (Tufte).
- Line styles: solid = main flow, dotted `-.->` = optional/feedback/async, thick `==>` = critical path. Say which you use in the legend.
- Give it a title: a heading or sentence right before the diagram (Google style "introduce with a complete sentence"). Mermaid frontmatter `title:` also works.
- Id discipline: short ids, quoted labels, one statement per line, classDef block at the bottom.

### Gaps
- I didn't find an authoritative numeric limit for nodes per diagram or characters per label. The numbers above are practitioner heuristics (inference).
- The GitLab "Images, diagrams, and icons" style page returned 404, so I couldn't cite GitLab-specific Mermaid guidance.

## Q3. ASCII / box-drawing diagram conventions and recipes for common technical visuals

### Takeaway
ASCII diagrams work only in a monospace code block with exact alignment. Pick **one** character set: pure ASCII `+-|>v` for maximum portability, or Unicode light box-drawing `┌─┐│└┘├┤┬┴┼ → ↓` for a cleaner look. Don't mix them on a line. Compute box widths from the longest label. Use ASCII for things Mermaid can't draw well: tensor grids, sliding windows, matrix arithmetic, memory layouts. Use Mermaid for graphs.

### Cited Findings
- Light box-drawing lines (─ │ ┌ ┐ └ ┘) are the most compatible Unicode option, and they render correctly only in monospace fonts. Box width should come from a fixed formula so the top/bottom borders match the content. Don't mix ASCII and Unicode characters on the same line — [skills.sh unicode box drawing](https://skills.sh/andredezzy); [skills.lc](https://skills.lc/andredezzy/maccing/unicode-box-drawing)
- Opposing view: use only ASCII characters, so it renders in a bare terminal. Vertical flow pattern `+---+`, `|`, `v` — [skillsmp ASCII layouts](https://skillsmp.com/creators/that-in-rust/agent-room-of-requirements/agents-used-monthly-archive-codex-skills-202603-craft-ascii-diagram-layouts)
- Ascidia documents a `+ - |` box style for plain-text diagrams that convert to images — [Ascidia](https://github.com/Frimkron/Ascidia)
- Misalignment is the most common failure in LLM-produced ASCII diagrams. The `ascfix` tool exists to repair them by aligning vertical arrows to box centres and horizontal arrows to box edges — [ascfix docs](https://docs.rs/crate/ascfix/latest)
- Arrow conventions aren't standardised: `→ ← ↑ ↓`, `▶ ▼` and `-->`/`<--` are all common. Every element should carry meaning, with one visual vocabulary per diagram — [skillselion ascii-visualizer](https://skillselion.com/skills/yonatangross/orchestkit/ascii-visualizer)
- Google style: keep code/text as text, not images — [Google style: images](https://developers.google.com/style/images?authuser=3). This supports putting ASCII diagrams in fenced text blocks.
- Mermaid `block` can draw a coloured 5×5 grid with a highlighted 3×3 window. [tested] It rendered correctly on mermaid.ink with `columns 5`, 25 quoted cells and `classDef win` applied to 9 cells — [mermaid.ink](https://mermaid.ink)

### Inferences (recipes; my own constructions, Mermaid ones tested on mermaid.ink v12.2.0)

**ASCII rules:** always fence the diagram in ```` ```text ````. Use only spaces (no tabs). Make every box in a column the same width. Put shape annotations on the line under the box label or on the arrow (`──[B,32,26,26]──▶`). Use one arrow style. Keep lines ≤ 80 chars. Write the legend under the block.

**1. Neural network layers with tensor shapes (ASCII, vertical)**
```text
 input  [B, 1, 28, 28]
   │
 ┌─┴──────────────────┐
 │ Conv2d 1→32, k=3   │
 └─┬──────────────────┘
   │    [B, 32, 26, 26]
 ┌─┴──────────────────┐
 │ MaxPool 2×2        │
 └─┬──────────────────┘
   │    [B, 32, 13, 13]
 ┌─┴──────────────────┐
 │ Flatten → Linear   │
 └─┬──────────────────┘
   ▼    [B, 10] logits
```
Mermaid version [tested]: `flowchart LR`, nodes like `C1["Conv2d 1→32, k3<br/>[B, 32, 26, 26]"]`, `classDef io` for input/output and `classDef layer` for layers, output as stadium `Y(["Softmax → probs"])`.

**2. Pipeline (ASCII, horizontal)**
```text
[raw text] ──tokenize──▶ [ids] ──embed──▶ [B,T,d] ──encoder×N──▶ [B,T,d] ──head──▶ [B,C]
```
Mermaid: `flowchart LR`, with labelled edges `-->|"tokenize"|`. Use subgraphs for stages ([tested]: `subgraph ENC ["Encoder ×N"]` + `direction TB`, linked as `EMB --> ENC --> OUT`).

**3. Request/response sequence:** use Mermaid `sequenceDiagram` with `autonumber`, `actor U as User`, `B->>+S: POST /login`, `alt valid ... else invalid ... end`, `loop every 15 min`, `Note over B,S: HTTPS only` [tested, OK]. ASCII fallback:
```text
Client                 Server
  │── GET /api ─────────▶│
  │◀──────── 200 JSON ───│
```

**4. State machine:** `stateDiagram-v2` + `direction LR`, `[*] --> Closed`, `Closed --> Listen: passive open`, `note right of Established: data transfer` [tested, OK]. Use ids without spaces.

**5. Loop / cycle:** `flowchart LR` chain plus a labelled back-edge `D -->|"next batch"| A` [tested, OK]. ASCII:
```text
┌─▶ forward ─▶ loss ─▶ backward ─▶ step ─┐
└──────────────── next batch ◀───────────┘
```

**6. 3×3 kernel over a 5×5 image (ASCII)**
```text
 input 5×5 (window at row 0, col 0)      kernel 3×3        output 3×3
 ┌───┬───┬───┬───┬───┐                  ┌───┬───┬───┐     ┌───┬───┬───┐
 │[1]│[1]│[1]│ 0 │ 0 │                  │ 1 │ 0 │ 1 │     │ 4 │ · │ · │
 ├───┼───┼───┼───┼───┤                  ├───┼───┼───┤     ├───┼───┼───┤
 │[0]│[1]│[1]│ 1 │ 0 │        ⊛         │ 0 │ 1 │ 0 │  =  │ · │ · │ · │
 ├───┼───┼───┼───┼───┤                  ├───┼───┼───┤     ├───┼───┼───┤
 │[0]│[0]│[1]│ 1 │ 1 │                  │ 1 │ 0 │ 1 │     │ · │ · │ · │
 ├───┼───┼───┼───┼───┤                  └───┴───┴───┘     └───┴───┴───┘
 │ 0 │ 0 │ 1 │ 1 │ 0 │
 ├───┼───┼───┼───┼───┤   out = (5−3)/1 + 1 = 3   (stride 1, no padding)
 │ 0 │ 1 │ 1 │ 0 │ 0 │   out[0,0] = 1+1+1+1 = 4
 └───┴───┴───┴───┴───┘
```
(`[ ]` marks cells under the window. The dot product here is 1·1+1·0+1·1+0·0+1·1+1·0+0·1+0·0+1·1 = 4.) Mermaid alternative [tested]: `block` + `columns 5` + 25 cells `a1["1"] ...` + `classDef win fill:#ffcc80` on the 9 window cells.

**7. Simple compact matrix (no boxes):**
```text
      ┌         ┐   ┌   ┐   ┌    ┐
      │ 1  2  3 │   │ 1 │   │ 14 │
  A = │ 4  5  6 │ · │ 2 │ = │ 32 │     A: 3×3, x: 3×1, y: 3×1
      │ 7  8  9 │   │ 3 │   │ 50 │
      └         ┘   └   ┘   └    ┘
```

### Gaps
- I found no authoritative (standards-body or major style-guide) source for ASCII diagram conventions. The sources are practitioner guides and tool docs, and they disagree on Unicode vs pure ASCII.
- Box-drawing characters can misalign in fonts with non-uniform glyph widths (e.g. some CJK fallbacks). I didn't test this per font.

## Q4. Table design rules for comparison tables

### Takeaway
Use a table only for real 2-D data (items × ≥2 attributes; a single column should be a list). Put the items being compared in rows and the attributes in columns. Headings go in the first row and first column only, in sentence case. Keep cells short, never leave one empty (write "None"/"—" with meaning), don't merge cells, and don't let symbols or icons alone carry meaning. Introduce each table with a sentence.

### Cited Findings
- Use a table for items with three or more related pieces of data. Use a list for single items and a description list for pairs. "Use tables only to present two-dimensional data". "If you have only one column in your table, turn the table into a list." Single-row tables are usually a poor choice — [Google style: tables](https://developers.google.com/style/tables)
- Don't use tables for page layout, code, or long 1-D lists. Avoid them in the middle of numbered procedures — [Google style: tables](https://developers.google.com/style/tables)
- "Use table headings for the first column and the first row only". Sentence case, concise, with no trailing punctuation — [Google style: tables](https://developers.google.com/style/tables)
- "Don't merge cells". Sort rows logically, or alphabetically if there's no logical order. Split long or complicated tables. "Don't present new information in tables through images or symbols alone." — [Google style: tables](https://developers.google.com/style/tables)
- "Introduce tables with a complete sentence that describes the purpose of the table". Don't put a table mid-sentence. Footnotes go right after the table — [Google style: tables](https://developers.google.com/style/tables)
- GitLab: tables are for "complex information… best described by a matrix". Sentence-case headers. "avoid empty cells", and write **None** instead. Put a `Description` column right-most. Left-align with `:---` in the delimiter row. Don't use shortened delimiters like `|-|-|-|`. Use footnotes only when content can't fit in the cell — [GitLab docs: tables](https://docs.gitlab.com/development/documentation/styleguide/tables/)
- GitLab feature tables use a checkmark icon for yes but the **text** "no", for screen readers — [GitLab docs: tables](https://docs.gitlab.com/development/documentation/styleguide/tables/)
- Tufte's data-ink principle (erase non-data and redundant ink) applies to table rules/borders too — [Stasko Tufte notes](https://faculty.cc.gatech.edu/~stasko/4460/Notes/tufte.pdf)

### Inferences
- Comparison table layout: put the items (e.g. SGD/Adam/RMSProp) in rows and the attributes in columns when items outnumber attributes. Transpose when there are 2–3 items and many attributes (columns = items reads like side-by-side). The first column is the identifier, and the "notes/description" column goes last.
- Keep cells to ≤ ~6 words or a single value/formula. Put units in the header (`Params (M)`), not in each cell. Use consistent types per column (all numbers or all short phrases).
- Use ≤ ~6 columns so Markdown tables stay readable in narrow/mobile views. If it's wider, split it into two tables (Google: split long/complicated tables).
- Use "Yes/No" or ✓/✗ **plus** text where meaning matters. Never use colour or emoji alone.
- In Markdown, `|` inside a cell must be escaped as `\|`. Inline code in cells is fine. Keep line breaks out of cells, because GFM tables are single-line per row (consistent with Google's "use p elements not br" for HTML).

### Gaps
- Neither style guide gives a numeric max for cell length or column count. The numbers above are heuristics.
- I didn't find an empirical study on rows=items vs rows=attributes orientation. That recommendation is a reasoned convention.
