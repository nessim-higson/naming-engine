# 3. The bucket: collecting, curating, combining

Research angle: how good tools let people gather fragments and then make something from them, applied to the naming engine's word bucket. The bucket gathers words selected in the lens and views, and it feeds name generation.

**Method note.** Research used web search. Direct fetches of cosmos.so, are.na, awwwards.com, abcdinamo.com and namerobot.com failed because those hosts are not on this session's network allowlist. Details for those sites come from search-result snippets and help pages, not from first-hand use. **[Unverified]** marks claims that rest on a single secondary source or on inference.

Source labels: **[Cosmos]**, **[Are.na]** and **[Awwwards]** mark references drawn from those three sources, as the user asked.

---

## References

### 1. Are.na: "Connect", not "Like" **[Are.na]**
- **Maker:** Are.na, Inc. (New York)
- **URL:** https://help.are.na/docs/getting-started/connections
- **What it is:** A research and collecting tool built from blocks (text, image, link) and channels (collections). There is no like or favourite button. Saving means *connecting* a block to a channel, and one block can sit in any number of channels.
- **Ideas to take:**
  - **How items enter:** Make "add to bucket" a *connection*. A word keeps a record of where it came from (the view, the language, the lens position), and a word can belong to more than one bucket, such as "sounds" and "meanings".
  - **What the bucket shows:** A block's page lists every channel it is connected to. A word in the bucket could show the same: "also found in: Latin view, folklore view".
  - **Removing:** Are.na's "Remove connection" removes only that one placement. Taking a word out of one bucket should not delete it from history.
  - The API lets a connection carry a position and metadata (https://www.are.na/developers/explore/connection/post-connection). That points to a bucket item stored as `{word, source view, position, note}` rather than a bare string.

### 2. Are.na Editorial: channels as themed worlds **[Are.na]**
- **URL:** https://www.are.na/editorial/aesthetic and https://are.na/editorial/all-the-tenderness-of-attention
- **What it is:** Essays built on channels. One essay follows word roots through a channel that gathers language about attention and tenderness.
- **Idea to take:** A bucket can be a *mood or thesis*, not only a list, for example "words about tenderness". Let users title the bucket, and pass that title to the generator as a steering prompt.

### 3. Cosmos: clusters, and saving as a decision **[Cosmos]**
- **Maker:** Cosmos (cosmos.so)
- **URL:** https://www.cosmos.so, https://help.cosmos.so/en/articles/11846092-intro-to-cosmos, https://www.cosmos.so/blog/the-future-of-cosmos
- **What it is:** A visual curation app made of elements (saved items) and clusters (collections), with subclusters for chapters. It has no likes and no comments. Tapping an element shows who else connected it, and AI suggests similar elements for a cluster.
- **Ideas to take:**
  - **Saving as a decision:** According to a search snippet of the founder's blog, every save once *had* to go into a cluster, so that saving felt like a decision. The system has since been loosened. **[Unverified detail: blog not fetched]** This is the central tension for the bucket. Should a tap commit a word, or should a quick "maybe" tray come before a deliberate bucket? A two-tier design (a quick pocket, then the bucket) resolves it.
  - **Subclusters:** These map onto *slots* inside the bucket, such as "roots", "sounds" and "people's names hidden in words", which the generator can treat differently.
  - **"Explore similar to add to your cluster":** Once the bucket holds three or more words, the field could re-rank itself around the bucket's centroid, so the bucket pulls the lens.

### 4. Cooper Hewitt: the Pen and the shoebox
- **Maker:** Cooper Hewitt, Smithsonian Design Museum. Concept by Local Projects with Diller Scofidio + Renfro. Built 2014–15.
- **URL:** https://collection.cooperhewitt.org/pen, https://labs.cooperhewitt.org/tag/the-pen/
- **What it is:** Visitors tap a stylus on an object label to save it. On the interactive tables they draw and design with the objects. After the visit, a personal web page shows everything they collected, and the website's "shoebox" works the same way.
- **Ideas to take:**
  - **Provenance colour:** Items collected in the gallery get a pink icon, and items collected on the web get an orange one. In the bucket, colour-code words by the *view* they came from (language, hidden names, myth, Latin, literature). The bucket then shows its own mix at a glance, and the mix becomes a parameter: "you are 70% Latin, add some folklore?"
  - **The post-visit page:** Turn the bucket into a souvenir page you can share, "your naming expedition", listing everything collected even if it was not used.
  - A Labs post reports about 26 objects collected per visit. That is a useful cue for bucket capacity. **[From a Labs blog figure, 2015]**

### 5. Rijksstudio: collect details, then make things
- **Maker:** Rijksmuseum, Amsterdam (2012–)
- **URL:** https://rijksmuseum.nl/en/rijksstudio/instructions
- **What it is:** Users heart artworks into a personal Rijksstudio, *crop details* from them, and turn sets into prints, products or generated video clips. The Rijksstudio Award invites people to make new work from the collection.
- **Ideas to take:**
  - **Collect a detail, not the whole:** The bucket should accept *fragments* of words, such as a morpheme, a syllable or a sound ("-ora", "vel-", "acet-"). A user could drag across part of a word in the lens to take only that part.
  - **"Your set becomes a thing":** Rijksstudio turns a collection into a video automatically. The bucket should be able to produce a first batch of names with one press, with no extra settings.

### 6. Infinite Craft: drag two, get one
- **Maker:** Neal Agarwal (neal.fun), 2024. Uses an LLM (LLaMA 2 via Together AI, per Wikipedia).
- **URL:** https://neal.fun/infinite-craft/, https://en.wikipedia.org/wiki/Infinite_Craft
- **What it is:** Elements sit in a sidebar inventory. You drag two onto the canvas and drop one on the other, an LLM names the result, and the new item joins the sidebar. The sidebar can be searched. The game also flags "First Discovery".
- **Ideas to take:**
  - **The bucket as an inventory that grows from its own outputs:** Generated names drop back into the bucket as new items you can combine again (name x word gives a new name).
  - **Pairwise combining as the most basic generation step:** Drag word A onto word B in the bucket to get a blend (ace + tate). This makes generation tactile and lets the user see what was combined.
  - **A "First Discovery" flag:** For names, the equivalent is "no exact-match domain or trademark found". This takes a fun mechanic and makes it useful.

### 7. Little Alchemy 1 and 2 **[Unverified: from general knowledge, not re-checked this session]**
- **Maker:** Recloak (Jakub Koziol)
- **URL:** https://littlealchemy2.com
- **What it is:** The fixed-recipe ancestor of Infinite Craft. Combinations are hand-authored, and an encyclopedia shows the items you have found.
- **Idea to take:** Show **dead ends** gently. Little Alchemy marks elements that can't make anything more. The bucket could grey out words that have produced nothing new in the last few runs, which tells the user to swap in fresh material.

### 8. Magnetic Poetry and fridge-magnet simulators
- **Maker:** Magnetic Poetry, Inc. (Dave Kapell, 1993). Browser versions by others, for example MockFlow's "Fridge Magnets" board and Fridge Poems on itch.io.
- **URL:** https://mockflow.com/artifacts/fridge-magnets, https://thefrugalgamer.itch.io/fridge-poems, https://bookriot.com/magnetic-poetry/
- **What it is:** A bounded bank of word tiles, about 300 in the original kit, that you push around on a surface. In MockFlow's version, a word dropped next to another *snaps into the line*.
- **Ideas to take:**
  - **The bucket as tiles on a surface, not rows in a list:** Placing tiles next to each other is already a proposed name. Snapping two tiles together could join them, with an optional generator-proposed elision ("ace"+"tate" becomes "acetate").
  - **Constraint makes things:** A fixed, small bank (for example 12 tiles) pushes recombination harder than an endless list.

### 9. Spotify Enhance and Smart Shuffle: suggestions mixed into your set
- **Maker:** Spotify (Enhance 2021; Smart Shuffle later on mobile)
- **URL:** https://www.engadget.com/spotify-enhance-playlist-song-suggestions-180749023.html
- **What it is:** Toggle Enhance and recommended tracks are woven into your playlist, about one after every two of your songs and up to 30. Each carries a sparkle icon. Your own songs are never replaced. A plus button keeps a suggestion, and one tap turns Enhance off. (Smart Shuffle has replaced Enhance on mobile, per community posts. **[Unverified]**)
- **Ideas to take:**
  - **An "Enhance bucket" toggle:** The engine adds marked *suggested* words to your bucket, related to what is already there. Each one is either kept (+) or allowed to fade away. Your own picks stay fixed.
  - **A fixed ratio:** One suggestion for every two of your words gives a clear, adjustable dial for how much the machine contributes.

### 10. Add-to-basket micro-interactions **[Awwwards]**
- **Makers:** Paper + Land (Dave Holloway), "Add to Basket Micro-interactions" (GSAP + confetti.js). zhenlong.design / NightKidz.shop, "Monochrome Confetti Cart Confirmation" and "Thumbnail Expansion Cart to Product" (View Transitions API). Woset e-commerce, tagged playful microinteraction.
- **URL:** https://www.awwwards.com/inspiration/add-to-basket-micro-interactions-paper-land, https://www.awwwards.com/inspiration/monochrome-confetti-cart-confirmation-nightkidz-shop, https://www.awwwards.com/inspiration/thumbnail-expansion-cart-to-product-nightkidz-shop, https://www.awwwards.com/inspiration/woset-e-commerce. Also the Codrops tutorial on product-to-cart guiding animation: https://tympanus.net/codrops/2024/11/21/from-product-to-cart-adding-guiding-animations-to-the-shopping-experience/
- **What it is:** Awwwards "inspiration" elements showing items flying into the cart, with confetti or toast confirmations and image morphs between cart and product. **[Unverified: snippet-level only; awwwards.com could not be fetched]**
- **Ideas to take:**
  - **The word flies from the lens into the bucket:** A View Transition morph keeps the word's typography and source colour on the way in.
  - **Going back the other way:** From the bucket, tapping a word should morph it back to *where it lives in the field* (the "cart to product" transition), so the bucket can be used to navigate.

### 11. Awwwards "Drag interactions" collection **[Awwwards]**
- **URL:** https://www.awwwards.com/awwwards/collections/drag-interactions/, https://www.awwwards.com/inspiration/drag-elements-physics-12-brews-of-xmas, https://www.awwwards.com/inspiration/skeuomorphic-drag-interaction
- **What it is:** Curated examples of drag, click-and-hold and physics-driven elements, such as "Drag elements + physics" and "Skeuomorphic drag interaction". The Bonobo Jeans site of the day (2016) presents a clothing collection through custom moodboards: https://www.awwwards.com/sites/bonobo-jeans. **[Unverified: snippet-level]**
- **Idea to take:** Give the bucket *physical* behaviour. Words fall in and settle with weight, so heavier or longer words sink. **Shaking the bucket** reshuffles the pairings and runs a new generation. Click-and-hold on a word raises its weight, and holding longer makes the word grow, which tells the generator to use it more.

### 12. NameRobot: the Word Depot, then the Name Factory
- **Maker:** NameRobot (Germany). The tool is now called the "Naming Toolbox".
- **URL:** https://namerobot.com/All-about-naming/naming-tools-for-every-need/The-Word-Depot-Control-Center-of-Your-Name-Search, https://help.namerobot.com/How-the-Toolbox-works
- **What it is:** This is the closest existing product to the bucket. The *Wordshop* (synonyms, rhymes, translations, brainstorming) fills a *Word Depot*. The depot is grouped by project, and groups can be colour-coded and named. Generators (Name Factory and others) read from the depot. Names you like go to *Favorites*, and favourites go on to a domain check.
- **Ideas to take:**
  - Confirms the three-stage pipeline: **word bucket, then generated names, then shortlist, then checks**. Keep these visibly separate. The common mistake is merging the word bucket with the name shortlist.
  - Pasting a project description fills the depot automatically. The engine's opening "idea" field should seed the bucket the same way, with removable seeds.
  - **What to improve:** NameRobot's UI is utilitarian. The opportunity is to keep its structure and add the lens, the views and a tactile bucket.

### 13. Namelix: saving trains the generator
- **Maker:** Namelix (by Brandmark's maker, Brandmark.io **[unverified attribution]**)
- **URL:** https://namelix.com, review: https://similarlabs.com/p/namelix
- **What it is:** An AI business-name generator. Reviewers report that saving names *steers later generations*: after a handful of saves, a refresh brings results closer to what you want. One directory says there is no export. **[Third-party reviews only]**
- **Idea to take:** **Every save is a signal.** Words in the bucket, and also names hearted from the output, should feed back as positive examples. Names that were dismissed should act as negative examples, which Namelix is not reported to do. Show the feedback openly, for example "leaning towards: short, Latin, hard consonants", so the steering is visible.

### 14. Dinamo Name Crawler: a word pool filtered by the letters you choose
- **Maker:** Dinamo (Swiss type foundry), with Taichi Aritomo, 2021
- **URL:** https://abcdinamo.com/news/name-crawler, https://abcdinamo.com/newsletter/update-2021-january
- **What it is:** A typeface-naming tool. It filters a pool of about 250k candidate names by the *letters you choose* (your font's best glyphs), favours short names, and lets you save a name and branch from it into translations and derivatives. It has a bad-words filter.
- **Ideas to take:**
  - **Letters as a bucket input:** Besides words, let the bucket hold *letterforms and sounds* that are wanted ("must contain a K", "open vowels"). These act as a filter on generation.
  - **Branching from a saved name:** A shortlisted name opens its own small field of variants (translations, derivatives). This loops the shortlist back into the lens.

### 15. Lexicon Branding's process: volume, cycles, and framing teams
- **Maker:** Lexicon Branding (David Placek). Names include Pentium, Swiffer, Sonos and BlackBerry.
- **URL:** https://www.lennysnewsletter.com/p/how-to-find-the-perfect-name, https://thehustle.co/originals/the-wizard-behind-the-names-of-billion-dollar-companies, https://inc.com/jill-krasny/branding-expert-reveals-what-is-in-a-name.html
- **What it is:** Lexicon generates thousands of names (at least about 1,000), cuts them to a shortlist of 50–100, and presents about 10 vetted finalists. Parallel teams use *decoy briefs*: one names a competitor, one names an unrelated product. Lexicon also uses sound-symbolism research. For Vercel, they reportedly combined 55 prefixes with 102 suffixes across three rounds. **[Vercel figures are second-hand, from LinkedIn]**
- **Ideas to take:**
  - **Prefix and suffix trays:** Splitting the bucket into a *front* tray and a *back* tray, then generating the full cross-product, is an established professional method and is simple to show (a 55 x 102 grid).
  - **A decoy bucket:** Generate from a "what if this were for a competitor" or an "unrelated product" version of the bucket to escape the obvious.
  - **Funnel stages with counts:** "1,240 generated, 62 kept, 9 finalists" makes the narrowing feel like progress.

### 16. Public Domain Review and Wellcome Collection: the cabinet of curiosities
- **Makers:** The Public Domain Review (founded 2011), Wellcome Collection (London)
- **URL:** https://publicdomainreview.org/collections/, https://wellcomecollection.org/concepts/yk2xwtkx
- **What it is:** Curated archives browsed by theme and medium. The PDR's companion Public Domain Image Archive is a portal to its imagery. Wellcome has a "Curiosities and wonders" concept page that groups 79 works.
- **Idea to take:** **Each bucket item as a specimen card.** Every word carries a small label: origin, date, source text, and the story behind it (for "acetate", that Ace & Tate hides two names). A name the engine generates can then *cite its specimens*. This gives a naming rationale ready for a client presentation, which professional namers write by hand.

### 17. Sampler trays: OP-1 tape lift and drop, and pad assignment
- **Maker:** teenage engineering (OP-1 / OP-1 Field, EP series)
- **URL:** https://teenage.engineering/guides/op-1/original, https://github.com/ratbag98/op1tips
- **What it is:** You capture audio to tape, lift a slice, and drop it into the sampler. In the EP sample tool you drag samples from a library onto *pads*. A 2025 update added a non-destructive crossfade at each lift and drop point. (Koala Sampler pad workflow not verified.)
- **Ideas to take:**
  - **A fixed grid of pads:** The bucket as 8 or 16 pads. Each pad holds a word or fragment and can be soloed, muted or weighted like a mixer channel. The generator "plays" the pads.
  - **A crossfade at the seam:** When two fragments are joined, smooth the boundary (elision, letter sharing), as the OP-1 does at each splice. This is the ace + tate = acetate move.

---

## Patterns across these references

| Question | Strongest answers |
|---|---|
| How does an item *enter*? | Connecting it, so it keeps where it came from (Are.na). Flying in with a morph ([Awwwards] cart). A tap or heart (Rijks, Pen). Picking part of a word (Rijks detail, OP-1 lift). |
| What does the bucket *look like*? | Tiles on a surface (fridge magnets). Pads on a grid (sampler). A specimen drawer (PDR). An inventory sidebar (Infinite Craft). Colour shows where each item came from (Cooper Hewitt). |
| How does the bucket become *input*? | Pairwise drag-to-combine (Infinite Craft). Prefix x suffix trays (Lexicon). Weights and mutes (sampler, hold-to-grow). Letter filters (Dinamo). Saves as training signal (Namelix). Machine suggestions blended in at a set ratio (Spotify Enhance). |
| How do outputs get managed? | Keep word bucket, generated names and shortlist separate (NameRobot). Show funnel counts (Lexicon). Branch from a favourite (Dinamo). A souvenir page after the session (Cooper Hewitt). |

---

## Top 3 ideas to steal

1. **Words that remember where they came from, as colour-coded specimens** (Are.na connections + Cooper Hewitt pink and orange + PDR labels). Each word in the bucket keeps its view (language, hidden names, myth, Latin, literature) as a colour, plus a one-line story. The bucket shows its own mix ("mostly Latin, a little folklore"), and the mix is a dial the user can turn. Every generated name can cite the specimens it came from, which gives a ready-made rationale. **[Cosmos]**-style clusters and subclusters become slots such as roots, sounds and hidden names.

2. **The bucket as a tactile mixing surface, not a list** (fridge magnets + sampler pads + [Awwwards] drag and physics + Infinite Craft). Words fly in from the lens and settle like tiles or pads. Drag one tile onto another to blend them, with a smoothed seam like the OP-1 crossfade (ace + tate = acetate). Hold a tile to make it heavier. Mute a tile to keep it without using it. Shake the bucket to reroll. Generated names fall back in as new tiles you can combine again.

3. **A machine collaborator you can see, at a fixed ratio** (Spotify Enhance + Namelix feedback + Lexicon decoys). Turn on "Enhance" and the engine adds marked suggestions, about one for every two of your words, related to what is already in the bucket. You keep (+) a suggestion or let it fade, and your own picks are never replaced. Saves and dismissals steer the next round, and a visible "leaning towards…" line explains how. A decoy option ("generate as if for a competitor") breaks the user out of the obvious.

*Plus a structural rule from NameRobot and Lexicon: keep **word bucket, generated names and shortlist** as three visibly separate stages, with funnel counts between them.*
