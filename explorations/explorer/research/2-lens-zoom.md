# 2. Lens, magnification and zoom as interaction

Research angle: how a literal lens and continuous zoom could drive the naming engine (far = themes, near = words, close = origin and meaning; five source "views"; picks go into a bucket).

**Method and caveats.** Built from web search results. WebFetch could not reach awwwards.com, are.na or cosmos.so (blocked in this session), so the entries from those sites rely on search-result titles, tags and snippets. Treat their details as **[unverified]** until someone opens the page. Each entry is tagged with where it was found: **[Awwwards]**, **[Are.na]**, **[Cosmos]** or **[Web/HCI]**.

---

## A. The canon: research on lenses and zoom

### 1. Toolglass and Magic Lenses: The See-Through Interface [Web/HCI]
- **Maker / year:** Eric Bier, Maureen Stone, Ken Pier, Bill Buxton, Tony DeRose; Xerox PARC; SIGGRAPH 1993
- **URL:** https://www.billbuxton.com/tgml93.html (paper PDF: https://www.lri.fr/~mbl/FundHCI/papers/Bier-SIGGRAPH93.pdf)
- **What it does:** Puts semi-transparent sheets between the cursor and the content. A "Magic Lens" is a movable filter that changes how things under it are *represented*, not just their size. One hand moves the sheet and the other clicks through it. The authors call these "spatial modes" that replace switching modes over time.
- **What to take:** This is the clearest precedent for the five views. Instead of a global toggle, each source (Greek/Roman, folklore, hidden names, other languages, literature) is **a lens you drag over the word field**. Under it, words are re-rendered through that source: "swift" under the Latin lens becomes *celer* and its family. Lenses could also be **stacked** (Latin + hidden names) to show only words that pass both filters. A click-through lens means you can pick a word into the bucket *through* the lens.

### 2. Generalized Fisheye Views and the Degree-of-Interest function [Web/HCI]
- **Maker / year:** George Furnas, Bell Labs; CHI 1986
- **URL:** https://cspages.ucalgary.ca/~saul/581/exer.eps/4furnas86.pdf
- **What it does:** Each item's visibility is scored as DOI = a-priori importance − distance from focus. Near the focus you see detail. Far away you see only what is important in general (the "New Yorker's map of the US" view).
- **What to take:** A scoring model for the field. **Importance = how strong a name candidate the word is; distance = semantic distance from the cursor.** Strong candidates stay legible at the edges and weak ones fade to dots. It also gives a principled reason for what "far = themes" shows: the high-importance items in each cluster.

### 3. Pad and semantic zooming [Web/HCI]
- **Maker / year:** Ken Perlin and David Fox, NYU; SIGGRAPH 1993
- **URL:** https://www.cs.umd.edu/projects/hcil/jazz/learn/papers/siggraph-93-origpad.pdf
- **What it does:** The paper that introduced "semantic zooming". An object's *representation* changes with its size on screen: a text object grows from title, to summary, to full text. A calendar shows years when zoomed out and days when zoomed in. The paper also mentions a "magic magnifying glass".
- **What to take:** This is the model for the three zoom levels. Every word node has **three renderings, not one scaled glyph**: a theme chip (cluster label), the word itself in display type, and a card (etymology, gloss, source, a sample in-sentence use). Use a crossfade between renderings at size thresholds rather than a plain scale.

### 4. Pad++ [Web/HCI]
- **Maker / year:** Ben Bederson and Jim Hollan (with Perlin and others); UIST 1994, JVLC 1996
- **URL:** https://www.cs.umd.edu/projects/hcil/jazz/learn/papers/uist-94-pad.pdf
- **What it does:** A general zoomable surface with animated pan and zoom. Its **portals** are windows onto another place or scale of the same surface, and the authors note portals can act as lenses.
- **What to take:** **Portals as "teleport lenses".** A small inset showing the same word in a different source, such as a "Greek portal" hovering over a Latin word. Clicking it flies you there with an animated zoom, so you never lose your place.

