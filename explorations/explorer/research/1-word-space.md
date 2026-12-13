# 1. Word space: interfaces for exploring words and meaning spatially

Research for the naming engine (a field of candidate words, a zoom lens running far = themes, near = words, close = origin and meaning, five switchable source "views", and a bucket).

**Method and caveats.** Built from web search. awwwards.com, cosmos.so and api.are.na were all **blocked by this session's network proxy**, so the Awwwards, Are.na and Cosmos entries come from search-result snippets and third-party coverage, not from first-hand visits. Search engines index Are.na channels and Cosmos clusters badly, so I could not find a strong *language-specific* channel or cluster on either one. The entries for those two cover the platforms' own interaction models, plus Are.na's editorial and a community tool. **[unverified]** marks anything I could not confirm.

Source tags: **[Awwwards]**, **[Are.na]**, **[Cosmos]**, **[Other]**.

---

## A. Spatial word maps and lenses

### 1. Visual Thesaurus — Thinkmap (formerly Plumb Design), late 1990s, still live [Other]
https://www.visualthesaurus.com/
- **What:** A force-directed map built on WordNet. The search word sits in the centre, each meaning is a node, and synonyms hang off the meaning nodes. Clicking any word re-centres the map on it with an animated "flight".
- **Steal:** The **meaning node as an intermediate layer**: word → senses → words, not word → words. That fits the "near" zoom level, where one candidate splits into its senses before showing neighbours. Also steal the **click-to-recentre with a continuous animated transition**, so the field never "reloads". Avoid its 2000s physics jiggle.

### 2. Pad / Pad++ and "semantic zooming" — Ken Perlin & David Fox (1993), Bederson, Hollan et al. (1994–96) [Other]
https://www.cs.umd.edu/projects/hcil/jazz/learn/papers/siggraph-93-origpad.pdf · https://en.wikipedia.org/wiki/Zooming_user_interface
- **What:** The research origin of the zoomable UI. An object shows only a title when small, a summary at mid-size and full content up close. The authors call this *semantic zooming*: the representation changes with scale, not just its size. Pad also had "magic magnifying glasses" (portal lenses) that show a different view of whatever sits underneath.
- **Steal:** This is the theory behind the concept, so cite it. Two specific things to take: (a) define **what each word renders as at each zoom band** (dot → word → word + gloss → etymology card) rather than scaling text up, and (b) the **lens as a portal that renders a different representation of the same field**. That is exactly the "switch the view" idea, done as a lens you drag over the field instead of a global tab.

### 3. Embedding Projector — Google / TensorFlow (Smilkov, Thorat et al.), 2016 [Other]
https://projector.tensorflow.org · https://opensource.googleblog.com/2016/12/open-sourcing-embedding-projector-tool.html
- **What:** A 3D point cloud of word2vec words you can orbit, with a PCA, t-SNE or custom-axis projection. Search a word, and its nearest neighbours light up and are listed with distances. You can also define **custom axes** by typing two words (e.g. "old" ↔ "new") and the cloud re-sorts along them.
- **Steal:** **Custom semantic axes as a re-sorting control**: let the user drag two poles onto the field ("warm ↔ cold", "ancient ↔ futuristic", "soft ↔ hard") and watch candidates slide. Also steal **highlight neighbours, dim the rest** on hover as the "near" state.

### 4. Waterfall of Meaning — Google PAIR (Thorat, Wattenberg, Viégas, Reif, Bolukbasi, Pushkarna, Hannah-Murphy), 2019, Barbican "AI: More than Human" [Other]
https://artsandculture.google.com/story/xgVxw84BWGgnLg · code: github.com/PAIR-code/waterfall-of-meaning **[repo seen only via mirror, unverified]**
- **What:** An installation where words fall down a projected "waterfall" through horizontal bands, each band an embedding axis (male↔female, good↔bad and so on). As a word crosses a band it is pulled left or right to show where it sits on that spectrum.
- **Steal:** **Motion as reading**: a word *drifting* across a few attribute bands (e.g. "sounds premium ↔ playful", "Latin ↔ Germanic", "short ↔ long") tells you its character in a glance, with no chart. A good idea for the "close" level, or for what happens when a word lands in the bucket.

