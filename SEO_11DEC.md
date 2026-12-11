# Mehndi Studio — SEO / Query Pass (11 Dec 2026)

Live: https://mehndi-studio-bh9.pages.dev · Branch: `main`
Starting point: masterpiece pass same day (74b456a + d081330), true count
**333** real licensed photos. This pass added the query layer only — no new
images, so the halal/licence gate and every printed count are unchanged.
GSC/Bing query data: **PARKED** (no access this run) — pages below are built
from competitor/query research, not from Search Console. Ranking #1 is the
aim, never promised.

## Query research (11 Dec)
Page 1 for beginner/simple terms is listicles (Malika PK, snippetandink,
wedhaven, wedmegood) ranking with vocabulary: simple mehndi designs for
beginners, gol tikki, Arabic bail, fingertip caps, bracelet band, simple
Arabic/floral/mandala/finger/back-hand, full hand, wedding guest, and
how-to queries (make a mehndi cone / henna paste at home, dye release,
dark stain, removal). Our edges: real credited photographs, honest
difficulty + minutes, per-design copy steps, filters, Mandala Maker —
none of the listicles offer a working studio.

Gap found: the two biggest styles (Traditional 92, Floral 83) and three
big placements (Both hands 81, Forearm+Full arm 69, fingertip work 69)
had **no collection page at all**. Fixed below, from existing data only.

## New real pages (all counts recomputed from data, easiest-first)
- `/floral/` — 83 floral designs + FAQ.
- `/traditional/` — 92 traditional designs + FAQ.
- `/full-hand/` — 81 both-hands matching sets + FAQ.
- `/arm/` — 69 forearm + full-arm designs + FAQ.
- `/finger/` — 69 designs with fingertip work + FAQ.
- `/wedding-guest/` — 77 wedding-occasion, non-bridal designs + FAQ.
- `/how-to-make-mehndi-cone/` — original guide: 25 g small-batch paste
  recipe, 6–12 h dye release, cone rolling/filling, consistency
  troubleshooting, PPD/'black henna' safety, storage; HowTo + FAQPage +
  BreadcrumbList schema; ends with the 4 easiest real designs.
Each collection: unique intro, true count line, easiest-first order,
FAQ, related-collection browse tiles, ItemList/Breadcrumb/FAQ schema,
standard ad slots only. No doorway pages — every page is a distinct,
substantial slice of the catalogue with its own copy.

## SEO fixes on existing pages
- `/easiest/` retitled to the head query: "Simple Mehndi Designs for
  Beginners | Mehndi Studio", H1 "Simple Mehndi Designs — Easiest First"
  (URL unchanged, no redirect needed). Nav label "Easiest" → "Simple
  designs".
- All collections now sort **easiest-first** (difficulty, then minutes)
  and print their true count.
- Internal linking: every design page's Style / Placement / Best-for
  facts now link to the matching collection; homepage browse tiles list
  all 13 collections + the cone guide with true counts; footer links the
  cone guide sitewide; collections cross-link each other.
- Beginner Corner: added the classic beginner-shape vocabulary the
  competitors rank with — gol tikki, Arabic bail, fingertip caps,
  bracelet band (kangan), payal border — each linked to its collection.
- About & Aftercare FAQ: added honest mehndi-removal answer.
- Eid title shortened (61 → ≤60 chars with entity expansion).
- Sitemap: 350 → **357 URLs** (358 pages − 404), 333 image entries, exact.

## Own-result evidence
- `tools/verify.py` (extended with the 6 new collection counts):
  **333 photos, 0 checks failed** — filter truth, collection card counts
  == data counts, credits, sitemap.
- `node tests/maker.test.js`: **8/8 pass**.
- Full audit of 358 built pages: 0 duplicate titles, all titles ≤60,
  all descriptions 140–160, canonical on every page, all JSON-LD parses,
  0 broken internal links, no page mentions 353.
- Easiest-first order mechanically verified on all 10 checked
  collections (floral 83, traditional 92, full-hand 81, arm 69,
  finger 69, wedding-guest 77, easiest 53, bridal 95, eid 53, arabic 23).
- Ads byte-untouched: `assets/js/ads.js` sha256 prefix d9fa0d7a0b4a8b69
  before and after; CSS also untouched. No Popunder/Social Bar; one
  Native max (existing slots only); downloads stay clean.
- Stranger test: headless Chromium screenshots PC 1280 (home) + mobile
  390 (cone guide, floral) — no horizontal overflow, honest 333 count,
  clear doors; a first-time visitor can reach a simple design or the
  cone guide unaided.

## Deferrals (honest)
- GSC/Bing query data PARKED — revisit titles once real queries visible.
- Thin styles not given pages (would be doorway-thin): Modern minimal 6,
  Moroccan 7. Paisley element (185) too broad for its own page.
- Eid collection (53) is exactly the easiest set by data assignment —
  distinct occasion framing/copy, but worth differentiating when the
  catalogue grows.
- Catalogue growth still blocked on lawful supply (no Unsplash/Pexels/
  Pixabay keys); 333 verified, never padded. PIN_PACK.md still stale.
- IndexNow batch result recorded below after deploy.

## Deploy + live verification
Commit f6e10ca pushed to `main` (ls-remote verified); Cloudflare Pages
auto-deployed. Live 200: home, /floral/ /traditional/ /full-hand/ /arm/
 /finger/ /wedding-guest/ /how-to-make-mehndi-cone/ /easiest/ /beginner/
sitemap.xml (357 URLs live); new easiest title and floral count line
verified live. IndexNow: key file 200; batch of 12 URLs accepted —
api.indexnow.org 200 and Bing 200 (the earlier 403 batch issue is gone).