### 5. Powers of Ten [Web/HCI]
- **Maker / year:** Charles and Ray Eames for IBM; 1977 (from a 1968 prototype)
- **URL:** https://en.wikipedia.org/wiki/Powers_of_Ten_(film)
- **What it does:** One continuous shot zooming out by ×10 every 10 seconds from a Chicago picnic to the edge of the universe, then back into a carbon atom. A dashboard overlay shows the current power of ten.
- **What to take:** (a) **One unbroken camera move** between levels, never a cut. (b) **A persistent scale readout** at the edge of the frame: "THEMES · WORDS · ORIGINS" with a marker sliding along it. The Eames framing square, a small rectangle showing what the next level will fill, could be the lens reticle.

### 6. The Zoomquilt [Web/HCI]
- **Maker / year:** Nikolaus Baumgarten and a curated group of illustrators; 2004 (sequel 2007, Arkadia 2015, HTML5 port 2013)
- **URL:** https://zoomquilt.org/
- **What it does:** An endless, seamless zoom through paintings, each one hidden inside a detail of the last. It was built "exquisite corpse" style: each artist painted into the previous artist's frame.
- **What to take:** **The detail is the door.** Zoom far enough into a word's origin and it becomes a new field: *acetate* opens into Ace & Tate, then into other hidden-name words. Exploring becomes an endless chain of discoveries, which fits a "keep digging" mood. It also suggests a **drift / autoplay** mode for people with no starting idea.

### 7. The Scale of the Universe 1 and 2 [Web/HCI]
- **Maker / year:** Cary and Michael Huang; 2010 and 2012 (remaster at scaleofuniverse.com)
- **URL:** https://htwins.net/scale2/ (Wikipedia: https://en.wikipedia.org/wiki/The_Scale_of_the_Universe)
- **What it does:** A single slider runs from the Planck length to the observable universe. Objects fade in at their natural scale, and clicking one opens a short infobox.
- **What to take:** **A zoom slider as the main control**, labelled in exponent-style steps, alongside wheel and pinch zoom. Also the habit of **one fact per object on click**, which suits the "close" level: one striking sentence of origin, not a dictionary dump.

### 8. macOS Dock magnification [Web/HCI]
- **Maker / year:** Apple; Mac OS X, early 2000s (exact year **[unverified]**)
- **URL:** https://wccftech.com/how-to/enable-classic-magnification-effect-for-dock-icons-in-macos-tutorial/
- **What it does:** A 1-D fisheye. Icons nearest the cursor swell and the neighbours shrink smoothly. A third-party reverse-engineering puts it at about 2.6× at the cursor with a Gaussian falloff **[unverified, not an Apple spec]**.
- **What to take:** A cheap and familiar way to **skim a row of candidates** inside the bucket or along a "near" cluster. Hovering along the row swells each word in turn so you can compare names at display size without clicking.

### 9. Rijksmuseum "Operation Night Watch", 717-gigapixel image [Web/HCI]
- **Maker / year:** Rijksmuseum; 2022 (an earlier 44.8 GP image appeared in 2020)
- **URL:** https://www.rijksmuseum.nl/en/press/press-releases/rijksmuseum-publishes-717-gigapixel-photograph-of-the-night-watch
- **What it does:** Deep zoom from the whole painting down to single pigment particles. It sits in the same family as Google's Art Camera gigapixel captures (2015).
- **What to take:** It feels like **specimen inspection**: you zoom past readable detail into "material" (cracks, pigment). For names, the deepest level can show the word's raw material: **root morphemes, sound, letter shapes, cognates**. A "close" level that gets almost forensic.

### 10. Kindle X-Ray [Web/HCI]
- **Maker / year:** Amazon; 2011
- **URL:** https://en.wikipedia.org/wiki/X-Ray_(Amazon_Kindle)
- **What it does:** Press and hold a word or name in a book to reveal a hidden layer: who or what it is, where else it appears, and related terms. Amazon pitches it as seeing the "bones of a book".
- **What to take:** **The X-ray metaphor for hidden names.** Over the "words hiding people's names" view, a lens could reveal the *skeleton* inside a word: *acetate* splits into ACE / TATE with the name parts highlighted, like bones under skin. It also suggests **press-and-hold as the gesture for "go close"**.

