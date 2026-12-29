# Visual explanation techniques for notes: diagram type by content type

Scope note: Most explainer pages were read as text (captions, alt text, prose). The fetch tool could not see the images, so claims about figures rest on what the authors say about them. Where a common belief about a figure could not be confirmed from the text, it is listed under Gaps.

## Q1. Which visual form do exemplary explainers use for each content type? (mechanisms, propagation, architectures, tensor shapes, comparisons, hierarchies, cycles, cause-effect, timelines, state changes, before/after)

### Takeaway
The best explainers match the diagram's structure to the content's structure (Tversky's "congruence"). A process becomes a left-to-right chain of gates or blocks with values on the wires. An architecture becomes a black box that is opened one level at a time. Tensors become rows of cells with the shape written in brackets. A comparison becomes two panels on the same axes. A probability becomes area. A repeated or recurrent process is "unrolled" into copies. A sequence of events is better shown as discrete static steps than as one continuous animation.

### Cited Findings
**Mechanisms and processes (what happens after what)**
- Jay Alammar presents self-attention as numbered steps, "first step" through "sixth step", with one figure per step: scores, then softmax, then weighted sum. He then gives the whole matrix form as one formula figure. Decoding is shown as an animated GIF, one frame per time step. — [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- Colah draws the LSTM once as a full cell, then repeats the same full drawing four times with one part emphasised in each: forget gate, input gate, cell-state update, output gate. The figure files are named `LSTM3-focus-f/i/C/o`. — [Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)
- Tversky, Morrison and Betrancourt state the Congruence principle: a graphic's content and format should match the content and format of the concepts it conveys. They also argue that animation of events often fails because events "are conceived of as sequences of discrete steps", which supports sequences of static step frames. — [Tversky et al. 2002 (PDF)](https://www.uky.edu/~gmswan3/575/Tversky_2002.pdf); abstract-level, see Gaps

**Step-by-step propagation (forward pass and backprop)**
- CS231n draws backprop as a "circuit". Each gate (+, *, max, exp, 1/x) is a node. Forward values are shown in green and gradients in red, so each wire carries a pair of numbers. — [CS231n Backprop notes](https://cs231n.github.io/optimization-2/)
- CS231n uses one-number worked examples. For f = (x+y)z with x=-2, y=5, z=-4, the forward pass gives q=3 and f=-12. The backward pass gives dz=3, dq=-4 and dx=dy=-4. A sigmoid gate with input 1.0 outputs 0.73 and has local gradient (1-0.73)*0.73 ≈ 0.2. — [CS231n](https://cs231n.github.io/optimization-2/)
- CS231n turns gate behaviour into reusable patterns. The add gate passes the gradient through unchanged. The max gate routes the gradient to the larger input. The multiply gate swaps its inputs and scales them by the upstream gradient. In the example, x gets -8.00 = -4.00 × 2.00. — [CS231n](https://cs231n.github.io/optimization-2/)
- 3Blue1Brown first reduces the network to one neuron per layer: 3 weights and 3 biases. It then draws a dependency tree from w, a^(L-1) and b to z, a and the cost C, and extends the tree upward for earlier layers. Each variable gets "its own little number line". A partial derivative is read as a "nudge" ratio. The chain rule is split into 3 ratios. — [3Blue1Brown, Backpropagation calculus](https://www.3blue1brown.com/lessons/backpropagation-calculus)
- When moving to many neurons, 3Blue1Brown adds subscripts j and k for neuron indices and keeps superscript (L) for the layer. The text says explicitly that these are "*not* exponents". Paths that reach the cost are summed. — [3Blue1Brown](https://www.3blue1brown.com/lessons/backpropagation-calculus)

**Architectures (layers, blocks)**
- Alammar uses progressive zoom. The Transformer starts as "a single black box", then becomes encoder and decoder components, then stacks, then the 2 sub-layers inside one encoder. In his words, "we will attempt to oversimplify things a bit and introduce the concepts one by one." — [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- In GPT-2 the zoom goes from the whole model to one block to one self-attention head. Alammar labels these figures "zooming in" when a vector needs more boxes. — [Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- Colah's LSTM legend: yellow boxes are learned NN layers and pink circles are pointwise operations. Merging lines mean concatenation, forking lines mean copy, and every line carries a whole vector. — [Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)
- Colah handles recurrence by unrolling it into "multiple copies of the same network, each passing a message to a successor". — [Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)
- CS231n writes architectures as text chains, for example INPUT -> CONV -> RELU -> POOL -> FC. The general pattern is `INPUT -> [[CONV -> RELU]*N -> POOL?]*M -> [FC -> RELU]*K -> FC`. — [CS231n ConvNets](https://cs231n.github.io/convolutional-networks/)

**Data shapes and tensor flow**
- CS231n draws activations as 3D volumes (width × height × depth). The input image is a red volume of depth 3, and a "depth column" is the stack of neurons that see the same region. Shapes are written in brackets, for example [32x32x3] and [227x227x3]. — [CS231n ConvNets](https://cs231n.github.io/convolutional-networks/)
- The CS231n convolution demo shows actual numbers. Input is blue, weights are red and output is green, with depth slices stacked in rows. The highlighted input window is multiplied elementwise by the filter, summed and offset by the bias to fill one output cell. The parameters are W=5, F=3, S=2, P=1, K=2. — [CS231n](https://cs231n.github.io/convolutional-networks/)
- The CS231n pooling figure shows the shape change as 224x224x64 → 112x112x64, with depth preserved. — [CS231n](https://cs231n.github.io/convolutional-networks/)
- CS231n uses a layer-by-layer table for VGGNet. Each row gives the layer, its output shape, memory and weights, for example CONV3-64 [224x224x64] with weights (3*3*3)*64 = 1,728. Totals come last: about 93MB per image and 138M parameters, most of them in the first FC layer. — [CS231n](https://cs231n.github.io/convolutional-networks/)
- Alammar draws vectors as rows of boxes but not to scale. A 512-dimensional embedding is "4 boxes" and a 64-dimensional Q/K/V vector is "3 boxes". A matrix is drawn with one row per word. — [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- In GPT-2, Alammar puts sizes in prose and captions rather than in the image, for example 768 per token and 768*4 = 3072 FFN units. Omissions are flagged, for example "(Not shown: A bias vector)". — [Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- Alammar draws attention masking as a triangle laid over the score matrix, with masked cells set to -infinity (about -1 billion in GPT-2). Normal and masked self-attention are shown side by side. — [Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)

**Probability and quantities (area encodings)**
- Colah draws a joint distribution as a unit square in which area equals probability. Independence appears as straight dividing lines ("That's what independence looks like!"). Under correlation some cells "swell" and others shrink. Slicing the same square the other way shows marginal × conditional. — [Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)
- Colah shows entropy as area: probability on the vertical axis, code length on the horizontal axis, and average message length as the area. H(X), H(Y) and H(X,Y) are drawn as overlapping bars, so "you can read the inequality... right off" the diagram. — [Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)

**Comparisons and before/after**
- Distill "Why Momentum Really Works" places "Convergence rate, Momentum" next to "Convergence rate, Gradient Descent". It adds parameter widgets (step-size α, momentum β), a decomposition into eigen-components labelled 1, 2 and 3, a phase diagram of velocity against position, and a regime map over α×β. — [Distill: Momentum](https://distill.pub/2017/momentum/)
- Colah's cross-entropy section lays 4 subplots out in a grid so the reader can "slide the distributions and codes together" across rows and columns. — [Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)
- Small multiples are "a series of similar graphs or charts using the same scale and axes". Tufte called them the best design solution for many data-presentation problems and asked "Compared to what?" — [Wikipedia: Small multiple](https://en.wikipedia.org/wiki/Small_multiple)
- Pew uses the same colour, type style and axis ranges across panels so that comparisons are accurate. It warns that miniaturisation can mute differences between points. — [Pew Research Center](https://www.pewresearch.org/decoded/2018/12/20/how-pew-research-center-uses-small-multiple-charts/)
- Tufte's parallelism principle, as summarised in a course handout, holds that isomorphism and visual juxtaposition reveal connections. — [UMich handout on Tufte](https://websites.umich.edu/~mmmc/516/notes/TuftePrinciples.pdf) (secondary)

**Cycles**
- BetterExplained's ADEPT example uses a rotation picture followed by a cycle diagram of 4 quarter-turns to explain i: 1 → i → -1 → -i → 1. — [BetterExplained ADEPT](https://betterexplained.com/articles/adept-method/)

**Quantitative relationships (chart chooser)**
- The FT Visual Vocabulary maps relationship to chart type:
  - deviation: diverging bar
  - correlation: scatter or XY heatmap; readers may assume causation
  - ranking: ordered bar, slope or lollipop chart
  - distribution: histogram, box plot, violin plot or dot strip
  - change over time: line chart, slope chart, Priestley timeline or fan chart
  - magnitude: bar or paired bar
  - part-to-whole: stacked bar, treemap, waterfall or Venn
  - spatial: choropleth or flow map, only when location matters
  - flow: Sankey, waterfall, chord or network
  — [FT Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/README.md)

**State changes and animation**
- Hohman et al. say animation is effective for "communicating state transitions, uncertainty, causality, and constructing narratives", while noting the debate over whether it beats a well-designed static graphic. — [Distill: Communicating with Interactive Articles](https://distill.pub/2020/communicating-with-interactive-articles/)

### Inferences
Quick-pick table for compact notes. Each form is the one exemplary sources use; the Source column gives where.

| Content type | Best visual form | How exemplars draw it | Source |
|---|---|---|---|
| Mechanism or process | Left-to-right chain of numbered steps, one frame or row per step, same base drawing each time | Repeat the whole diagram and highlight only the active part (colah's "focus" frames) | colah LSTM, Alammar |
| Forward pass and backprop | Computational graph or circuit with numbers on wires | Forward value above the wire and gradient below in a second colour; one concrete numeric example | CS231n, 3B1B |
| Chain rule / dependencies | Dependency tree from parameters to cost | One neuron per layer first, then add indices | 3B1B |
| Architecture | Nested boxes with progressive zoom | Black box, then components, then stack, then one block, then sub-layers; label it "zoom-in" | Alammar |
| Recurrence or loops | Unrolled copies over time | Same cell repeated, with arrows passing state along | colah |
| Tensor shapes | Rows of cells plus bracketed shape | Write [H×W×C] beside every arrow or volume; a layer table of shape, params and memory | CS231n, Alammar |
| Operation on data (conv, pooling, masking) | Small numeric grid with a highlighted window | Input, kernel and output in fixed colours; show the shape before → after | CS231n, Alammar GPT-2 |
| Probability, proportions, information | Area diagram (unit square, stacked or overlapping bars) | Area = probability; straight lines = independence | colah |
| Comparison, before/after, A vs B | Side-by-side panels (small multiples) on the same scale, axes and colours | Difference highlighted; one variable changed per panel | Tufte, Pew, Distill momentum |
| Cycle | Circular arrow diagram with labelled stages | Rotation picture for i (4 turns back to the start) | BetterExplained |
| Quantitative relationship | Chart picked by relationship (FT vocabulary) | Deviation: diverging bar; time: line; part-to-whole: stacked bar or treemap; flow: Sankey | FT |
| State change | Discrete before → after frames (static sequence) rather than continuous animation | Frames per step | Tversky; Alammar decoding frames |
| Hierarchy / taxonomy, timeline, cause-effect | Tree or mind map; time axis; causal arrows with labelled edges | (see Gaps: little exemplar evidence gathered) | Inferred from congruence principle |

- Rule of thumb from the congruence principle: sequential content gets a linear diagram, containment gets nested boxes, magnitude gets area or length, and the same object in two states gets the same drawing twice. If the diagram's topology does not match the concept's, choose another form.
- For compact notes, CS231n's text-chain notation (`INPUT -> [CONV -> RELU]*N -> POOL`) and bracketed shapes give most of the value of an architecture figure in one line. Larkin and Simon's locality argument implies that the shape should sit next to the arrow it describes.

### Gaps
- Hierarchies/taxonomies, timelines and cause-effect diagrams: I did not find primary-source exemplars from the named explainers. Mappings in the table for these rows come from general principles (congruence; FT for time series) rather than from cited explainer practice.
- The full text of the Tversky et al. (2002) PDF could not be extracted. The congruence and apprehension wording comes from search-result abstracts and summaries.
- Khan Academy, Brilliant.org, Head First, Grokking (Manning), O'Reilly and "Feynman-style" explanations were not researched within the tool budget. I have no cited claims about their specific visual conventions.
- Tufte's *Visual Explanations* was not read directly. The small-multiples and parallelism claims come from secondary sources.

## Q2. Which recurring visual devices do the exemplary sources use?

### Takeaway
The same small set of devices appears across 3Blue1Brown, Alammar, colah, CS231n, Distill and BetterExplained:
- consistent colour per variable or role
- shapes written next to the data
- progressive build-up and zoom-in
- tiny concrete numeric examples
- a fixed symbol legend
- one diagram repeated with the active part highlighted
- side-by-side panels on the same scale
- annotated equations
- an analogy placed before the formalism

### Cited Findings
- **Consistent colour per variable.** 3Blue1Brown colours the cost red, weights blue, biases pink, z green and the target y orange throughout. The gradient vector uses the same scheme. — [3Blue1Brown](https://www.3blue1brown.com/lessons/backpropagation-calculus)
- **Consistent colour per role or pass.** CS231n shows forward values in green and gradients in red. In the conv demo, input is blue, weights are red and output is green. — [CS231n backprop](https://cs231n.github.io/optimization-2/); [CS231n ConvNets](https://cs231n.github.io/convolutional-networks/)
- **Encoding magnitude with visual weight.** In GPT-2, lower attention scores are drawn as more transparent value vectors. In the Music Transformer figure, colour means the head and line width means the softmax weight. — [Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- **Colour to reveal a pattern.** The positional-encoding heatmap is "color-coded... so the pattern is visible", with sine on the left half and cosine on the right half. — [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- **Fixed symbol legend.** Colah's legend: yellow box = layer, pink circle = pointwise op, merge = concatenate, fork = copy. — [colah LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)
- **Progressive build-up and zoom-in.** Alammar starts with a black box and adds one concept at a time, labelling the "zooming in" figures. — [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/); [GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- **Toy-sized examples.** Alammar uses a 4-dimensional embedding with real numbers, a 6-word vocabulary for one-hot targets (which he calls "oversimplified"), a 4-token block, and the running sentence "robot must obey orders". — [Transformer](https://jalammar.github.io/illustrated-transformer/); [GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- **One-number worked examples.** CS231n uses (x,y,z) = (-2,5,-4). — [CS231n](https://cs231n.github.io/optimization-2/)
- **Concrete percentages.** In GPT-2, "it" attends 50% to "robot", 30% to "a" and 19% to "it". — [GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- **Analogy before formalism.** Alammar compares attention to a filing cabinet: the query is a sticky note, keys are folder labels and values are folder contents. — [GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- **ADEPT order.** BetterExplained uses Analogy, then Diagram, then Example, then Plain English, then Technical. Two quotes: "Half our brain is dedicated to vision processing, so let's use it" and "Favor the easiest-to-absorb explanation". — [BetterExplained ADEPT](https://betterexplained.com/articles/adept-method/)
- **Re-slicing one picture into two views.** Colah draws the same unit square as P(X)P(Y|X) and as P(Y)P(X|Y). Simpson's paradox is shown by combining two 2D diagrams into one 3D diagram. — [Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)
- **Simplify, then reduce, then generalise.** 3Blue1Brown starts with one neuron per layer and then adds indices. Its notation sets superscript (L) for the layer apart from subscript j,k for neurons. — [3Blue1Brown](https://www.3blue1brown.com/lessons/backpropagation-calculus)
- **Annotations and details-on-demand.** Hohman et al. cite Shneiderman's "Overview first, zoom and filter, then details-on-demand". They also mention stretchtext and annotations used to identify terms in "Why Momentum Really Works". — [Distill 2020](https://distill.pub/2020/communicating-with-interactive-articles/)
- **Segmenting.** Learners do better when information is split into smaller parts, including within animations. — [Distill 2020](https://distill.pub/2020/communicating-with-interactive-articles/)
- **Multimedia and redundancy.** Learning is better from "words and pictures rather than words or pictures alone". Text and graphics should complement each other, not duplicate each other. — [Distill 2020](https://distill.pub/2020/communicating-with-interactive-articles/)
- **Prediction prompts.** "You Draw It" asks readers to predict before seeing the data, which improves recall and comprehension (Kim et al.). Self-explanation helps (Chi et al.), and so do quizzes (the testing effect). — [Distill 2020](https://distill.pub/2020/communicating-with-interactive-articles/)
- **Mayer's evidence-based principles:**
  - Signaling: cues that highlight organisation help. Supported in 26 of 28 tests.
  - Coherence: excluding extraneous material helps. Supported in 18 of 19 tests.
  - Spatial contiguity: words placed physically next to the matching graphic help. Supported in 9 of 9 tests.
  — [Mayer, research-based principles (UNH PDF)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf); [Cambridge Handbook chapter](https://cambridge.org/core/books/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning/F29A19FCD34C542806F736E0661C05F5)
- **Why diagrams work: locality.** Diagrams index information by location in the plane. Information needed together sits together, which cuts search and makes recognition easier. Whether a diagram helps "depends on what productions are available" for search and recognition. — [Larkin & Simon 1987 (PDF)](https://mechanism.ucsd.edu/bill/teaching/F12/cs200/Readings/larkin.whyadiagramissometimesworth.1987.pdf); [summary](https://www.jimdavies.org/summaries/larkin1987.html)
- **Notation as interface.** Olah and Carter: "Abstractions and notation are the user interface of research". "Developing good abstractions, notations, visualizations... is improving the user interfaces for ideas". "Good explanations often involve transforming the idea". — [Distill: Research Debt](https://distill.pub/2017/research-debt/)
- **Explorable explanations.** Victor's reactive documents let readers change premises and see the results update, "a spreadsheet without the spreadsheet". In explorable examples "the author holds up their end of the conversation", guiding the reader rather than handing over an empty sandbox. — [Bret Victor](http://worrydream.com/ExplorableExplanations/)

### Inferences
Device checklist for static compact notes, derived from the above:
1. Fix a colour per variable or role and keep it in text, equations and figures, as 3Blue1Brown and CS231n do.
2. Write the shape beside every tensor arrow, for example `[B,T,512]`, in line with spatial contiguity and locality.
3. Start with the black box and zoom one level per figure.
4. Give one tiny numeric worked example per mechanism.
5. Repeat the same base diagram with only the current step highlighted.
6. Use the same scale and axes for every comparison.
7. Put a legend for symbols the first time they appear.
8. State the analogy before the formula, following ADEPT.

Interactive devices (sliders, scrollytelling) do not carry over to paper. Their static equivalents are small multiples at chosen parameter values, as in the momentum α/β panels, and numbered step frames.

### Gaps
- I could not confirm from page text that Alammar colour-codes queries, keys and values consistently, although this is widely believed. The fetch tool could not see the images.
- No source quantified the benefit of individual devices such as colour-consistency or shape annotation. Mayer's signaling and contiguity results are the nearest evidence.
- 3Blue1Brown's video-specific devices, such as animated matrix transformations and grid-line transforms, were not researched beyond the backprop lesson page.

## Q3. What do good explainers avoid?

### Takeaway
They avoid extraneous decoration (Mayer's coherence principle), unexplained symbols (colah and Alammar define every glyph), too many elements at once (they simplify to one neuron per layer, 4 tokens or 3 boxes, and say so), unlabeled or ambiguous shapes, mismatched scales across comparison panels, and continuous animation where discrete steps would be clearer. They also flag their simplifications openly rather than hiding them.

### Cited Findings
- Excluding extraneous material improves learning (coherence principle; 18 of 19 tests). — [Mayer (UNH PDF)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Words and their graphics should be physically integrated, not separated, because separation causes split attention. — [Cambridge Handbook](https://cambridge.org/core/books/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning/F29A19FCD34C542806F736E0661C05F5); [PMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7940870)
- Narration and graphics should complement each other, not repeat each other (redundancy principle). — [Distill 2020](https://distill.pub/2020/communicating-with-interactive-articles/)
- Animation can underperform comparable static graphics because events are understood as discrete steps (apprehension problem). Judicious interactivity may offset this. — [Tversky et al. 2002](https://www.uky.edu/~gmswan3/575/Tversky_2002.pdf) (abstract-level)
- Too many nodes: Alammar shows heads one at a time, because adding all heads together makes things "harder to interpret". — [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- Alammar shrinks diagrams on purpose (a block that processes only 4 tokens, vectors drawn as 3 or 4 boxes) and says so. He also flags omissions, for example "(Not shown: A bias vector)". — [GPT-2](https://jalammar.github.io/illustrated-gpt2/); [Transformer](https://jalammar.github.io/illustrated-transformer/)
- Colah says the naive 2D joint grid "isn't very useful for understanding what's going on" and replaces it with factored conditional views. — [Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)
- Unlabeled arrows: colah's legend gives each line style a meaning (merge = concatenate, fork = copy). 3Blue1Brown warns that superscripts "are *not* exponents". — [colah LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/); [3B1B](https://www.3blue1brown.com/lessons/backpropagation-calculus)
- Misleading comparisons: small-multiple panels must share scale, axes and colour. Pew warns that miniaturisation can hide differences. — [Pew](https://www.pewresearch.org/decoded/2018/12/20/how-pew-research-center-uses-small-multiple-charts/); [Wikipedia](https://en.wikipedia.org/wiki/Small_multiple)
- Correlation charts carry a risk: readers may infer causation. Spatial maps should be used only when location matters. — [FT Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/README.md)
- Researchers "get stuck with the first formalisms... even when they're bad". Explainers should be willing to change the notation or representation. — [Research Debt](https://distill.pub/2017/research-debt/)
- Hohman et al. found that decorative person-shaped glyphs did not increase empathy, whereas photographs of people aided interest and memory. — [Distill 2020](https://distill.pub/2020/communicating-with-interactive-articles/)
- Victor distinguishes guided exploration from an unguided sandbox: "the author holds up their end of the conversation". — [Bret Victor](http://worrydream.com/ExplorableExplanations/)

### Inferences
Avoid-list for notes:
- No clip-art or decorative icons.
- No arrow without a verb or a shape label.
- No more than about 5–7 boxes per figure; zoom instead.
- No legend-less colour.
- No comparison panels on different scales.
- No single "everything" diagram; use step frames.
- No shapes or definitions kept in a separate block away from the figure.
- Always note what was simplified or omitted.

The "about 5–7 boxes" figure is my heuristic and is not taken from a cited source.

### Gaps
- I found no primary source giving an empirical maximum node count per diagram.
- Tufte's "chartjunk" and data-ink ratio were not fetched from a primary source within the budget.
