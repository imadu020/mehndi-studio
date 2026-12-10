# Mehndi Studio — chain steps still owed

The site is **not yet live**. Everything below needs an owner Chrome session
or an external account step; nothing here was invented or faked in the repo.

## Launch
- [ ] Cloudflare Pages project `mehndi-studio` creation + first deploy
      (target URL https://mehndi-studio-bh9.pages.dev). Repo is complete and
      builds clean with `python3 build.py`.

## Ads (Adsterra) — ✅ DONE 10 Dec 2026 (website 6268057; keys wired per
   ADS_WIRE_10DEC.md; Smartlink wired as the labelled footer "Sponsored"
   link via build.py's SMARTLINK constant)
- [x] Register the site with Adsterra (website ID 6268057, Approved).
      `assets/js/ads.js` shipped with all slot codes EMPTY on purpose —
      the loader removes unfilled slots, so no blank box showed.
- [x] Units wired, matching the slot structures already in the pages:
  - `page-top` — 728×90 banner (every page, below the header)
  - `page-bottom` — 300×250 banner + Native (every page, above the footer)
  - `gallery-mid` — 300×250 or Native (in-flow inside the homepage gallery
    grid after the first 24 cards, and inside the bridal / Eid collection
    grids after the first 12 cards; labelled "Advertisement", never
    covering content)
  - `after-steps` — 300×250 (design pages, in the content column directly
    after the step-by-step guide and artist's tip)
- [x] Smartlink — wired 10 Dec 2026 as the labelled footer "Sponsored" link
      only (placement 32774668); the genuine downloads stay clean, exactly
      as planned below. (Was: NOT wired. The site's genuine download is the printable
      design sheet on every design page ("⬇ Download printable sheet" =
      the design's own image file) plus the Print button. The Mandala Maker
      (Wave D, /maker/) adds a second genuine download — the visitor's own
      design as a PNG — also left clean: no Smartlink URL exists for it
      either. When one is issued at registration, the fleet pattern is a
      clearly labelled sponsored link in the footer — `build.py`'s footer
      already accepts a `smartlink` argument, currently called with none.
      The /maker/ page carries the standard empty `page-top` / `page-bottom`
      slot structures, covered by the units owed above.
- Fleet rule held: NO popunder, NO social bar on this site.

## Images owed (pre-existing, media rate-limit)
- [x] DONE 7 Dec 2026: all 22 generated images landed — 18 design images +
      4 step images for the Dot & Petal Wrist Band Beginner Corner design,
      generated in the site's established flat-illustration style at the
      exact referenced paths. Gallery is now 102 of 102 design images and
      20 of 20 beginner step images present; occasion-filter sweep passes
      at 102 cards with zero mismatches.

## Done in the Wave 4 pass (no chain step needed)
- My Collection (device-only localStorage saves) + `/collection/` page.
- "Plan my bridal set" planner on `/bridal/` (printable, saves to My
  Collection), built only from existing Bridal-tier design data.
- `gallery-mid` and `after-steps` slot structures added (empty until keys).
- Privacy page now discloses the localStorage collection.