### 5. Word Rain — Maria Skeppstedt, Magnus Ahltorp et al. (Språkbanken / Swedish CLARIN), 2023–25 [Other]
https://journals.sagepub.com/doi/10.1177/14738716241236188 · https://ecp.ep.liu.se/index.php/clarin/article/view/1235
- **What:** A "fixed word cloud". The x-axis is a 1D t-SNE projection of embeddings, so position means something (semantically similar words sit side by side). The y-axis and font size show prominence, with a bar under each word. The authors explicitly criticise ordinary word clouds for implying meaning in placement that has none.
- **Steal:** The principle that **position must mean something**. If the far view is a field of themes, the x-position should be semantic and stable, so the same word sits in the same place across sessions and views. Their shared-axis trick (the same projection across several corpora) maps well to **switching between the five sources without the layout jumping**. **[exact 2024 author list unverified]**

### 6. Font Map — Kevin Ho, IDEO, 2017 [Other]
https://experiments.withgoogle.com/font-map · https://medium.com/ideo-stories/organizing-the-world-of-fonts-with-ai-7d9e49ff2b25
- **What:** About 750 Google Fonts, each rendered as "handgloves", embedded and t-SNE'd onto a 2D plane. Neighbouring fonts look alike, and clicking one surfaces its nearest neighbours.
- **Steal:** **Specimens as points.** Each dot in the field could be the candidate name *set in type* (even just in a choice of 2–3 typefaces) rather than a label, because a name is also a visual mark. It is also a precedent for a map of a creative design space aimed at designers.

### 7. Every Noise at Once — Glenn McDonald (Echo Nest / Spotify), 2013–2023 [Other]
https://everynoise.com · profile: https://artists.spotify.com/blog/how-spotify-discovers-the-genres-of-tomorrow
- **What:** About 6,000 genre names scatter-plotted as plain text on one huge page. Vertical runs organic ↔ mechanical, horizontal runs dense/atmospheric ↔ spiky/bouncy. Click a genre name to *hear* a sample, then click through to that genre's own map of artists.
- **Steal:** The **nearest existing analogue to the naming engine**: a dense, typographic field of labels with meaningful axes, where clicking previews and a second click drills into a sub-map. Copy the **density and plainness** (text only, colour as a hint) and the **one-click preview** (for us: hear the name spoken, or see its origin card). It is also proof that a very dense text field is browsable.

## B. Globe and geography browsing

### 8. Radio Garden — Studio Puckey with Moniker & Phillip Bührer, for the Netherlands Institute for Sound and Vision, 2016 [Other]
https://radio.garden · https://en.wikipedia.org/wiki/Radio_Garden
- **What:** A satellite-imagery globe dotted with green points, each one a live station. Spinning the globe under a fixed centre crosshair *tunes* to whatever is under it. There is no click target, just drift-and-listen, with static between stations.
- **Steal:** The **fixed crosshair / tuning reticle**. Instead of clicking words, the user pans the field under a centre lens, and whatever word sits under the reticle is "tuned in": its origin and meaning appear in a fixed panel. This is a literal lens with almost zero interaction cost, and it turns browsing into a lean-back activity. The "static between stations" maps onto empty regions of the field.

### 9. Word Map — Loducca, 2015 (Chrome Experiment) [Awwwards — Honorable Mention]
https://experiments.withgoogle.com/word-map · Awwwards: https://www.awwwards.com/sites/word-map
- **What:** Type an English word and it is translated into each country's dominant language and written onto a world map in that country's own script. Lines then join countries that share a language, labels link to Wikipedia on the language mix, and the word can be heard spoken.
- **Steal:** Almost a ready-made **"words from other languages" view**. One idea becomes many renderings laid out geographically, in native scripts, with audio. Showing the *native script* next to the transliteration adds a lot of visual richness to that lens.

