# Memory techniques for notes: what they are, what they suit, and the evidence

Scope: memory techniques that note-writers and textbooks use, mapped to content types, with evidence strength. STEM/ML/CS examples marked "(constructed example)" are illustrations I wrote, not taken from a source.

Evidence-strength legend used below: **Strong** = meta-analyses or many replicated experiments (rated high or moderate by Dunlosky et al. 2013, or similar); **Moderate** = a meta-analysis with caveats or a solid line of experiments; **Weak/limited** = few studies, short retention intervals, or rated low utility; **Practitioner-only** = widely used, but no controlled evidence found.

---

## 1. Mind maps (Buzan) vs concept maps (Novak): differences, when each helps, evidence

### Takeaway
Concept maps (Novak) use labelled links, so every link reads as a proposition ("A -causes-> B"), and they allow cross-links. They have meta-analytic support (Schroeder et al. 2017: g = .72 for building maps, g = .43 for studying given maps). Mind maps (Buzan) branch out radially from one central topic with unlabelled links. Their evidence is thin: one small RCT (Farrand et al. 2002, n = 50) found a modest benefit at one week, and users were less motivated. Use concept maps for relationships and cause-effect structure. Use mind maps for one-topic overviews and brainstorm-style recall cues.

### Cited Findings
- Concept maps: concepts sit in boxes or circles, joined by lines carrying **linking words** that say how the two concepts relate. Each concept-link-concept triple forms a proposition, a short sentence. **Cross-links** between different parts of the map are a defining feature, and Novak treats them as signs of creative insight — [Novak's Cmap home (MSU)](https://cf.psl.msu.edu/ctools/novak.html); [EduTechWiki: Concept map](https://edutechwiki.unige.ch/en/Concept_map); [EPFL encyclopedia entry on concept maps](https://infosciences.epfl.ch/record/211034/files/Concept%20Maps%20%28Encyclopedia%20of%20Science%20Education%29%20%5BTo%20Share%5D.pdf)
- Mind maps: radial structure around **one central concept**, often drawn as an image in the middle of the page. Major ideas connect directly to the centre and sub-ideas branch from them. Links are unlabelled associations and cross-links are generally not used — [Wikipedia: Mind map](https://www.wikipedia.org/wiki/Mind_map); vendor comparison (biased source) [XMind blog](https://xmind.com/blog/concept-map-vs-mind-map)
- A mind map has a single main concept; a concept map can have several — [Wikipedia: Mind map](https://www.wikipedia.org/wiki/Mind_map)
- **Concept map evidence:** Nesbit & Adesope (2006, *Review of Educational Research* 76:413–448) meta-analysed experiments in which students built, modified or viewed node-link maps. Using concept maps was associated with better knowledge retention across many conditions and settings — [Nesbit & Adesope 2006 (SFU)](https://www.sfu.ca/~jcnesbit/articles/nesbitadesope2006.htm); [SFU Summit record](https://summit.sfu.ca/item/17789)
- **Update:** Schroeder, Nesbit, Anguiano & Adesope (2017, *Educational Psychology Review*), 142 effect sizes. **Creating** concept maps g = .72 vs comparison conditions; **studying** existing maps g = .43 — [Springer](https://link.springer.com/doi/10.1007/s10648-017-9403-9); [TUM Clearinghouse summary](https://www.clearinghouse.edu.tum.de/wp-content/uploads/2023/10/CHU_KR-19_ENG_Schroeder-2_2017.pdf)
- A 2024 meta-analysis found a moderate-to-large mean effect for concept mapping on science achievement (g = 0.776) — [Springer 2024](https://link.springer.com/doi/10.1007/s10648-024-09877-y)
- **Mind map evidence:** Farrand, Hussain & Hennessy (2002, *Medical Education*). 50 second- and third-year medical students studied a 600-word passage and were randomised to a mind-map group or a self-selected-technique group. Both groups improved on immediate factual recall. Only the mind-map group's gain was **robust at one week**. The authors added that user motivation needs attention before wide adoption, because the mind-map group reported lower motivation — [PubMed 12028392](https://pubmed.ncbi.nlm.nih.gov/12028392/); [PDF via Gwern](https://www.gwern.net/doc/psychology/spaced-repetition/2002-farrand.pdf)
- Secondary sources give a figure of "~10% better long-term recall" for Farrand et al. I could not verify it against the paper — [Wikipedia: Mind map](https://www.wikipedia.org/wiki/Mind_map); [Psychology Today](https://www.psychologytoday.com/us/blog/psychology-masala/201201/beyond-brainstorming)

### Inferences
- The difference that matters for memory is **labelled relations**. A concept map makes you state *how* two ideas connect, which is a form of elaboration. A mind map only says *that* they connect.
- **Building** the map yourself beats reading someone else's (g .72 vs .43). Notes should therefore leave a "draw it yourself" prompt, or a partly filled map, rather than only a finished one.
- Compact notation for notes: write concept-map triples as text, e.g. `overfitting --reduced by--> regularisation --adds--> penalty term λ||w||²`. This keeps the propositional benefit without drawing anything.
- Example (constructed): **Mind map** for "Regularisation", with branches L1, L2, Dropout, Early stopping, Data augmentation, each branch carrying 2–3 keywords. **Concept map** for "Bias-variance": `model complexity --increases--> variance`; `model complexity --decreases--> bias`; `regularisation --reduces--> variance`; plus a cross-link `more data --reduces--> variance`.

### Gaps
- No meta-analysis specific to Buzan-style mind maps turned up. Buzan's own claims (colour, curved branches, one word per line) are practitioner claims with no controlled evidence found.
- I did not get the Nesbit & Adesope 2006 overall effect size from the fetched pages.

---

## 2. Mnemonics: acronyms, acrostics, keyword method, rhymes, chunking, method of loci, peg systems, vivid imagery, story chaining

### Takeaway
Mnemonics work well for **arbitrary, ordered or list-like information** whose structure carries no meaning, such as layer orders, lists of features or term-definition pairs. They do little for understanding. The method of loci has the strongest controlled evidence (meta-analysis g = 0.65; trained novices kept gains at 4 months). Dunlosky et al. (2013) rated the keyword method **low utility**: its benefits are limited to certain materials, it can be slow to set up, and it showed faster forgetting than rote rehearsal in one key study. Chunking rests on solid working-memory theory: about 4 chunks (Cowan) rather than 7±2 (Miller). Acronyms and acrostics are near-universal in practice, but I found little modern controlled evidence for them specifically.

### Cited Findings
**Method of loci / memory palace**
- Twomey & Kroneisen (2021, *QJEP* 74(8):1317–1326) meta-analysed 13 RCTs, mostly with university students. Medium effect, **g = 0.65 [0.45, 0.85]**. Most studies did not report bias-minimising procedures such as allocation concealment — [PMC review citing it](https://pmc.ncbi.nlm.nih.gov/articles/PMC12514325/); [OUCI record](https://ouci.dntb.gov.ua/works/4EgEGRB9)
- A 2025 systematic review and meta-analysis in the *British Journal of Psychology* criticised the 2021 meta-analysis (no Cochrane RoB2, few studies). It still concluded that the method of loci is "a powerful mnemonic" for adult recall while calling for more rigorous studies — [PMC12514325](https://pmc.ncbi.nlm.nih.gov/articles/PMC12514325/)
- Dresler et al. (2017, *Neuron* 93:1227–1235). 51 naive participants were assigned to 6 weeks (40 × 30 min) of method-of-loci training, n-back training, or no training. Only the loci group improved a lot (20-min recall effect η² = .47; 24-h η² = .58), and its advantage **persisted at 4 months** (η² ≈ .38). Memory athletes recalled 70.8/72 words vs 39.9 for controls. Training began with 5-word lists and added 5 after each perfect run — [PMC5439266](https://pmc.ncbi.nlm.nih.gov/articles/PMC5439266); [Stanford Medicine news](https://med.stanford.edu/news/all-news/2017/03/memorization-tool-bulks-up-brains-internal-connections.html)

**Keyword method**
- Dunlosky et al. (2013, *Psychological Science in the Public Interest* 14(1):4–58) rated the keyword mnemonic **low utility**. It helps for a limited range of materials and short retention intervals, and it is hard to apply in some contexts. Imagery for text learning was also rated **low** — [PubMed 26173288](https://www.pubmed.gov/26173288/); [Reading Rockets summary](https://www.readingrockets.org/resources/resource-library/improving-students-learning-effective-learning-techniques-promising); [UNB summary](https://www.unb.ca/fredericton/cetl/services/teaching-tips/instructional-methods/effective-learning-techniques.html)
- Wang, Thomas & Ouellette (1992, *J. Educational Psychology* 84(4):520–528): long-term **forgetting was greater** for keyword users than for rote rehearsal on second-language vocabulary. The exact delay was not verified, though related Wang & Thomas studies used a 2-day delay — [UCF STARS record](https://stars.library.ucf.edu/facultybib1990/601)
- A secondhand account says the low rating reflects the time it takes to create mnemonics and doubts about long-term retention. It also notes that mnemonic users outperformed controls on immediate tests, as in a small Mount Sinai study of the porphyrin pathway — [KevinMD (opinion summary)](https://www.kevinmd.com/blog/2019/09/want-to-crush-usmle-step-1-here-are-some-evidence-based-study-tips.html)

**Peg systems**
- Bellezza classes the pegword ("one-bun, two-shoe") as an organisational mnemonic that hangs items on images of familiar objects. Its effectiveness depends on the learner's skill — [Bohrium record of Bellezza 1996](https://www.bohrium.com/paper-details/mnemonic-methods-to-enhance-storage-and-retrieval/811960989015605249-12374)
- Vanderbilt IRIS: pegwords suit **numbered or ordered** information. Over 40 studies across about 30 years support mnemonic instruction, especially for students with learning disabilities — [IRIS Mnemonics page](https://iris.peabody.vanderbilt.edu/module/ef2/cresource/q1/p04/); [IRIS study-skills page](https://iris.peabody.vanderbilt.edu/?p=23377)
- Pegword and loci both help with lists of familiar items — [eScholarship paper](https://escholarship.org/content/qt9sd5k764/qt9sd5k764.pdf?t=sgo6wp)

**Story / narrative chaining**
- Bower & Clark (1969, *Psychonomic Science* 14:181–182): participants learned 12 lists of 10 unrelated nouns, either by weaving each list into a story or by ordinary study. Immediate recall was near ceiling in both groups. On the **final cumulative recall test** the story group did far better, which the authors attributed to thematic organisation — [Springer record](https://link.springer.com/article/10.3758/BF03329666); [ERIC secondary account](https://files.eric.ed.gov/fulltext/ED118609.pdf)
- The often-quoted "93% vs 13%" figures for Bower & Clark could **not be verified** in the sources I accessed.

**Chunking**
- Cowan (2001, *Behavioral and Brain Sciences* 24:87–114): central short-term capacity is **about 4 chunks** (later stated as 3–5). Miller's "7±2" was more a rough estimate and rhetorical device, and Miller's own central point was that **recoding into chunks raises effective capacity** — [Cambridge](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/magical-number-4-in-shortterm-memory-a-reconsideration-of-mental-storage-capacity/44023F1147D4A1D44BDC0AD226838496); [PubMed 11515286](https://pubmed.ncbi.nlm.nih.gov/11515286/); [PMC2864034](https://pmc.ncbi.nlm.nih.gov/articles/PMC2864034)
- The 4-vs-7 debate is still open. Capacity estimates depend on what is counted — [J. Cognition 2024, PMC11259112](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11259112/)

**Acrostics (CS example)**
- OSI layers bottom-up (Physical, Data Link, Network, Transport, Session, Presentation, Application): "**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way". Top-down: "**A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing". Variants include "Please Do Not Touch Steve's Pet Alligator". One source says it sticks because of the mismatch between the formal "please do not" and casual pizza, a vividness/incongruity effect — [Network World](https://networkworld.com/article/3239677/the-osi-model-explained-and-how-to-easily-remember-its-7-layers.html); [StationX](https://www.stationx.net/?p=2023734); [Auvik](https://www.auvik.com/?p=11060)

**Medical-school mnemonic practice**
- Commercial sources (First Aid Forward, Picmonic) promote keyword and picture mnemonics. These are marketing claims. I found no controlled trial linking First Aid mnemonics to USMLE scores — [McGraw Hill First Aid Forward](https://www.mheducation.com/professional/program/first-aid-forward/study-methods.html); [Picmonic](https://picmonic.com/pathways/medicine/first-aid)
- Practitioner critique: mnemonics alone do not build the understanding that clinical vignettes require — [Elite Medical Prep blog](https://elitemedicalprep.com/mnemonics-arent-enough-to-pass-usmle-step-1)
- A peer-reviewed workshop that taught heuristics and mnemonics for differential diagnosis (N = 114 third-year students) improved DDx generation. That is a reasoning outcome, not rote recall — [PMC7144285](https://pmc.ncbi.nlm.nih.gov/articles/PMC7144285)

### Inferences
- **Order matters → acrostic, peg or loci; no order → acronym or chunk.** An acrostic keeps sequence (OSI). An acronym only works if its letters form a word, and the letters then fix the order whether you want one or not.
- Mnemonics should **complement understanding, not replace it**. Put the mnemonic beside the explanation, never instead of it.
- Because of the keyword method's short retention and the forgetting result, **pair any mnemonic with retrieval practice and spacing** (Section 3). The mnemonic gets the item in; testing keeps it.
- Vivid, absurd or incongruous imagery is the shared ingredient across loci, pegword, keyword and the "sausage pizza" acrostic. In notes, one bizarre line is enough; there is no need to draw it.
- Compact note formats (constructed examples):
  - Acronym: **ACID** = Atomicity, Consistency, Isolation, Durability. **SOLID** = Single-responsibility, Open-closed, Liskov, Interface-segregation, Dependency-inversion.
  - Acrostic: OSI as above.
  - Chunking: group the 7 OSI layers as "Media (1–3) | Host-transport (4) | Application-ish (5–7)". Or group Big-O classes as "fast: 1, log n | linear-ish: n, n log n | slow: n², 2ⁿ, n!".
  - Keyword (term vocabulary): "**Stochastic** → *stock-chart*: picture a jagged random stock chart = random process." Write it as `term → sound-alike → image → meaning`.
  - Peg (ordered, numbered): ML pipeline steps on pegs: 1-bun = data *collected* in a bun; 2-shoe = shoe *cleaning* (data cleaning); 3-tree = feature tree (feature engineering); 4-door = *train* passing through a door; 5-hive = bees *evaluating*; 6-sticks = *deploy* by sticking it in.
  - Loci: walk through your home, placing one Transformer component per room: door = token embedding, hallway = positional encoding, living room = multi-head attention, kitchen = add & norm, bedroom = feed-forward, window = softmax output.
  - Story chain: the backprop chain as a story: "The **input** walked through **weights**, got **activated**, reached the **loss** judge, who sent the **gradient** messenger back through each layer via the **chain rule**."

### Gaps
- I found no controlled evidence specifically on acronyms or acrostics in college STEM. Most mnemonic evidence concerns word lists, foreign vocabulary, or special-education settings.
- No effect sizes for the pegword method; Bellezza 1981 was not accessed.
- The Bower & Clark percentages were not verified.
- Rhymes ("i before e…"): no controlled evidence found in this research pass.
- Books such as *Moonwalking with Einstein* (Foer) and *Make It Stick* (Brown, Roediger, McDaniel) were not fetched. Their content is not cited here.

---

## 3. Note-level devices: comparison tables, one-line hooks, contrast pairs, cheat sheets, flashcard Q&A, spaced-repetition hints, end-of-note self-tests

### Takeaway
The best-supported devices are the ones that make the reader **retrieve**: flashcard Q&A and end-of-note self-test questions. Dunlosky rated practice testing high utility, and Roediger & Karpicke (2006) found 61% vs 40% recall at one week. Next come devices that prompt **spacing**: Cepeda et al. (2008) put the optimal review gap at about 20–40% of the retention interval for a 1-week test, falling to about 5–10% for a 1-year test. Comparison tables and contrast pairs draw support from the case-comparison meta-analysis (Alfieri et al. 2013, medium effect). One-line hooks and cheat sheets have no direct experimental evidence; they serve as retrieval cues and organisation aids.

### Cited Findings
- **Practice testing and distributed practice** were rated **high utility**. Elaborative interrogation, self-explanation and interleaving were rated moderate. Summarisation, highlighting, rereading, keyword mnemonic and imagery-for-text were rated **low** — [Dunlosky et al. 2013, PubMed](https://www.pubmed.gov/26173288/); [Reading Rockets](https://www.readingrockets.org/resources/resource-library/improving-students-learning-effective-learning-techniques-promising)
- **Testing effect:** Roediger & Karpicke (2006, *Psychological Science*). Students studied prose passages and then either took recall tests (no feedback) or restudied. On tests 2 days and 1 week later, the tested groups retained substantially more. Repeated studying raised **confidence** but not retention. The press release reports **61% vs 40%** at one week for study-test-test-test vs repeated study — [PubMed 16507066](https://pubmed.ncbi.nlm.nih.gov/16507066/); [WashU press release](https://source.washu.edu/2006/03/repeated-testtaking-better-for-retention-than-repeated-studying-research-shows/)
- **Spacing:** Cepeda et al. (2008, *Psychological Science* 19(11):1095–1102). More than 1,350 participants, review gaps up to 3.5 months, final tests up to 1 year later. The optimal gap was **~20–40% of a 1-week retention interval, falling to ~5–10% of a 1-year interval**. In short, the longer you want to remember, the longer the gap should be in absolute terms, but the smaller as a fraction of the interval — [PubMed 19076480](https://pubmed.ncbi.nlm.nih.gov/19076480/); [eScholarship PDF](https://escholarship.org/content/qt0kp5q19x/qt0kp5q19x.pdf?t=lnry4n)
- **Comparisons / contrasting cases:** Alfieri, Nokes-Malach & Schunn (2013, *Educational Psychologist* 48(2):87–113), 57 experiments and 336 tests. Overall effect **medium**, favouring case comparison, with notable heterogeneity. One summary reports d = .50, not verified against the paper's table. Moderators: the objective of the comparison, whether the principle is presented (giving the principle **after** the comparison helped), content type (larger for perceptual content), and the lag to test. One summary also reports that highlighting **similarities only** beat similarities-plus-differences, a counter-intuitive result that should be checked against the paper — [Pitt PDF](https://www.lrdc.pitt.edu/Schunn/papers/ContrastingCasesMeta-AlfieriEtAl2013.pdf); [ERIC](https://files.eric.ed.gov/fulltext/ED528947.pdf)
- **The Learning Scientists' six strategies** (Weinstein, Madan & Sumeracki 2018): spaced practice, interleaving, retrieval practice, elaboration, concrete examples, dual coding. Caveats: concrete examples need to be **multiple and varied** so learners do not fix on surface features, and dual coding fails when the picture and text are **redundant** — [Cognitive Research: P&I 2018](https://cognitiveresearchjournal.springeropen.com/articles/10.1186/s41235-017-0087-y); [Penn State PDF](https://www.schreyerinstitute.psu.edu/pdf/SixStrategiesEffectiveLearning.YanaWeinstein.2017.pdf)

### Inferences
- **End every note with 3–5 self-test questions** (free recall or "explain why"), with answers hidden or placed elsewhere. This is the highest-value, lowest-cost addition to any note.
- **Flashcard Q&A format:** one fact per card, question on the front. Prefer "why/how" questions to "what is". Example (constructed): "Q: Why does L1 give sparse weights but L2 doesn't? A: L1's gradient is a constant ±λ, which pushes small weights all the way to 0; L2's gradient λw shrinks as w→0."
- **Spacing hint line** at the top or bottom of a note, e.g. `Review: +1d, +3d, +7d, +21d (exam in 30d)`. Cepeda's ratios suggest the first gap should be roughly a tenth to a fifth of the time until the exam. Note that this is an inference from the data, not a published schedule.
- **Comparison tables** fit sets of related items compared on the same attributes. Example (constructed): rows = SGD | Momentum | Adam; columns = update rule | memory | typical lr | weakness. Following Alfieri, add a "**principle**" row or line under the table that states the takeaway.
- **Contrast pairs / one-line hooks** suit confusable twins. Example (constructed): "**Precision** = of what I **P**redicted positive, how many were right; **Recall** = of what is **R**eally positive, how many did I find." Or "**Bias** = wrong on average (underfit); **Variance** = wobbly across datasets (overfit)."
- **Cheat sheets** compress the material. Building one is a form of organisation, but reading one is close to rereading, which is low utility. Use the cheat sheet as a **retrieval target**: cover it and try to reproduce it.

### Gaps
- No experimental evidence found for "one-line hooks" or for cheat sheets as a study device (as opposed to as an exam aid).
- The Alfieri et al. overall d and the "similarities-only" finding need checking against the full paper.
- The Roediger & Karpicke figures come from a press release. Some secondary sources give 56% vs 42%; that pair is unverified and may come from a different condition.

---

## 4. Which technique for which content type (ordered lists, feature sets, formulas, cause-effect chains, classifications, vocabulary, numbers)

### Takeaway
Pick the technique whose structure matches the content's structure. **Order** gets an acrostic, peg or loci. **Unordered sets** get an acronym or chunking. **Relations and causes** get a concept map or arrow chain. **Hierarchies** get a tree, mind map or table. **Confusable pairs** get a contrast table. **Formulas** get derivation plus dual coding, with no rote mnemonic. **Terms** get a keyword image plus flashcards. **Numbers** get chunking or anchoring to a known number. Whatever the encoding device, follow it with retrieval practice and spacing.

### Cited Findings
- Pegwords and loci suit **ordered or numbered** information — [IRIS Vanderbilt](https://iris.peabody.vanderbilt.edu/module/ef2/cresource/q1/p04/); loci meta-analysis g = 0.65 — [PMC12514325](https://pmc.ncbi.nlm.nih.gov/articles/PMC12514325/)
- The keyword method suits **term-to-meaning / vocabulary pairs**, but with short retention benefits — [Dunlosky et al. 2013](https://www.pubmed.gov/26173288/); [Wang et al. 1992](https://stars.library.ucf.edu/facultybib1990/601)
- Concept maps with labelled links suit **relational and cause-effect knowledge**, and building them beats studying them — [Schroeder et al. 2017](https://link.springer.com/doi/10.1007/s10648-017-9403-9)
- Chunking raises effective capacity for **long strings and numbers**; the limit is about 4 chunks — [Cowan 2001](https://pubmed.ncbi.nlm.nih.gov/11515286/)
- Case comparison suits **categories and confusable concepts** — [Alfieri et al. 2013](https://www.lrdc.pitt.edu/Schunn/papers/ContrastingCasesMeta-AlfieriEtAl2013.pdf)
- Dual coding (words plus a non-redundant picture) and concrete examples suit **abstract concepts and formulas** — [Weinstein et al. 2018](https://cognitiveresearchjournal.springeropen.com/articles/10.1186/s41235-017-0087-y)
- Story chaining suits **sequences of unrelated items** and helps most on delayed, cumulative recall — [Bower & Clark 1969](https://link.springer.com/article/10.3758/BF03329666)

### Inferences
Practical catalogue. "Compact note form" and examples are constructed; evidence ratings come from the cited findings above.

| Technique | What it is | Best content type | Compact note form | Evidence | Example (STEM/ML/CS) |
|---|---|---|---|---|---|
| Retrieval Q&A / self-test | Questions you must answer from memory | Everything, especially facts and "why" | `Q: … / A: …` block at the end of a note | **Strong** (Dunlosky high; R&K 2006) | "Q: Why does Adam need bias correction?" |
| Spacing hint | Scheduled reviews at growing gaps | Everything | `Review: +1d +3d +7d +21d` | **Strong** (Dunlosky high; Cepeda 2008) | Header line on each note |
| Concept map | Nodes joined by labelled links, with cross-links | Cause-effect, relations, systems | `A --verb--> B` triples | **Moderate-Strong** (g .72 build / .43 study) | `vanishing grad --caused by--> sigmoid saturation --fixed by--> ReLU` |
| Mind map | Radial branches from one centre, unlabelled | One-topic overview, recall cue | Indented outline or Mermaid mindmap | **Weak** (1 small RCT) | Centre "Regularisation" → L1/L2/Dropout/Early stop |
| Comparison table | Items × shared attributes | Classifications, confusable sets | Table + one "principle" line | **Moderate** (Alfieri 2013 medium effect) | SGD vs Momentum vs Adam |
| Contrast pair / one-line hook | Two confusables defined side by side, or a punchy cue | Twins: precision/recall, bias/variance, TCP/UDP | `X = …; Y = …` with matching initial letters | **Moderate** (via contrasting cases) / hooks **Practitioner-only** | "TCP = Telephone call (reliable, ordered); UDP = Postcard drop (fast, may get lost)" |
| Acronym | Initial letters form a word | Unordered set of features (fixed count) | **ACID**: A·C·I·D | **Practitioner-only / weak** | ACID, SOLID, CRUD |
| Acrostic | Initial letters become a sentence | Ordered lists | Bold initials in a sentence | **Practitioner-only / weak** | OSI: "Please Do Not Throw Sausage Pizza Away" |
| Chunking | Group items into 3–5 meaningful units | Long lists, numbers, codes | `[a b c] [d e] [f g]` | **Strong (theory)** (Cowan 2001) | HTTP status: 2xx ok / 3xx redirect / 4xx you erred / 5xx server erred |
| Method of loci | Place images along a familiar route | Long ordered lists, speeches | Numbered `room → image` list | **Moderate-Strong** (g 0.65; 4-month retention) | Transformer components through rooms of a house |
| Peg system | Pre-learned number-image pegs (1-bun…) | Numbered lists | `1-bun: …` | **Limited** (supported mainly in special-ed / list studies) | ML pipeline steps on pegs |
| Keyword method | Sound-alike word + interactive image | Vocabulary, term→meaning, names | `term → sound-alike → image → meaning` | **Weak** (Dunlosky low; faster forgetting) | "Stochastic → stock chart → random" |
| Story / narrative chain | Link items into a story | Sequences of unrelated items, processes | 1–2 sentence story, key words bolded | **Moderate** (classic Bower & Clark; delayed recall) | Backprop as a messenger story |
| Vivid / absurd imagery | Bizarre, interactive image as a cue | Any arbitrary association | One italic line: *image* | **Weak** alone (imagery-for-text low) | "Dropout = neurons randomly calling in sick" |
| Dual coding | Words + a non-redundant visual | Formulas, processes, abstract ideas | Small diagram next to the formula, labelled | **Moderate** (Learning Scientists; redundancy caveat) | Gradient descent: formula + bowl sketch |
| Concrete examples | Several varied worked instances | Abstract principles | `e.g.` ×2–3, from different domains | **Moderate** | Overfitting: polynomial fit, memorising decision tree, giant net on tiny data |
| Elaboration / "why" prompts | Ask why/how it works | Formulas, principles | `Why? …` under the formula | **Moderate** (Dunlosky moderate) | "Why divide by √d_k in attention? Keeps dot-products from saturating softmax." |

By content type (constructed guidance):
- **Ordered list** → acrostic (short, ≤ 8 items), loci or peg (long), story chain (processes).
- **Set of features** (no order) → acronym if a word falls out (ACID). Otherwise chunk into 3–4 groups with a group label.
- **Formulas** → derive once, then elaborate each term ("why √d_k?"), dual-code with a sketch, and finish with a retrieval card "write the formula from memory". Rote mnemonics are rarely worth it. Exception: sign or ordering conventions, e.g. "**SOH-CAH-TOA**" style.
- **Cause-effect chains** → arrow chain `A → B → C` with verbs on the arrows (concept-map style). Self-test: "what happens if B is removed?"
- **Classifications / taxonomies** → tree or mind map for the hierarchy, plus a comparison table for the attributes that tell siblings apart. Contrast pairs for the most confusable siblings.
- **Vocabulary / terms** → one-line definition + keyword image (optional) + flashcard. Spaced review compensates for the keyword method's forgetting.
- **Numbers** → chunk (e.g. 3.14159 → 3.14 | 159), anchor to a known quantity or derive (e.g. 2¹⁰ ≈ 10³, so 2³² ≈ 4×10⁹), and test retrieval.

### Gaps
- No controlled studies directly compare techniques *per content type*. The mapping above is an inference from technique-specific studies.
- Number-specific systems (the Major system, the PAO system used by memory athletes) were not researched here, so I have no citations for them.

---

## 5. What the evidence says overall (Dunlosky ratings and related)

### Takeaway
Retrieval practice and spacing are the backbone (high utility). Elaboration, self-explanation, interleaving and concrete examples are moderate. Visual organisers (concept maps) have meta-analytic support when learners build them. Classic mnemonics (keyword, imagery) are rated low as general study strategies, though they work for narrow, arbitrary material. Method of loci is the exception, with medium effects and durable gains after training. Most of the popular note-making "tricks" (mind-map styling, one-line hooks, cheat sheets, First-Aid-style mnemonics) have little or no direct controlled evidence.

### Cited Findings
- Dunlosky et al. 2013 ratings: **High**: practice testing, distributed practice. **Moderate**: elaborative interrogation, self-explanation, interleaved practice. **Low**: summarisation, highlighting, keyword mnemonic, imagery for text, rereading — [PubMed 26173288](https://www.pubmed.gov/26173288/); [UNB](https://www.unb.ca/fredericton/cetl/services/teaching-tips/instructional-methods/effective-learning-techniques.html); [Reading Rockets](https://www.readingrockets.org/resources/resource-library/improving-students-learning-effective-learning-techniques-promising)
- Repeated study inflates confidence without improving retention, an illusion of competence — [Roediger & Karpicke 2006](https://pubmed.ncbi.nlm.nih.gov/16507066/)
- Concept maps: g = .72 (create) / .43 (study) — [Schroeder et al. 2017](https://link.springer.com/doi/10.1007/s10648-017-9403-9)
- Method of loci: g = 0.65 (13 RCTs, risk-of-bias concerns) — [PMC12514325](https://pmc.ncbi.nlm.nih.gov/articles/PMC12514325/); gains kept at 4 months — [Dresler et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5439266)
- Mind maps: one small RCT, benefit at 1 week, motivation concerns — [Farrand et al. 2002](https://pubmed.ncbi.nlm.nih.gov/12028392/)
- Case comparison: medium overall effect — [Alfieri et al. 2013](https://www.lrdc.pitt.edu/Schunn/papers/ContrastingCasesMeta-AlfieriEtAl2013.pdf)

### Inferences
- Recommended note template: (1) **one-line hook** at the top; (2) explanation with a **concept-map triple chain or comparison table**; (3) a **mnemonic only for arbitrary lists**; (4) **2–3 varied examples**; (5) **3–5 self-test questions**; (6) a **review schedule** line. Items 5–6 carry the strongest evidence. Items 1 and 3 are convenience aids.
- Flag in the final report that "low utility" in Dunlosky means low *general* utility across materials, learners and delays. It does not mean useless. A mnemonic for OSI layers is a legitimate narrow use.

### Gaps
- *Make It Stick*, *Moonwalking with Einstein*, Ali Abdaal's content and the Learning Scientists blog posts were not directly fetched. Their specific claims are not cited here.
- I found no peer-reviewed evaluation of mnemonics specifically in CS or ML teaching; the CS mnemonics cited (OSI) come from practitioner sources.
