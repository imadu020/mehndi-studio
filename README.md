# Mehndi Studio

Free mehndi & henna design gallery — 102 designs, each with difficulty, drawing
time, occasion, style and placement, a step-by-step "how to draw it" guide, and
a printable sheet. Built for every audience: brides, Eid & Diwali wearers,
beginners, kids, party guests and working artists. Global, English, no
Pakistan-only framing.

- **Colour:** hard deep henna maroon `#7F1D1D` on pure white (fleet rule: one
  hard colour per site; distinct from Gulf Settlement Wire's #795548).
- **Build:** `python3 build.py` regenerates every page from
  `designs_data.py` + `designs_data2.py` + `designs_data3.py`. `assets/js/ads.js`
  and `assets/css/style.css` are hand-maintained and not touched by the build.
- **Artwork:** all design images are original AI-generated illustrations
  made for this site and labelled as illustrations on every page (see
  LICENCES.md). The five Beginner Corner lessons also carry per-step
  progress illustrations (`assets/img/steps/`).
- **Homepage rows:** "Design of the Day" is a deterministic date-seeded
  rotation over the whole catalogue; "Trending this week" is an honestly
  labelled editors'-picks row (no view counts exist or are shown).
- **Pinterest:** `PIN_PACK.md` carries a pin title, board, description and
  alt text for every one of the 102 designs.
- **Ads:** fleet-standard Adsterra slot structure ships empty (slots
  self-remove) until the site is registered and keys are issued. No popunder,
  no social bar.
- **Target URL:** https://mehndi-studio.pages.dev (Cloudflare Pages project
  creation is a chain step — see the launch checklist in the delivery report).
