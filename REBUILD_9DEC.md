# Mehndi Studio — Real-Photo, Halal-Curated Rebuild (9 Dec 2026)

Owner's order (9 Dec 2026, ~13:16 PKT, plus the ~13:52 beauty addition):
replace the unreal designs with REAL photographs of real mehndi, halal
designs only, thousands of easiest-to-do designs, how-to-use content, and a
masterpiece standard — and every photo must also be genuinely beautiful.

## Phase 1 — Audit of the old site

- Old catalogue: **102 designs, 122 images** (102 design images + 20 step
  images) — **all 122 were AI-generated illustrations; 0 real photographs.**
  The owner's judgement ("unreal, not able to be made by a person") was
  verified in full. All 102 designs and 20 step images are **deleted**.
- Halal audit of the old catalogue (for the record): 84 in · **14 out** ·
  4 borderline. Out included a bride-and-groom figure design, an elephant
  palm, a deity feet design, a smiley-sun face, 6 peacock-bird designs and
  4 butterfly designs (one hidden inside a "flower garden" design).

## Phase 1 — Competitors (web-grounded, detail in the review workspace)

Page 1 for the head terms is listicles and Pinterest, not dedicated
galleries: WedMeGood "100+ Arabic & Simple" (Pinterest-sourced photos),
Snippet & Ink, Styles at Life, Zartash.pk (160+). Dedicated galleries are
small: Mehndi.Design ~330, Tikki 48 photos, WeddingKart 14 designs.
**"Thousands of designs" exists only as Pinterest/YouTube scale or
unverifiable app-store claims — no dedicated gallery verifiably holds
thousands.** Ranked gaps we closed: difficulty-first organisation with
honest apply-times; a step-by-step copy guide on every design; trustworthy
real photos with credits; one-tap download/print with no signup; combined
filters; kids as a first-class category.

## The standards (documented on the site's About page)

- **Real:** real photographs of real henna on real skin only. No AI, no
  illustrations, no hotlinking — downloaded, optimised (≤1000px, JPEG q82),
  self-hosted.
- **Halal:** IN — floral, leaves/vines, paisley, mandala, geometric,
  Arabic patterns, jewellery chains, dots/lines, crescents & stars,
  peacock-FEATHER eye patterns (feather only). OUT — faces/portraits,
  human figures, animals/birds/fish, butterflies, deity imagery.
  Conservative rule: if it reads as a creature, it's out; every borderline
  call logged in the screening CSVs.