---

## B. Contemporary canvases

### 11. Muse / Allume: nested boards [Web/HCI]
- **Maker / year:** Ink & Switch research prototype, then Muse (from about 2019), now Allume
- **URL:** https://www.inkandswitch.com/muse/ and https://allume.com/memos/2020-12-infinite-canvas/
- **What it does:** Boards inside boards ("a canvas inside a canvas"), where you zoom *into* a card to enter it. Their infinite-canvas memo discusses what goes wrong at extreme zoom levels.
- **What to take:** **Nesting, not an infinite plane.** Each theme is a board and you dive into it to get its words. That keeps the "far" level calm and finite. The memo's warning matters too: decide which sizes stay fixed (labels, the lens rim) and which scale with zoom.

### 12. Kinopio [Web/HCI]
- **Maker / year:** Pirijan Ketheswaran; around 2019 onward
- **URL:** https://kinopio.club/
- **What it does:** A spatial thinking canvas of small cards and connections. You "paint" across empty space to select many cards at once.
- **What to take:** **Paint-to-collect.** Sweep the lens across a cluster to drop several words into the bucket at once. Its friendly, slightly toy-like scale and colour are a counterweight to a too-scientific microscope look.

### 13. Cosmos: Canvas Mode [Cosmos]
- **Maker / year:** Cosmos (cosmos.so); Summer update, 2025 or 2026 **[date unverified]**
- **URL:** https://www.cosmos.so/summer
- **What it does:** Gives every collection a canvas you can zoom out of, pan around and "see your ideas together", on top of Cosmos's usual grid of saved visuals.
- **What to take:** Cosmos lets the same collection be both a **grid** (to scan) and a **canvas** (to arrange and zoom). For the naming engine, the **bucket** could have the same two modes: a tidy list for a shortlist, and a zoomable board for arranging picks by mood. Related Cosmos finds, from search results only: the collection "c_o (de)" by @zaur01 ("interactions, experiments, 3d fun + source code", https://www.cosmos.so/zaur01/c-o-de) and an "Earth Zoom" effect element (https://www.cosmos.so/e/1028129470). Both **[unverified]**. Searches for microscope, loupe or specimen collections on Cosmos found nothing relevant.

---

## C. Cursor lenses and reveal effects

### 14. "Image Zoom Mouse Trail", Telescope [Awwwards]
- **Maker / year:** Louis Paquet (Telescope); year **[unverified]**
- **URL:** https://www.awwwards.com/inspiration/image-zoom-mouse-trail-telescope
- **What it does:** Tagged zoom / mouse / trail / cursor. A magnified view follows the pointer with a trailing motion **[details from tags only, unverified]**.
- **What to take:** **Give the lens inertia.** A slightly lagging, springy lens feels like a physical glass being moved rather than a CSS circle stuck to the cursor. That adds weight and craft cheaply.

### 15. "Eye cursor, click and hold to zoom", BryBry Visuals [Awwwards]
- **URL:** https://www.awwwards.com/inspiration/eye-cursor-click-and-hold-to-zoom
- **What it does:** A custom eye-shaped cursor. Click and hold to zoom into the illustration **[from tags, unverified]**.
- **What to take:** It confirms **press-and-hold to go close** (see Kindle X-Ray). The cursor's form could also signal the active view: a loupe for Latin, an eye for folklore, an X-ray frame for hidden names, quotation marks for literature.

### 16. Reveal-under-cursor effects [Awwwards]
- **Entries:** "Background Revealing Cursor" (https://www.awwwards.com/inspiration/background-revealing-cursor), "Anti – Light Reveal Cursor Effect" (https://www.awwwards.com/inspiration/anti-light-reveal-cursor-effect), "Hover Trails and Mask Reveal on Cursor Move" by Marga Navarro (https://www.awwwards.com/inspiration/hover-trails-and-mask-reveal-on-cursor-move-marga-navarro), and the Awwwards collection "Hovers, Cursors and Cute Interactions" (https://www.awwwards.com/awwwards/collections/hovers-cursors-and-cute-interactions/). All **[unverified beyond titles and tags]**.
- **What it does:** The cursor works as a mask or torch, showing a second layer hidden under the visible page.
- **What to take:** **Two layers drawn on top of each other.** The surface layer is the plain idea words, such as "fast, light, bright". The layer under the lens is the same positions rewritten in the active source: *celer, Hermes, lux, Puck...*. Words stay in place and only change register, so the connection is obvious. A "light reveal" (a torch in the dark) suits a folklore view especially well.

### 17. "Zoom Out Effect by Scrolling", Valaire "Oobopopop" [Awwwards]
- **Maker:** AgenceOasis **[unverified]**
- **URL:** https://www.awwwards.com/inspiration/zoom-out-effect-by-scrolling
- **What it does:** Scroll drives a zoom-out with typography and transitions (tags: scroll navigation, typography).
- **What to take:** **Scroll as zoom** for people on trackpads and phones, with the type itself doing the zooming. A big word shrinks into its theme cluster as you scroll back. See also "Zoom In" for EGEON by FUTURE THREE (https://www.awwwards.com/inspiration/zoom-in-egeon) **[unverified]**.

### 18. Codrops: Three.js / GLSL mouse-following lens [Web/HCI]
- **Maker:** Tomoyuki Nakata (Codrops author page: https://tympanus.net/codrops/author/yuki/) **[article not opened, unverified]**
- **What it does:** A square lens that follows the mouse, with image distortion and RGB-shift shaders.
- **What to take:** A build starting point. **Refraction and slight chromatic fringing at the rim** sell "real glass", and the distortion can hint that the view under the lens is *different*, not just bigger.

---

## D. Are.na finds [Are.na]

Search results only. are.na itself was blocked, so all four are **[unverified]**.

- **Channel "Zooming User Interface"** by John Michael Boling, 10 blocks, including Prezi and *Powers of Ten* (https://www.are.na/john-michael-boling/zooming-user-interface). A small curated ZUI canon; it confirms Powers of Ten as the touchstone reference.
- **Block: "semantic zoom" in tldraw** (saved tweet by @tommyghung, https://www.are.na/block/33855319). A modern canvas example of semantic zoom used to *reduce clutter*. It is the closest current reference for "far = themes" on a live canvas.
- **Block: OKZoom** (https://www.are.na/block/3878413). A jQuery plugin giving "a portable loupe of variable size" over a page. It is the simple loupe in its plainest web form; the takeaway is that **lens size is user-adjustable** (bigger glass = more words, less detail).
- **Block: Motion Phone (1995), Scott Snibbe** (https://www.are.na/block/4077703). An "infinitely zoomable plane" in place of a fixed canvas. An early art precedent for a calm, playful infinite field.

---

## Top 3 ideas to steal

1. **The five views as dragged Magic Lenses, not tabs** (Toolglass + Awwwards reveal-cursor effects). The field shows the plain idea words. Each source is a lens with its own rim and cursor form (loupe, X-ray frame, torch, quotation mark). Under the lens, the same positions are rewritten in that source. Lenses can be stacked to combine sources, and you can click through a lens to drop a word in the bucket. Give the glass inertia and slight refraction so it feels physical.
2. **Real semantic zoom with three renderings per word** (Pad, Pad++, tldraw, Furnas DOI). Far shows theme chips sized by Furnas-style importance, so strong candidates stay readable at the edges. Near shows display-type words. Close (press-and-hold, as in Kindle X-Ray) shows one striking origin fact, the morpheme split and the hidden name highlighted. Move between levels by crossfade, never by plain scaling.
3. **One unbroken Powers-of-Ten camera with a scale readout and doors in the details** (Eames, Scale of the Universe, Zoomquilt). Always animate the zoom, never cut. Keep a THEMES · WORDS · ORIGINS ruler on the edge of the frame. At the deepest level, let an origin open into a new field (*acetate* → Ace & Tate → more hidden-name words), so exploring is a chain of finds and never a dead end.
