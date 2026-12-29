# Match every diagram to its idea's shape

The best explainers share one discipline: **the drawing has the same structure as the idea**. A process becomes a left-to-right chain, an architecture becomes nested boxes you open one level at a time, a recurrent loop is unrolled into copies, a comparison becomes panels on the same scale, and a probability becomes area. Tversky and colleagues call this the **congruence principle** ([Tversky et al. 2002](https://www.uky.edu/~gmswan3/575/Tversky_2002.pdf)). Around that core, 3Blue1Brown, Jay Alammar, colah, CS231n, Distill and BetterExplained reuse a small set of devices: one colour per variable, the tensor shape written beside each arrow, a black box zoomed open step by step, tiny worked numbers, the same figure repeated with only the active part highlighted, and an analogy before the formula. Learning science backs the parts of this that carry over to static notes. Explanatory graphics paired with words help novices a lot. Labels placed on the figure beat separate captions (**spatial contiguity d ≈ 0.63–1.10**). Cutting decoration helps (**coherence d ≈ 0.86**). For memory, **retrieval practice and spacing** are the only techniques rated high-utility. Concept maps (especially ones learners build, **g = 0.72**) and matrix tables do well for relationships. Classic mnemonics are narrow tools for arbitrary lists. For text formats, Mermaid on mermaid.ink (v12.2.0) renders every diagram type a note-writer needs. Several syntax mistakes, though, render with **wrong text and no error**, so the writer has to write defensively and check the output.

## The picture copies the concept's topology

Look at how the named explainers draw each kind of content and a consistent mapping appears. **Mechanisms** are shown as numbered step frames rather than one crowded figure. Alammar walks self-attention through a "first step" to a "sixth step", one figure each, before giving the matrix formula ([Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)). Colah draws the full LSTM cell once, then redraws it four times, highlighting only the forget gate, the input gate, the cell update and the output gate in turn ([Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)). Tversky's group gives the reason this beats animation: people understand events "as sequences of discrete steps", so a series of static frames matches how the mind breaks events up ([Tversky et al. 2002](https://www.uky.edu/~gmswan3/575/Tversky_2002.pdf)).

**Step-by-step propagation** gets a circuit with numbers on the wires. CS231n draws backprop as gates (+, ×, max) with forward values in green and gradients in red. It runs one tiny example: f = (x+y)z with x = −2, y = 5, z = −4 gives q = 3 and f = −12 going forward, and ∂f/∂x = ∂f/∂y = −4 going back ([CS231n backprop](https://cs231n.github.io/optimization-2/)). It then turns gate behaviour into rules worth remembering: add passes the gradient through, max routes it to the larger input, multiply swaps the inputs and scales them. 3Blue1Brown first cuts the network to **one neuron per layer**, draws a dependency tree from w, a and b up to the cost, and only then adds the j, k indices, warning that the layer superscripts "are not exponents" ([3Blue1Brown](https://www.3blue1brown.com/lessons/backpropagation-calculus)).

**Architectures** use progressive zoom. Alammar's Transformer starts as "a single black box", then becomes encoder and decoder, then stacks, then the two sub-layers of one encoder. His GPT-2 post labels its figures "zooming in" ([Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)). CS231n compresses a whole CNN family into one text line, `INPUT -> [[CONV -> RELU]*N -> POOL?]*M -> [FC -> RELU]*K -> FC` ([CS231n ConvNets](https://cs231n.github.io/convolutional-networks/)), which suits compact notes very well. **Recurrence** is unrolled into "multiple copies of the same network, each passing a message to a successor" ([colah](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)).

**Data shapes** are always written down. CS231n puts bracketed shapes beside each volume ([32x32x3], 224x224x64 → 112x112x64 after pooling). It summarises VGGNet as a layer table of output shape, memory and weights, which ends with about **138M parameters and ~93MB per image** ([CS231n ConvNets](https://cs231n.github.io/convolutional-networks/)). Alammar draws vectors as rows of boxes that are deliberately not to scale (a 512-d embedding is "4 boxes") and says so ([Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)). **Quantities and probability** become area: colah's unit square shows independence as straight dividing lines and correlation as cells that "swell" ([Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)). **Comparisons** become small multiples on shared axes. Distill's momentum article places the convergence rates of gradient descent and momentum side by side ([Distill: Momentum](https://distill.pub/2017/momentum/)), and Pew insists on the same colours and axis ranges in every panel ([Pew](https://www.pewresearch.org/decoded/2018/12/20/how-pew-research-center-uses-small-multiple-charts/)). **Cycles** become loops: BetterExplained explains i as four quarter-turns, 1 → i → −1 → −i → 1 ([BetterExplained ADEPT](https://betterexplained.com/articles/adept-method/)). For **quantitative relationships**, the FT Visual Vocabulary maps deviation to diverging bars, change over time to line charts, part-to-whole to stacked bars or treemaps, and flow to Sankey diagrams ([FT Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/README.md)).

The research found no primary exemplars from these explainers for **hierarchies, timelines or cause-effect chains**. The mappings below for those rows (tree or mind map, time axis, labelled causal arrows) come from the congruence principle and from concept-map research, not from observed explainer practice.

| Content type | Visual form | How to draw it in text |
|---|---|---|
| Mechanism / process | Numbered steps, one frame per step, same base drawing | `flowchart LR`, ≤ 6 steps; repeat with a highlight class for "focus" frames |
| Forward pass / backprop | Circuit with values on wires | `flowchart LR` with values in edge labels; one numeric worked example |
| Architecture | Black box → zoom one level per figure | Overview `flowchart LR` + one `subgraph` per zoomed block; CS231n-style text chain |
| Recurrence / loop | Unrolled copies | Repeated nodes `h0 → h1 → h2` with the shared cell named |
| Tensor shapes / data flow | Shape beside every arrow; layer table | `<br/>[B, C, H, W]` under each node label; table of layer, shape, params |
| Operation on data (conv, mask) | Small numeric grid with a highlighted window | ASCII box grid or Mermaid `block` with `columns N` |
| Comparison / before-after | Side-by-side panels, same scale | Table (items × attributes), or two subgraphs joined by "change" edge |
| Hierarchy / taxonomy | Tree or mind map | `mindmap` (≤ 3 levels) or `flowchart TD` |
| Cycle | Circular arrows, labelled stages | `flowchart LR` with dotted labelled back-edge |
| Cause-effect | Arrows with verbs (concept-map propositions) | `flowchart TD`, every edge labelled with a verb |
| Timeline | Time axis | `timeline`, no `:` inside event text |
| Actors exchanging messages | Swimlanes over time | `sequenceDiagram` with `autonumber` |
| States and transitions | State machine | `stateDiagram-v2`, event on every transition |

## Eight devices recur across every exemplary explainer

The same toolkit appears again and again. First, **one colour per variable or role, kept fixed**: 3Blue1Brown always colours the cost red, weights blue and biases pink ([3Blue1Brown](https://www.3blue1brown.com/lessons/backpropagation-calculus)), and CS231n's convolution demo always shows input in blue, weights in red and output in green ([CS231n](https://cs231n.github.io/convolutional-networks/)). Second, a **legend for every glyph**: colah fixes yellow box = learned layer, pink circle = pointwise op, merging lines = concatenation, forking = copy ([colah](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)). Third, **toy-sized concrete numbers**. Alammar uses a 4-token block, a 6-word vocabulary he calls "oversimplified", and attention weights such as "it" attending 50% to "robot" ([Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)). Fourth, **an analogy before the formalism**. Alammar presents attention as a filing cabinet with sticky-note queries, folder-label keys and folder-content values, and BetterExplained's ADEPT order is Analogy, Diagram, Example, Plain English, Technical ([BetterExplained ADEPT](https://betterexplained.com/articles/adept-method/)). The others are progressive zoom, focus frames, small multiples and **re-slicing one picture into two views**, as when colah's single square shows both P(X)P(Y|X) and P(Y)P(X|Y) ([Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)).

What these explainers leave out matters as much. Alammar shows attention heads one at a time because putting them all together is "harder to interpret". He also flags what he omitted, e.g. "(Not shown: A bias vector)" ([Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)). Colah throws out a naive joint-distribution grid because it "isn't very useful for understanding what's going on" ([Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)). Olah and Carter state the underlying view: "abstractions and notation are the user interface of research", and good explanations often involve "transforming the idea" rather than transcribing it ([Distill: Research Debt](https://distill.pub/2017/research-debt/)). Interactive devices such as sliders and scrollytelling do not carry over to static notes. Their static stand-ins are small multiples at a few chosen parameter values and numbered step frames ([Distill 2020](https://distill.pub/2020/communicating-with-interactive-articles/)).

## Integrated explanatory visuals help novices; decoration and separation hurt

The multimedia principle, that people learn more from words plus graphics than from words alone, has some of the largest effects in instructional research. Mayer reports a median **d = 1.35 to 1.67** depending on the edition ([Mayer 2017 record](https://infoguides.pepperdine.edu/COM408_triviza); [Cambridge Handbook](https://assets.cambridge.org/052183/8738/excerpt/0521838738_excerpt.htm)). Those numbers should be discounted. They come mostly from short lab lessons with immediate tests, and a corpus-wide meta-analysis reportedly found **g ≈ 0.37**, with effects shrinking over time. That attribution could not be fully verified ([NSF PAR record](https://par.nsf.gov/biblio/10637927)). The honest expectation for real notes is a moderate benefit, and only when three conditions hold. The graphic must **explain** (show structure, process or relation), the learner must be a **novice**, and words and picture must be **physically integrated** ([Chartered College](https://my.chartered.college/?p=6958)).

The principles that apply directly to static notes all have solid effects. **Coherence** (cut extraneous material) has a median d = 0.86, positive in 23 of 23 tests. **Spatial contiguity** (labels on the figure, explanation beside the step) has d = 1.10 in Mayer's table. **Segmenting** has d = 0.77, **pre-training** (name the parts before explaining how they interact) d = 0.75, and **signaling** (headings, bold, arrows, colour) a smaller but consistent d = 0.41 ([Chartered College](https://my.chartered.college/?p=6958)). Independent meta-analyses back contiguity: Ginns found **d = 0.85** across 50 studies, with larger gains for complex material, and Schroeder and Cenkci found **g = 0.63** across 58 comparisons ([Beege et al. 2019](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2019.00086/pdf)). Cognitive load theory explains why these work: working memory is small, so layout that forces the reader to match a separate legend or a figure on another page wastes capacity that should go to the content itself ([Wikipedia: Split-attention effect](https://Www.Wikipedia.org/wiki/Split-attention_effect)).

There is one caveat that matters for design. Under the **expertise reversal effect**, support that helps novices (worked steps, redundant labels, integrated explanations) can become neutral or harmful for advanced readers ([Kalyuga 2007](https://www.uky.edu/~gmswan3/EDC608/Kalyuga2007_Article_ExpertiseReversalEffectAndItsI.pdf)). Notes therefore work best in layers: a full explained layer for first learning and a compact cheat-sheet layer for review. Other formats have support too. **Worked examples** have a medium effect in mathematics (**g = 0.48**), and correct-only examples beat erroneous ones for beginners ([Barbieri et al. 2023](https://link.springer.com/content/pdf/10.1007/s10648-023-09745-1.pdf)). **Matrix (table) notes** beat outlines and plain text for learning relationships in Kiewra's studies ([Kiewra et al.](https://doi.org/10.1023/A:1003270723360)). **Analogies** help only when supported visually: Richland and colleagues found that Hong Kong and Japanese teachers kept the source analogy visible and mapped it to the target with diagrams and gestures, while US teachers used analogies just as often with less of this support ([Richland et al. 2007](https://pubmed.ncbi.nlm.nih.gov/17525320)). **Concreteness fading** (concrete instance, then simplified diagram, then formal symbol) has promising but less quantified support ([arXiv review citing Fyfe et al.](https://arxiv.org/pdf/2504.14562)). One popular idea can be dropped entirely. Matching material to "visual learners" has **no adequate evidence base** ([Pashler et al. 2008](https://pubmed.ncbi.nlm.nih.gov/26162104/)). Visuals help because the content is spatial or relational, not because the reader has a style.

## Retrieval beats every mnemonic, but mnemonics own arbitrary lists

Dunlosky's review of ten study techniques rated only two **high utility**: practice testing and distributed practice. Elaborative interrogation, self-explanation and interleaving were rated moderate. Summarising, highlighting, rereading, the keyword mnemonic and imagery-for-text were rated **low** ([Dunlosky et al. 2013](https://www.pubmed.gov/26173288/)). The testing effect is large and durable. In Roediger and Karpicke's study, students who repeatedly tested themselves recalled **61% vs 40%** after a week compared with students who restudied, and restudying raised confidence without raising retention ([WashU release](https://source.washu.edu/2006/03/repeated-testtaking-better-for-retention-than-repeated-studying-research-shows/)). A meta-analysis of 272 effect sizes found practice tests beat restudy in classrooms as well as labs, with bigger benefits after delays longer than a day ([Adesope et al. 2017](https://education.wsu.edu/documents/2018/01/rethinking-use-tests.pdf/)). For spacing, Cepeda's study of more than 1,350 participants put the best review gap at about **20–40% of a one-week retention interval, falling to 5–10% for a year** ([Cepeda et al. 2008](https://pubmed.ncbi.nlm.nih.gov/19076480/)). Self-test questions and a review-schedule line are therefore the highest-value, lowest-cost addition to any note.

Among visual organisers, **concept maps** (Novak) beat mind maps (Buzan) because every link carries a verb, which turns each connection into a proposition ("sigmoid —saturates, causing→ vanishing gradients") and forces elaboration ([Novak, MSU](https://cf.psl.msu.edu/ctools/novak.html)). A meta-analysis of 142 effect sizes found **g = 0.58** overall, with **g = 0.72 for building maps vs 0.43 for studying given ones** ([Schroeder et al. 2017](https://link.springer.com/doi/10.1007/s10648-017-9403-9)). Mind maps, radial with unlabelled branches from one centre, rest on one small trial: 50 medical students showed a recall gain at one week, alongside lower motivation ([Farrand et al. 2002](https://pubmed.ncbi.nlm.nih.gov/12028392/)). Mind maps work well as one-topic overviews and recall cues. They do not show relationships. **Comparison tables and contrast pairs** draw support from the case-comparison meta-analysis (57 experiments, medium effect), which found that stating the principle **after** the comparison helped ([Alfieri et al. 2013](https://www.lrdc.pitt.edu/Schunn/papers/ContrastingCasesMeta-AlfieriEtAl2013.pdf)).

Classic mnemonics are narrow tools. The **method of loci** has the strongest evidence: a meta-analysis of 13 RCTs found **g = 0.65**, though the studies carry risk-of-bias concerns ([PMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12514325/)), and trained novices kept their gains at **four months** ([Dresler et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5439266)). The **keyword method** gets items in quickly but was rated low utility, and in one study it was forgotten faster than rote rehearsal ([Wang et al. 1992](https://stars.library.ucf.edu/facultybib1990/601)). **Chunking** rests on firm theory. Working memory holds about **4 chunks**, not Miller's 7±2, and recoding items into meaningful groups raises effective capacity ([Cowan 2001](https://pubmed.ncbi.nlm.nih.gov/11515286/)). Turning a list into a story improved delayed, cumulative recall in a classic study ([Bower & Clark 1969](https://link.springer.com/article/10.3758/BF03329666)). **Acronyms and acrostics** such as the OSI acrostic "Please Do Not Throw Sausage Pizza Away" ([Network World](https://networkworld.com/article/3239677/the-osi-model-explained-and-how-to-easily-remember-its-7-layers.html)) are used almost everywhere but have little modern controlled evidence. "Low utility" in Dunlosky means low *general* utility. A mnemonic for an arbitrary ordered list is a legitimate narrow use, and it should sit beside the explanation, never replace it.

| Technique | Use it when the content is | Evidence |
|---|---|---|
| Self-test Q&A + review schedule | Anything; especially "why/how" | Strong |
| Concept map (verb-labelled arrows) | Causes, relations, systems | Moderate–strong (g 0.72 build / 0.43 study) |
| Comparison table + "principle" line | Confusable siblings, categories | Moderate (medium effect) |
| Mind map | One-topic overview, recall cue | Weak (one small RCT) |
| Chunking into 3–5 labelled groups | Long lists, numbers, codes | Strong theory |
| Acrostic / peg / loci | Ordered lists (acrostic ≤ 8 items; loci for long) | Loci moderate–strong; acrostic practitioner-only |
| Acronym | Unordered fixed set whose letters form a word | Practitioner-only |
| Keyword image | Term-to-meaning vocabulary | Weak; pair with spaced retrieval |
| Story chain | Sequence of unrelated items | Moderate (delayed recall) |
| Contrast pair / one-line hook | Twin concepts (precision/recall) | Moderate via comparison; hooks practitioner-only |

## Text diagrams fail silently unless written defensively

On 2026-12-16 the research team ran about 90 test diagrams against mermaid.ink, and I re-ran the ten templates below. The server reported **Mermaid v12.2.0**, while the docs site shows 12.4.1 and lists 33 diagram types ([Mermaid intro](https://mermaid.js.org/intro/); [mermaid.ink](https://mermaid.ink)). Everything a note-writer needs rendered: `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `mindmap`, `timeline`, `block` (and the older `block-beta`), `xychart`, `sankey`, `packet` and `quadrantChart`. Older embedded renderers such as some Obsidian builds fail on newer keywords ([Obsidian forum](https://forum.obsidian.md/t/mermaid-block-diagram-issue/78454)). The endpoints are `/img/` (raster, `?type=png`), `/svg/` and `/pdf/`, taking URL-safe base64 of the raw code or a `pako:` compressed string. The pako form makes URLs 20–35% shorter for diagrams over about 250 characters, and very long URLs can hit HTTP 431 ([mermaid.ink GitHub](https://github.com/jihchi/mermaid.ink)). A syntax error returns **HTTP 400** with the parser message. During testing, **HTTP 520 and 503** also appeared for valid diagrams that rendered fine on retry, so a 5xx means retry, not fix.

The serious risk is silent corruption. Unquoted parentheses, brackets, braces, pipes, a leading `/`, a lowercase `end` node, and end-of-line `%%` comments all fail loudly. Several other mistakes return 200 with wrong text. In a mindmap, the line `Conv (3x3)` renders as just "3x3". In a timeline, `2017 : Paper: Attention` splits into two events. In a sequence diagram, `#` truncates a message, so `item #1 done` shows only "item". A state id with spaces garbles into separate words. Raw inner quotes vanish ([Mermaid flowchart docs](https://mermaid.js.org/syntax/flowchart.html); [mermaid.ink](https://mermaid.ink)). One quoting discipline prevents every observed failure: short alphanumeric ids, every label in `"..."`, entity codes `#quot;` `#59;` `#35;` for quotes, semicolons and hashes, comments on their own line, and no colons in timeline events. Layout has its own trap. A subgraph's `direction` is ignored whenever its inner nodes link outside it, so link the subgraph id instead ([Mermaid flowchart](https://mermaid.js.org/syntax/flowchart.html)). Long labels wrap at about 200 px, so put line breaks in yourself with `<br/>`.

Style guides add the readability rules. The C4 checklist asks for a title, a legend for every colour, shape and line style, and a label on every arrow that matches its direction ([C4 checklist](https://c4model.com/diagrams/checklist)). Google asks writers to introduce every diagram and table with a complete sentence and to keep text as text ([Google style: images](https://developers.google.com/style/images?authuser=3)). Tufte's data-ink rule rules out decoration ([Tufte notes](https://faculty.cc.gatech.edu/~stasko/4460/Notes/tufte.pdf)). For tables, Google and GitLab agree. Use them only for true two-dimensional data: a one-column table should be a list. Put headings only in the first row and column. Don't merge cells. Write "None" instead of leaving a cell empty. Never let a symbol or colour carry meaning on its own ([Google style: tables](https://developers.google.com/style/tables); [GitLab tables](https://docs.gitlab.com/development/documentation/styleguide/tables/)). ASCII diagrams belong in a fenced `text` block with a single character set, since mixing ASCII and Unicode box-drawing on a line breaks alignment ([skills.lc box drawing](https://skills.lc/andredezzy/maccing/unicode-box-drawing)). Misalignment is the most common failure in machine-generated ASCII art ([ascfix](https://docs.rs/crate/ascfix/latest)). ASCII earns its place where Mermaid is weak: numeric grids, sliding windows, matrices and memory layouts.

Some limits are worth stating plainly. No source gives an empirical maximum for nodes per diagram or characters per label. The "5–12 nodes" and "≤ 25 characters per line" figures below are practitioner heuristics drawn from C4 scoping and Mermaid's edge limits, not research findings.

## Conclusion

The research shifts the goal of a visual note. The aim is not "add a diagram" but "**find the shape of the idea and draw only that**". Many diagrams that look good fail on congruence: a flowchart for a hierarchy, a mind map for causal relations, one dense figure where four focus frames would do. The evidence also points to a division of labour that most note-writers get backwards. Visuals and tables do the *encoding* (understanding structure). Self-tests and spacing do the *retaining*. Mnemonics are a small patch for arbitrary lists. A note with a perfect diagram and no retrieval questions gives up the strongest effect in the literature.

For an AI note-writer, the most actionable finding is about verification rather than design. Mermaid's silent corruptions mean a rendered image is no proof of a correct one. The writer should treat quoting as mandatory, keep labels short and checkable, and compare rendered text with intended text. The layered-note pattern (full explained layer plus compact review layer plus self-test) is the cleanest way to serve beginners without burdening returning readers, given the expertise reversal effect.

## Rules a note-writer can apply

**A. Choose the visual by the shape of the content**

1. Before drawing, name the content's shape: sequence, containment, loop, hierarchy, cause-effect, comparison, quantity, time, actors-over-time or states. Pick the form from the table in the first section. If the diagram's topology doesn't match the concept's, choose another form.
2. Use a visual only when the content is spatial, causal, relational, sequential or comparative. Leave definitions and isolated facts as text.
3. Comparisons of 2+ items on 2+ attributes always go in a table, with items in rows and attributes in columns (transpose for 2–3 items with many attributes). Add a one-line "Principle:" takeaway under it.
4. Cause-effect and "how ideas relate": concept-map style, with a verb on every arrow. Overviews of one topic: mind map, at most 3 levels and about 7 children per node.
5. Architectures: give one overview diagram first, then one zoomed diagram per block. Add a one-line text chain like `INPUT -> [CONV -> RELU]*2 -> POOL -> FC`.
6. Processes with more than about 6 steps, or mechanisms with interacting parts: split into numbered frames, or repeat the base diagram with only the active step highlighted.
7. Data flow: write the shape on every node or arrow (`[B, T, d]`). For operations on data (convolution, masking), use a small numeric grid with the window marked.

**B. Explain the way the best explainers do**

8. Order: analogy, then diagram, then tiny worked example, then plain-English rule, then formal statement (ADEPT). Show the analogy's source and target side by side and say where it breaks down.
9. Shrink to toy size (one neuron per layer, 4 tokens, a 5×5 grid) and say so. Flag anything omitted ("bias not shown").
10. Give one concrete numeric example per mechanism, with real numbers on the wires.
11. Assign one colour per role (at most 3–4 classes) and keep it across every diagram in the note. Add a legend line under any diagram that uses colour, shape or dashed lines.
12. Put labels on the diagram and the explanation directly beside it. Never write "see figure below" from far away. Introduce each diagram with one sentence, then don't repeat in prose what the diagram already shows.
13. Before any topic with many interacting parts, give a short labelled "key parts" list (pre-training).
14. No decorative icons, emoji or clip-art. Every mark must carry meaning.

**C. Build memory in**

15. End every section with 3–5 self-test questions (free recall, "why/how", "draw the diagram from memory"), answers hidden or placed separately. This is mandatory, not optional.
16. Add a review line, e.g. `Review: +1d, +3d, +7d, +21d`. Make the first gap about 10–20% of the time until the exam.
17. Use mnemonics only for arbitrary items, and always next to the explanation. Ordered list ≤ 8 items: acrostic with bolded initials. Long ordered list: loci (`room → image`). Unordered fixed set: acronym if a word falls out, otherwise chunk into 3–5 labelled groups. Vocabulary: `term → sound-alike → image → meaning`, plus a flashcard.
18. Confusable twins get a contrast pair with matching cues ("**P**recision = of what I **P**redicted…; **R**ecall = of what is **R**eally positive…").
19. Leave one "complete the map" or "redraw it yourself" prompt per major topic, because building beats viewing (g 0.72 vs 0.43).
20. Layer the note: full explanations for first learning, then a compact cheat-sheet block for review. The cheat sheet is a retrieval target: cover it and reproduce it.

**D. Mermaid syntax rules (tested on mermaid.ink v12.2.0)**

21. Node ids: short alphanumeric (`c1`, `enc`). Never use `end`, `class`, `style`, `subgraph`, `graph`, `direction`, `click` as ids. Don't start an id with `o` or `x` right after `---`.
22. Quote every label: `id["..."]`, edge labels `-->|"..."|`, mindmap nodes `id["..."]`. Quoted labels safely hold `( ) [ ] { } | : ; # , * = > → × σ ²`.
23. Inside labels, write a double quote as `#quot;`. In sequence messages, write `;` as `#59;` and `#` as `#35;`; an unescaped `#` silently truncates the message.
24. Put `%%` comments on their own line only. One statement per line. Put the `classDef`/`class` block at the end.
25. Timeline events must not contain `:`; use `–` or `→`. Mindmap: indent with consistent spaces, and quote any node containing brackets or parentheses, or it silently loses text.
26. State diagrams: ids without spaces (`SynRcvd`), descriptions after the colon on transitions.
27. Break lines with `<br/>`; keep labels to 1–4 words and ≤ 25 characters per line. Put the shape on the second line.
28. To keep a subgraph's inner `direction`, link the subgraph id (`EMB --> ENC --> OUT`), not its inner nodes.
29. Use `LR` for chains of ≤ 6 steps and `TD` for hierarchies, decision trees and longer chains. Keep diagrams to 5–12 nodes (hard cap ~20); split into overview plus detail beyond that.
30. Line styles: solid `-->` = main flow, dotted `-.->` = feedback, optional or next-iteration, thick `==>` = critical path. State this in the legend.
31. Render via `https://mermaid.ink/img/<urlsafe-base64>?type=png` (or `/svg/`). Use `pako:` encoding for long diagrams. HTTP 400 = syntax error, so read the message and fix. HTTP 5xx = server hiccup, so retry. After a 200, check the rendered labels against the intended labels.

**E. ASCII and table rules**

32. Put ASCII art in a fenced `text` block. Use spaces only, no tabs. Use one character set per diagram (pure `+-|>v` or Unicode `┌─┐│└┘├┤ → ▼`, never mixed on a line). Make every box in a column the same width, compute widths from the longest label, and keep lines ≤ 80 characters. Use ASCII for grids, matrices, sliding windows and memory layouts.
33. Tables: use them only for 2-D data. Sentence-case headers in the first row only. Cells ≤ ~6 words or one value. Units in the header (`Params (M)`). ≤ 6 columns, otherwise split. Write "None" instead of leaving a cell blank. Pair ✓/✗ with text. Escape `|` in cells as `\|`. Introduce each table with a sentence.

**F. Ready-to-use templates (each rendered HTTP 200 with correct labels on mermaid.ink, 2026-12-16)**

Layer pipeline with tensor shapes and a colour legend:

```mermaid
flowchart LR
  x["Input image<br/>[B, 3, 224, 224]"] -->|"convolve"| c1["Conv 3x3 + ReLU<br/>[B, 64, 224, 224]"]
  c1 -->|"downsample"| p1["MaxPool 2x2<br/>[B, 64, 112, 112]"]
  p1 -->|"flatten"| fc["Linear<br/>[B, 10]"]
  fc --> y(["Softmax → class probs"])
  classDef io fill:#e3f2fd,stroke:#1565c0
  classDef layer fill:#fff3e0,stroke:#ef6c00
  class x,y io
  class c1,p1,fc layer
```
Legend: blue = data in/out, orange = layer.

Architecture with one block zoomed in:

```mermaid
flowchart LR
  inp["Tokens"] --> EMB["Embedding + position<br/>[B, T, d]"]
  EMB --> ENC
  subgraph ENC ["Encoder block ×N (zoomed in)"]
    direction TB
    att["Multi-head self-attention"] --> an1["Add & Norm"]
    an1 --> ff["Feed-forward"]
    ff --> an2["Add & Norm"]
  end
  ENC --> OUT["Output head<br/>[B, T, vocab]"]
```

Cycle with labelled back-edge:

```mermaid
flowchart LR
  f["1. Forward pass"] -->|"predictions"| l["2. Compute loss"]
  l -->|"loss value"| b["3. Backward pass"]
  b -->|"gradients"| s["4. Update weights"]
  s -.->|"next batch"| f
```

Cause-effect concept map (verb on every arrow):

```mermaid
flowchart TD
  sig["Sigmoid activation"] -->|"saturates, causing"| vg["Vanishing gradients"]
  vg -->|"slows"| lr["Learning in early layers"]
  relu["ReLU activation"] -->|"prevents"| vg
  res["Residual connections"] -->|"also reduce"| vg
```

Before/after comparison:

```mermaid
flowchart LR
  subgraph A ["Before: plain SGD"]
    direction TB
    a1["Step uses current gradient only"] --> a2["Zig-zags in narrow valleys"]
  end
  subgraph B ["After: SGD + momentum"]
    direction TB
    b1["Step uses running average of gradients"] --> b2["Smooths zig-zag, faster descent"]
  end
  A -->|"add velocity term"| B
```

Hierarchy mind map:

```mermaid
mindmap
  root(("Regularisation"))
    pen["Penalty terms"]
      l1["L1: sparse weights"]
      l2["L2: small weights"]
    noise["Noise injection"]
      drop["Dropout"]
      aug["Data augmentation"]
    stop["Early stopping"]
```

Timeline (no colons inside events):

```mermaid
timeline
  title Milestones in neural sequence models
  1997 : LSTM introduced
  2014 : Seq2seq with RNNs
       : Attention added to RNNs
  2017 : Transformer – attention only
  2018 : BERT and GPT-1
```

Actors over time:

```mermaid
sequenceDiagram
  autonumber
  actor U as User
  participant B as Browser
  participant S as Server
  U->>B: Enter credentials
  B->>+S: POST /login
  alt valid
    S-->>B: 200 + session cookie
  else invalid
    S-->>B: 401 error
  end
  deactivate S
  Note over B,S: HTTPS only
```

State machine:

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Closed
  Closed --> Listen: passive open
  Listen --> SynRcvd: receive SYN
  SynRcvd --> Established: receive ACK
  Established --> Closed: close
```

Grid with highlighted window (convolution, attention mask, memory):

```mermaid
block
  columns 5
  a1["1"] a2["1"] a3["1"] a4["0"] a5["0"]
  b1["0"] b2["1"] b3["1"] b4["1"] b5["0"]
  c1["0"] c2["0"] c3["1"] c4["1"] c5["1"]
  classDef win fill:#ffcc80,stroke:#e65100
  class a1,a2,a3,b1,b2,b3,c1,c2,c3 win
```

ASCII layer stack, for places where Mermaid won't render:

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
   ▼    [B, 32, 13, 13]
```