- **Beauty (owner's 13:52 addition):** clean skilled application, elegant
  composition, good photography. Keeps tiered 3 (hero-grade) / 2 / 1;
  borderline = drop. Homepage hero + editors' picks use tier 3 only,
  hand-checked by the coordinator from contact sheets.

## Phase 2 — The photo catalogue: TRUE count 353

Lawful sources only. No API keys exist for Unsplash/Pexels/Pixabay, so the
harvest used the two keyless lawful sources: **Wikimedia Commons** and
**Openverse** (CC0 / public-domain / CC BY / CC BY-SA only; NC/ND rejected
at the licence gate). Per-photo licence records: `photos_licences.json`.

### Curation funnel

| Gate | Openverse | Wikimedia Commons |
|---|---|---|
| API records / candidates | 2,749 | 3,000 (cap) |
| Licence + size pass | 588 | 2,801 |
| Downloaded | 490 | 2,791 |
| After exact/near dedupe | 490 | 2,631 |
| Fully screened by a human pass | 490 | 1,130 (1,045 keyword set + 85 triage-flagged) |
| Dropped: not mehndi / off-topic | (in gates below) | 630 |
| Dropped: quality (blur, tiny, watermark, scene) | — | 144 |
| Dropped: halal screen | — | 43 |
| Dropped: beauty gate | 104 | 31 |
| Dropped: all pre-beauty gates combined | 312 | — |
| **Final keeps** | **74** | **282** (−3 cross-source dupes) = **279** |

The Commons pool is extremely noisy (the word "henna" matches a Finnish
politician's press photos, dolls, plants and events) — the 1,501
unflagged remainder of the non-keyword set was triage-screened and held
~5% mehndi content, nearly all of which the flagged 85 captured.
40 thumbnail-undecidable photos were re-judged at full resolution by the
coordinator: 5 keeps, 24 halal drops (the figurative bridal series —
elephants, peacock birds, deity medallions, bride/groom and cartoon
figures), 9 quality, 2 not-mehndi (an alta dye disc; white body paint).

### Catalogue inventory (353)

- **Difficulty:** Very simple 7 · Simple 49 · Medium 144 · Detailed 91 ·
  Bridal 62. Easiest door (Very simple + Simple) = **56 designs**.
- **Beauty tiers:** 3 → 43 · 2 → 240 · 1 → 70.
- **Placement:** Back hand 90 · Both hands 83 · Feet 63 · Full arm 51 ·
  Front hand 37 · Forearm 22 · Wrist 3 · Legs 3 · Fingers 1.
- **Style:** Traditional 99 · Bridal 93 · Floral 86 · Mandala 37 ·
  Arabic 23 · Modern minimal 8 · Moroccan 7.
- **Licences:** CC BY-SA 4.0 ×212 · CC BY-SA 2.0 ×46 · CC BY 2.0 ×42 ·
  CC0 ×24 · CC BY-SA 3.0 ×17 · CC BY 4.0 ×5 · Public Domain Mark ×4 ·
  Public domain ×2 · CC BY 3.0 ×1.
- One photographer series (Antony Trivet's Kenyan henna documentation)
  contributes 101 distinct designs across all placements — verified
  distinct designs, not duplicates.
- Thin spots, honestly: Fingers (1), Wrist (3), Legs (3), Very simple (7).

### The honest distance to "thousands"

The owner asked for thousands. The verified, lawful, halal, beautiful
yield from ~5,500 screened candidates is **353** — the site prints 353,
never a padded number. That already matches or beats every dedicated
competitor gallery we could verify (330–380). Growth pipeline (in repo,
`tools/ingest.py`): more Openverse query rounds; a Commons category-tree
top-up harvest (the search cap filled before categories were walked);
Unsplash/Pexels/Pixabay rounds **blocked on API keys we do not hold**.
Each future round re-runs: harvest → licence gate → dedupe → halal
screen → quality/beauty gates → ingest.

## Phase 3 — What was built

- **Difficulty doors first** on the homepage (Easiest → Medium → Detailed
  → Bridal), hero panel + editors' picks hand-curated from beauty tier 3.
- **New collections:** /easiest/ /arabic/ /mandala/ /back-hand/
  /front-hand/ /feet/ /kids/ alongside /bridal/ and /eid/; /credits/ lists
  every photo's author, licence and source.
- **Every photo page:** the photo big, difficulty, honest time, occasions,
  elements list, "How to copy this design" steps (built from the photo's
  own elements, in drawing order), download-the-photo, print, save.
- **Beginner Corner rebuilt** as the learn hub: how to use this site
  (find → copy → save/print), how to apply mehndi step by step (cone
  handling, basic strokes, drying), and the five easiest real designs as
  the practice path. Aftercare stays on /about/ with the standards.
- **Kept working:** gallery filters (5-way), My Collection, Bridal
  planner (now incl. Full arm), Mandala Maker (untouched; tests 8/8).
- **SEO:** real-photo titles/descriptions, per-photo descriptive alt
  text, ImageObject schema with creditText + licence + acquireLicensePage,
  image sitemap with licence entries, keyword collection pages.
- **Ads:** settled slots unchanged (page-top, page-bottom, gallery-mid,
  after-steps), still empty — Adsterra registration/keys remain owed;
  no popunder/social bar; no Smartlink (no URL exists).

## Verification (release-blocking checks)

- `tools/verify.py` — **all checks pass**: all 353 photo files exist as
  valid JPEGs at their recorded dimensions; homepage gallery cards ==
  catalogue; **filter truth** — for every difficulty/style/placement/
  occasion/time value, the set the gallery shows equals the set computed
  from the data; every design page exists, shows its photo and its credit;
  every collection page's card count equals the data count; no page still
  claims illustrations; sitemap carries every design URL + image.
- `node tests/maker.test.js` — **8/8 pass** (Mandala Maker untouched).
- Live verification at https://mehndi-studio-bh9.pages.dev (post-deploy,
  9 Dec): homepage 200 with the new real-photo copy and true count;
  /easiest/ and /credits/ 200; a design page 200 showing its live credit
  line; 13 sampled photo files all 200 image/jpeg; a removed old-design
  URL correctly returns 404.

## Deferrals (honest)

- Adsterra registration + keys for this property (slots ship empty).
- "Thousands": 353 verified now; growth pipeline documented above.
- Unsplash/Pexels/Pixabay sourcing needs API keys (owner-held accounts).
