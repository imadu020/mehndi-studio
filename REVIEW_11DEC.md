# Mehndi Studio — Deep Review Remainder (11 Dec 2026, queue #51)

Branch: `main`. Live: https://mehndi-studio-bh9.pages.dev
Starting point: 353-design real-photo rebuild (9 Dec) + Adsterra wiring
(10 Dec, website 6268057). This pass re-audited the whole catalogue
visually and every built page mechanically.

## Phase 1 — Deep review

### Inventory recomputed from data (after removals below)
- **True count now 333** (was 353; 20 removed, see halal audit).
- Difficulty: Very simple 7 · Simple 46 · Medium 133 · Detailed 87 ·
  Bridal 60. Easiest door (Very simple + Simple) = 53, of which 44 are
  ≤20 minutes ("most under 20 minutes" claim holds).
- Style: Traditional 92 · Bridal 90 · Floral 83 · Mandala 32 ·
  Arabic 23 · Moroccan 7 · Modern minimal 6.
- Placement: Back hand 86 · Both hands 81 · Feet 59 · Full arm 50 ·
  Front hand 32 · Forearm 19 · Legs 3 · Wrist 2 · Fingers 1.
- Occasions: Party 238 · Wedding 137 · Festivals 133 · Eid 53 ·
  Daily 53 · Kids 31.
- Sources: Wikimedia Commons 267 · Openverse 66. Licences: CC BY-SA 4.0
  ×202, CC BY-SA 2.0 ×44, CC BY 2.0 ×35, CC0 ×23 (+1 "CC0 1.0"),
  CC BY-SA 3.0 ×17, CC BY 4.0 ×5, Public Domain Mark ×3, Public domain
  ×2, CC BY 3.0 ×1. No NC/ND. Every photo has author + licence +
  source page in data, on its design page, and on /credits/.

### Halal / quality audit — ALL 353 photos eyeballed (8 contact sheets)
Motifs were clean throughout (floral/paisley/mandala/geometric/Arabic;
the 4 peacock-feather-pattern, heart-leaf, lotus and feather designs
are pattern-only, kept). But 20 photos violated the gates as pictures:
- **Faces/portraits in the photograph (12 removed):**
  bracelet-band-jaali-lattice-wrist (child's face), paisley-floral-palm,
  paisley-jaali-lattice-forearm, bridal-paisley-jaali-lattice-back-hand-v,
  paisley-floral-both-hands-xiii, paisley-floral-forearm,
  bridal-paisley-jaali-lattice-full-arm-xiii,
  bridal-jaali-lattice-floral-both-hands, and the mandala-fingertip-palm
  series ×4 (half-face at frame edge).
- **Watermarked (6 removed):** floral-vine-back-hand,
  mandala-bracelet-band-back-hand, bracelet-band-anklet-feet,
  anklet-jaali-lattice-feet, rose-floral-back-hand-iii,
  mandala-paisley-forearm-ii (all "Henna Kauai"/Catana marks).
- **Blue-black jagua/tattoo stain, not henna (2 removed):**
  line-swirl-feet, vine-leaf-feet — these contradicted the site's own
  "real henna / avoid black henna" safety copy.
Removed from photos_data.py, photos_licences.json, photo files and
design pages; every count on the site recomputes from data, so the
site now prints **333** everywhere (verified: no built page mentions
353). README/LICENCES counts updated to match.

### YOUR OWN RESULT / truth audit
- `tools/verify.py`: **333 photos, 0 checks failed** — every photo file
  exists as a valid JPEG at recorded dimensions, homepage cards ==
  catalogue, filter truth for every difficulty/style/placement/
  occasion/time value, every design page shows its photo + credit,
  every collection card count == data count, sitemap carries every
  design URL + image.
- `node tests/maker.test.js`: **8/8 pass**.
- All 351 built pages: 0 broken internal links, 0 duplicate titles,
  all JSON-LD parses (HowTo ×333, ImageObject ×333 with creditText/
  licence/acquireLicensePage, BreadcrumbList, ItemList, FAQPage).
- Sitemap: 350 URLs (351 pages minus 404), 333 image entries — exact.
- Download = the design's own JPEG (`download` attr, verified 200);
  Print stylesheet hides header/footer/ads/related and fits the photo
  to the page. Smartlink stays footer-only labelled "Sponsored";
  downloads stay clean. No Popunder/Social Bar anywhere; settled
  Adsterra keys untouched (page-top 728×90, page-bottom 300×250+Native,
  gallery-mid, after-steps).

### Stranger test (headless Chromium screenshots, PC 1280 + mobile 390)
Homepage first screen: deep maroon field, honest 333 count, halal
promise, clear doors — photography leads below. /easiest/ and a design
page on mobile: no horizontal overflow, readable type, photo reachable
by one scroll. A first-time visitor can find an easy design
(Easiest door → card → Download/Print) unaided.

### Competitor refresh (11 Dec search)
Page 1 for beginner terms is still listicles/blogs (mehndidesigning,
Malika, blogspot) plus one interactive studio (mymehndidesigns).
Our edges hold: difficulty-first doors with honest times, per-design
copy steps, credited real photos, filters, kids collection, Mandala
Maker. Idea noted (not built): name the classic beginner shapes
(gol tikki, Arabic bail, fingertip caps, bracelet band) explicitly in
Beginner Corner copy — Malika ranks with that vocabulary.

## Phase 2 — Six-axis fixes shipped
1. **SEO (main defect):** 359/372 titles were >60 chars and 359
   descriptions outside 140–160. New design-title template
   ("{Name} Mehndi | Mehndi Studio"), shortened collection titles, and
   a central `_fit_title`/`_fit_desc` guard in `head()` so no future
   page can regress. Result: **all 351 pages title ≤60, description
   140–160, zero duplicates.**
2. **Internal linking:** "You may also like" took the first 3 catalogue
   matches (same cards everywhere). Now scored by style + placement +
   difficulty + shared elements — 234 distinct related targets.
3. **Mobile:** 44px minimum touch targets for nav links, filter/planner
   selects, save buttons, maker options/swatches and buttons.
4. **Performance:** hero panel first photo `fetchpriority="high"`,
   other panel photos lazy (cards already lazy with width/height).
5. **Interface/animation/working/ads:** already at winner-craft standard
   from the 8–9 Dec passes (maroon field bands, white canvas, reduced-
   motion support, focus rings); verified, not churned. Ads byte-
   untouched.

## Deferrals (honest)
- Catalogue growth toward "thousands": still blocked on lawful supply
  (Unsplash/Pexels/Pixabay API keys not held; pipeline in tools/ingest.py).
  333 verified, never padded.
- Thin spots: Fingers 1, Wrist 2, Legs 3, Very simple 7.
- Beginner-shape vocabulary copy (gol tikki etc.) — noted above.
- PIN_PACK.md still references the pre-audit catalogue (internal doc,
  not served as a page; regenerate before any Pinterest push).

## Deploy + live verification
Pushed to `main`; Cloudflare Pages auto-deployed. Live checks: homepage
prints 333, /easiest/ /credits/ design page sitemap photo all 200,
removed design URL correctly 404, new title template live. IndexNow:
key file live (200); Bing single-URL submission accepted (202);
batch submission returned 403 from both api.indexnow.org and Bing —
retry batch later, sitemap is exact meanwhile.
