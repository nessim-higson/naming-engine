# Explorer — saved state (13 Dec 2026)

Where the word-explorer work stands: what exists, where it lives, what was decided and what's next.

## The idea

You find a name by moving through words that connect to your idea, rather than by scanning a list. There are five sources, each a "view" you can switch to:

1. Words from other languages
2. Words that hide people's names (Ace & Tate = acetate)
3. Folklore
4. Greek, Roman and Latin names
5. Phrases from literature

A lens zooms in and out: far shows themes, near shows words, close shows a word's origin and meaning. Picks go into a bucket, and the bucket feeds naming and then the Conviction Rubric.

## What exists

| Piece | Where |
|---|---|
| **Figma file: "Naming Engine — Explorations"** (IAAH team) | https://www.figma.com/design/NPLQyPlpNmGhWPG82Pyl6s · pages **Exploration** (6 concepts) and **Inspiration** (empty, to fill with references) |
| Snapshots of the 6 Figma concepts | `figma-snapshots/` |
| Research: 4 agent reports, about 70 references | `research/` |
| Directions page (research pulled together, with a working lens demo) | `directions/index.html` · published at https://claude.ai/artifact/92e6kfCHKDvX2cyPcgwJbs |
| Earlier canvas comps (rubric results A–D, explorer E1 Loupe / E2 Orbit / E3 Cabinet) | `comps-canvas/` · published at https://claude.ai/artifact/5gHKyGwQPQ4YQUFfrfihGA |

## The six Figma concepts

1. **Magic lenses.** The sources are glass lenses you drag over a dark field of words. Stack two and the overlap shows where they agree (Muninn × Mnemosyne = memory).
2. **Zoom that changes meaning.** One continuous dive, like *Powers of Ten*. "Marginalia" splits into Mar · Gina · Lia, with a scale ruler (themes, words, parts, origin), a minimap and an origin card.
3. **Tune, don't hunt.** A fixed reticle over a field with depth blur, like Radio Garden. Sources sit on a station dial. A warmth meter shows how close a word is to the brief, and you set your own poles (ancient ↔ new).
4. **Every source is a room.** Greek, Roman and Latin as a night sky, with constellations joining related names (the Muses, a Roman house). A switcher moves between rooms.
5. **Hidden names in the type.** ACETATE splits at its seam into ACE · TATE on a lime poster, with specimen cards for other hidden names.
6. **The bucket is an instrument.** Kept words become pads on a sampler. You blend two pads (Ace + Tate → Acetate), weight or mute a pad, and see a ring showing the mix of sources. Engine picks are marked.

## Decisions so far

- The rubric is in `rubric.js`, and it's fine for it to be public.
- G8 = Unownable / generic.
- Shared colours for the five sources: languages mint, hidden names lime, folklore ember, classical periwinkle, literature rose.
- Type: Instrument Serif for words, Geist and Geist Mono for the interface.

## Open items and next

- **Inspiration page in Figma.** Add the references from `research/` as cards, grouped by Awwwards, Are.na, Cosmos and other sources.
- **Concept 06 fix.** The knob column is clipped at the device's right edge. Widen the device frame to about 1290.
- **Unopened sources.** awwwards.com, are.na and cosmos.so were blocked in the research environment, so those references come from search results. Browse them by hand.
- **Pick a direction.** Choose one or two concepts and prototype them in code against the live engine.
- **Unchecked meanings.** The word meanings were written from general knowledge and need checking.
