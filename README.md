# Mehndi Studio

Free mehndi & henna design gallery — **333 real photographs** of real henna
(rebuilt 9 Dec 2026; the previous 102 AI-generated illustrations were removed
entirely). Every design is halal (flowers, leaves, paisleys, mandalas and
patterns only — no faces, figures, animals or deity imagery) and passed a
beauty curation pass. Each photo has difficulty, honest time estimate,
occasion, style, placement, its elements, and a step-by-step "how to copy
this" guide.

- **Colour:** hard deep henna maroon `#7F1D1D` on pure white.
- **Build:** `python3 build.py` regenerates every page from
  `photos_data.py` (generated — do not hand-edit). `assets/js/*` and
  `assets/css/style.css` are hand-maintained and not touched by the build.
- **Sourcing pipeline:** `tools/ingest.py` + `tools/make_photo_data.py`
  merge the screened finals from the sourcing workspace
  (harvest → licence gate → halal screen → quality gate → beauty gate →
  dedupe) into `photos_data.py`, `photos_licences.json` and
  `assets/img/photos/`. See REBUILD_9DEC.md for the full record and the
  growth pipeline.
- **Verify:** `python3 tools/verify.py` (photo files, filter truth,
  collection counts, sitemap) and `node tests/maker.test.js` (Mandala
  Maker, 8 tests) must both pass before a release.
- **Homepage rows:** "Design of the Day" is a deterministic date-seeded
  rotation; the hero panel and editors' picks are hand-curated from the
  beauty screen's top tier (asserted in build.py).
- **Collections:** /easiest/ /bridal/ /eid/ /arabic/ /mandala/ /back-hand/
  /front-hand/ /feet/ /kids/ plus /credits/ (per-photo attribution).
- **My Collection & Bridal planner:** unchanged from the original build —
  localStorage saves on this device only; the planner assembles Bridal-tier
  designs (now including Full arm) with true total drawing time.
- **Ads:** settled slots (page-top, page-bottom, gallery-mid, after-steps)
  ship empty until Adsterra registration exists; no popunder/social bar.