### 10. Language Explorer — Google Research (1,000 Languages Initiative), 2025–26 [Awwwards listing]
https://sites.research.google/languages/language-explorer · https://research.google/blog/exploring-the-worlds-languages-with-language-explorer · Awwwards: https://www.awwwards.com/sites/language-explorer
- **What:** An interactive atlas of about 7,000 languages and 159 scripts (LinguaMeta data). Filter by speakers, endangerment or script, then pin through to a language page. **[Awwwards page not visited (host blocked). Blog date reported as Nov 2026 by search, unverified]**
- **Steal:** **Filtering by script** as a visual facet. In the languages view, letting people restrict the field to Greek, Cyrillic or Devanagari script (or to endangered languages, which suit storytelling) is a lovely, unusual filter.

## C. Games and play with word distance

### 11. Semantris — Google Research, 2018 [Other]
https://experiments.withgoogle.com/semantris · https://research.google/blog/introducing-semantic-experiences-with-talk-to-books-and-semantris/
- **What:** Word association as a game. You type a clue, the stack of words physically *re-sorts* by relatedness, and the closest match drops and clears. A Tetris-style "Blocks" mode does the same with falling blocks.
- **Steal:** **Typing a feeling re-sorts the field live.** A "vibe" input ("calm, coastal, a bit nerdy") where candidates physically move toward or away from you as you type is a more playful version of search than filtering.

