# Adsterra wiring — 10 Dec 2026

Adsterra website **6268057** (mehndi-studio-bh9.pages.dev, Approved). Keys
wired into `assets/js/ads.js` `ADS_CONFIG` (full keys in
`~/workspace/adsterra-inventory/ADSTERRA_KEYS_9DEC.md`, site 50):

- `page-top` → Banner 728×90, placement 32774711, bauval.org
- `page-bottom` → Banner 300×250, placement 32774702, bauval.org
- `page-bottom` → Native Banner, placement 32774648, bauval.org
- `gallery-mid` + `after-steps` → the same 300×250 placement
- Smartlink, placement 32774668 → labelled footer "Sponsored" link only,
  via build.py's `SMARTLINK` constant (the `footer(smartlink=...)` default).
  The site's genuine downloads (printable design sheets, Mandala Maker PNG)
  stay clean — no download hook, per the site's own CHAIN_OWED plan.

NO Popunder, NO Social Bar (fleet rule). Site rebuilt with `python3 build.py`;
page changes are the footer Sponsored link plus the homepage's daily
featured-design rotation (the build working as designed).

Tests: maker 8/8.