### 12. Semantle (David Turner, 2022) and Contexto (2022) [Other]
https://semantle.com · https://contexto.me · tech write-up: https://medium.com/@poatek/the-technology-behind-contexto-me-79579cfa9334
- **What:** Guess a hidden word. Each guess gets a semantic *temperature* (Semantle: cosine similarity, "cold" outside the top 1,000) or a *rank* (Contexto: #1 is the answer). Players "triangulate" through meaning-space.
- **Steal:** **Warm/cold feedback relative to the brief.** Each word in the field could carry a small "temperature" showing distance to the original idea, so users can deliberately pick something *far but still warm*, which is often where good brand names live. Rank-as-number is simpler to read than a score.

### 13. Infinite Craft — Neal Agarwal, 2024 [Other]
https://neal.fun/infinite-craft/ · https://en.wikipedia.org/wiki/Infinite_Craft
- **What:** Start with Water, Fire, Wind and Earth, then drag one word onto another and an LLM fuses them into a new word, endlessly. A "First Discovery" badge marks combinations nobody has made before.
- **Steal:** **Drag-to-fuse inside the bucket.** Dropping "Ace" onto "Tate", or "Nyx" onto "Lumen", proposes blends and portmanteaus. That is a natural verb for a naming tool, and it is instantly understood. A "first discovery" flag maps onto **"nobody's using this yet"** (domain or trademark availability) as a reward moment.

## D. Dictionaries with a twist (Awwwards)

### 14. Sideways Dictionary — Hello Monday for Jigsaw (Google) & The Washington Post, 2017 [Awwwards — Honorable Mention]
https://www.hellomonday.com/work/sideways-dictionary · Awwwards: https://www.awwwards.com/sites/sideways-dictionary
- **What:** Tech terms explained by analogy rather than definition ("encryption is like sending a sealed letter instead of a postcard"). Several crowd-voted analogies per term, and the name comes from the motion idea of moving *sideways* between a term and its analogies. Won a D&AD Wood Pencil.
- **Steal:** **Sideways motion as a second navigation axis.** Zoom (in and out) changes depth, and a horizontal swipe on a word cycles through *alternative stories* for it (its Latin root, a myth, a person it hides, a literary use). That is a way to switch the five views per word without a global mode switch.

### 15. Dictionary of Online Behavior — teyosh & achos agency, 2022 [Awwwards — Honorable Mention]
https://www.awwwards.com/sites/dictionary-of-online-behavior-2 · also seen: Interactive Dictionary of Free Speech (master's thesis, Awwwards SOTD nominee, 7.57) https://awwwards.com/sites/dictionary-of-free-speech
- **What:** Editorial, highly typographic dictionaries of new or contested words, with entries treated as designed objects rather than rows. **[content and interactions not verified: host blocked, details from search snippets only]**
- **Steal:** Mainly **tone**: the "close" level of the lens should feel like a beautifully set dictionary entry (headword, pronunciation, origin line, one quote), not a tooltip.

## E. Collecting and arranging (Are.na, Cosmos)

### 16. Are.na — blocks and channels, plus "arena-cards" spatial view [Are.na]
https://www.are.na/editorial/information-systems · https://www.are.na/editorial/the-poetry-of-tools (Mindy Seu) · https://www.are.na/editorial/on-memory-palaces-and-visualizing-computation · community tool: ejfox/arena-cards (turns a channel into draggable cards whose positions persist) **[repo seen via ecosyste.ms listing only]**
- **What:** Are.na's model is just *blocks* in *channels*, and any block can sit in many channels, so collecting is "continually recontextualising". Its editorial pieces ("memory palaces", "the poetry of tools") argue for spatial, contemplative use of tools. arena-cards adds a free-arrangement canvas on top of a channel.
- **Steal:** **The bucket as a channel, not a cart.** A picked word keeps its connections (which view it came from, which theme it sat near) and can live in several buckets ("shortlist", "for the logo", "too weird but love it"). Also: let users **arrange the bucket spatially** (arena-cards), because people sort names by gut and position.
- **Note:** I could not surface a specific Are.na *channel* on word maps or semantic interfaces, because Are.na search was blocked and search engines don't index it. Worth a manual browse.

### 17. Cosmos — visual-similarity search and infinite canvas [Cosmos]
https://www.cosmos.so · https://www.cosmos.so/blog/the-future-of-cosmos · https://qdrant.tech/blog/case-study-cosmos/ · https://techradar.com/computing/websites-apps/this-app-is-like-pinterest-if-it-were-cooler-and-ad-free
- **What:** A Pinterest alternative for designers. Search by keyword, hex colour or *visual similarity* (vector search on Qdrant), an "Infinite Canvas" (inherited from its sister project Public Work) to lay out a collection, and AI captions that trace each image's creator and "cultural lineage". The founder writes that forcing every save into a cluster "made saving feel like a decision", so Cosmos moved to a looser, connected structure.
- **Steal:** Three things. (a) **"More like this" from any item**: from a word in the bucket, spawn its neighbourhood as a new field. (b) The **"cultural lineage" caption** is the right model for the "close" level: who and where this word comes from, in one sentence. (c) Their lesson on clusters: **saving must not be a decision**, so a single tap goes to the bucket, with sorting later.
- **Note:** No language- or typography-specific Cosmos cluster was found, since cosmos.so was blocked and clusters aren't indexed.

---

## Also noted (not written up)
Visuwords and WordVis (WordNet graphs, more generic), Etymology Explorer / Etytree / Etymologeek (Wiktionary etymology trees, useful data for the "close" level), the Open University loanwords world map (OED data), Phraselette (2025 poets' phrase-palette research tool, arXiv 2503.06335), Allison Parrish's word-vector poetry ("semantic space probes", the phonetic similarity model in *Articulations*), and The Pudding's language pieces ("Onomatopoeia Odyssey", "The Language of Hip Hop" with its vocabulary-cluster map). The Google Arts "t-SNE Map" turned out to be an artwork map, not a word map.

---

## Top 3 ideas to steal

1. **Tune, don't click (Radio Garden + Pad lenses).** A fixed reticle in the centre of the field. Pan or drift the words under it, and whatever is under the lens "tunes in" its origin card in a fixed panel. Combine this with Pad-style semantic zoom, where each zoom band changes *what a word renders as* (dot → word → word + gloss → origin story), not just its size.
2. **Positions that mean something, and axes you can grab (Embedding Projector, Every Noise, Word Rain, Waterfall of Meaning).** Lay the field out on stable, legible axes, and let users drop two poles ("ancient ↔ new", "soft ↔ sharp") to re-sort it. Candidates visibly drift, and switching between the five sources keeps the same layout so nothing jumps. Add a Semantle-style "temperature" to the brief so people can aim for *far but warm*.
3. **A bucket you can play in (Infinite Craft + Are.na + Cosmos).** Saving is one tap and never a decision. Inside the bucket, words can be arranged freely, belong to several lists, and be **dragged onto each other to fuse** into blends, with a "first discovery" moment when a fusion is unclaimed or available.
