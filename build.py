#!/usr/bin/env python3
"""Mehndi Studio — static site generator. Run: python3 build.py
Emits the whole site into the repo root. assets/js/ads.js and assets/css
are hand-maintained and NOT touched by this script (fleet pattern)."""
import json, os, secrets, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from designs_data import DESIGNS
from designs_data2 import DESIGNS2
from designs_data3 import DESIGNS3

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://mehndi-studio-bh9.pages.dev"
BRAND = "#7F1D1D"  # deep henna maroon — hard colour, pure white canvas
NAME = "Mehndi Studio"
ALL = DESIGNS + DESIGNS2 + DESIGNS3

# Beginner Corner designs that carry per-step progress images
# (assets/img/steps/<slug>-step<N>.jpg, N = 1..4)
STEP_VISUAL = ["tiny-finger-vines", "single-mandala-palm", "dot-petal-wrist-band",
               "one-flower-back-hand", "simple-paisley-palm"]

# Editor's picks for the homepage "Trending this week" row — hand-picked by
# the studio, honestly labelled as our picks (no view counts exist or are shown).
TRENDING_PICKS = ["karva-chauth-moon-sieve", "indo-arabic-shaded-rose",
                  "arabic-vine-trail", "classic-bridal-front"]

GSC_TOKEN = "4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo"
BING_TOKEN = "1E87C6B7FD19545AFC1FB12AB9DDC39A"

# ---------- fleet directory footer (copied from the fleet standard) ----------
FLEET_DIR = open(os.path.join(ROOT, "fleet_dir.html"), encoding="utf-8").read() \
    if os.path.exists(os.path.join(ROOT, "fleet_dir.html")) else ""

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))

def head(title, desc, path, og_img=None, extra_ld=None, pin_desc=None):
    url = BASE + path
    og = og_img or (BASE + "/assets/og.png")
    ld = ""
    if extra_ld:
        ld = ('<script type="application/ld+json">\n'
              + json.dumps(extra_ld, indent=2) + "\n</script>\n")
    pin = ""
    if pin_desc:
        pin = f'<meta name="pinterest" content="nopin" />\n'  # placeholder removed below
        pin = ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="google-site-verification" content="{GSC_TOKEN}">
<meta name="msvalidate.01" content="{BING_TOKEN}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og}">
<meta property="og:site_name" content="Mehndi Studio">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<meta name="theme-color" content="#7F1D1D">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
{ld}</head>
"""

HEADER = f"""<body>
<header class="site-head">
  <a class="logo" href="/"><img class="logo-mark" src="/logo.svg" alt="" width="36" height="36">Mehndi<em>Studio</em></a>
  <span class="badge-free">{len(ALL)} free designs · step-by-step</span>
  <nav>
    <a href="/">Gallery</a>
    <a href="/collection/">My Collection <span class="coll-count" data-coll-count hidden></span></a>
    <a href="/maker/">Mandala Maker</a>
    <a href="/beginner/">Beginner Corner</a>
    <a href="/bridal/">Bridal</a>
    <a href="/eid/">Eid</a>
    <a href="/about/">About &amp; Aftercare</a>
  </nav>
</header>
"""

def footer(smartlink=""):
    sl = ""
    if smartlink:
        sl = f' · <a href="{smartlink}" target="_blank" rel="sponsored noopener">Sponsored</a>'
    return f"""{FLEET_DIR}
<footer class="site-foot">{NAME} — free mehndi &amp; henna designs with step-by-step guides. All artwork is original illustration created for this site. · <a href="/#all-our-websites">All our websites</a>{sl} · <a href="/privacy/">Privacy</a></footer>
<script src="/assets/js/ads.js" defer></script>
</body>
</html>
"""

AD_TOP = '<div class="ad-slot" data-slot="page-top"></div>\n'
AD_BOTTOM = '<div class="ad-slot" data-slot="page-bottom"></div>\n'
AD_MID = '<div class="ad-slot" data-slot="gallery-mid"></div>\n'
AD_AFTER_STEPS = '<div class="ad-slot" data-slot="after-steps"></div>\n'
COLL_JS = '<script src="/assets/js/collection.js" defer></script>\n'

def _icon(paths):
    return ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true">' + paths + '</svg>')

ICON_CLOCK = _icon('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
ICON_DL = _icon('<path d="M12 4v12"/><path d="m7 11 5 5 5-5"/><path d="M4 20h16"/>')
ICON_PRINT = _icon('<path d="M6 9V4h12v5"/><rect x="4" y="9" width="16" height="8" rx="1.5"/>'
                   '<path d="M6 14h12v6H6z"/>')
ICON_PENCIL = _icon('<path d="M4 20h4L19.5 8.5a2.1 2.1 0 0 0-3-3L5 17z"/><path d="m13.5 6.5 3 3"/>')
ICON_UNDO = _icon('<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>')

def card(d):
    occ = "|".join(d["occasions"])  # pipe-joined: occasion names contain spaces
    t = d["minutes"]
    tband = "t1" if t < 10 else ("t2" if t <= 20 else ("t3" if t <= 40 else "t4"))
    return f"""<article class="card" data-slug="{d['slug']}" data-difficulty="{esc(d['difficulty'])}" data-occasions="{esc(occ)}" data-style="{esc(d['style'])}" data-placement="{esc(d['placement'])}" data-time="{tband}">
  <a href="/designs/{d['slug']}/"><img src="/assets/img/{d['slug']}.jpg" alt="{esc(d['name'])} mehndi design — illustration" loading="lazy" width="600" height="800"></a>
  <div class="card-body">
    <h3><a href="/designs/{d['slug']}/">{esc(d['name'])}</a></h3>
    <p class="facts"><span class="chip diff">{esc(d['difficulty'])}</span> <span class="chip">{ICON_CLOCK} {t} min</span> <span class="chip">{esc(d['style'])}</span> <span class="chip">{esc(d['placement'])}</span></p>
    <p class="save-row"><button class="save-btn" type="button" data-save="{d['slug']}" aria-pressed="false">♡ Save to My Collection</button></p>
  </div>
</article>"""

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)

# ================= HOME (gallery + filters) =================
def home():
    import datetime
    diffs = ["Very simple", "Simple", "Medium", "Detailed", "Bridal"]
    occs = ["Eid", "Diwali", "Wedding", "Party", "Daily", "Kids", "Festivals",
            "Karva Chauth", "Teej", "Baby shower", "Engagement"]
    styles = sorted({d["style"] for d in ALL})
    places = ["Front hand", "Back hand", "Fingers", "Wrist", "Forearm", "Feet", "Legs", "Both hands"]
    # Design of the Day: deterministic date-seeded rotation over the whole
    # catalogue — same pick all day, changes daily, no data invented.
    dotd = ALL[datetime.date.today().toordinal() % len(ALL)]
    by_slug = {d["slug"]: d for d in ALL}
    picks = [by_slug[s] for s in TRENDING_PICKS]
    # Hero product panel: three real designs from the gallery itself.
    panel = [by_slug[s] for s in ("classic-bridal-front", "arabic-vine-trail",
                                  "single-mandala-palm")]
    panel_html = "\n".join(
        f'    <a href="/designs/{d["slug"]}/"><img src="/assets/img/{d["slug"]}.jpg" '
        f'alt="{esc(d["name"])} mehndi design — illustration" width="600" height="800"></a>'
        for d in panel)
    def opts(vals):
        return "".join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in vals)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": NAME, "url": BASE + "/"},
        {"@type": "ItemList", "name": "Mehndi designs", "numberOfItems": len(ALL),
         "itemListElement": [{"@type": "ListItem", "position": i + 1,
                              "url": f"{BASE}/designs/{d['slug']}/", "name": d["name"]}
                             for i, d in enumerate(ALL)]}]}
    all_cards = [card(d) for d in ALL]
    grid_first = chr(10).join(all_cards[:24])
    grid_rest = chr(10).join(all_cards[24:])
    body = HEADER + AD_TOP + f"""
<main>
<section class="hero band">
  <p class="eyebrow eyebrow-light">Mehndi Studio · Free henna designs</p>
  <h1>Find a mehndi design you love — and learn to draw it <span class="hl">yourself.</span></h1>
  <p class="lede">{len(ALL)} free henna designs — very simple first-timers, Eid favourites, full bridal sets — each with its difficulty, how long it takes, and a step-by-step guide to draw it.</p>
  <p class="lede honest-note">One honest note: every picture here is an original illustration, not a photograph — your own hand-drawn result will have its own character, and that's the charm.</p>
  <p class="hero-links"><a class="btn btn-light" href="/maker/">{ICON_PENCIL} Design your own — Mandala Maker</a> <a class="btn btn-outline-light" href="/beginner/">New to mehndi? Start in the Beginner Corner →</a> <a class="btn btn-outline-light" href="/bridal/">Bridal collection</a> <a class="btn btn-outline-light" href="/bridal/#planner">Plan my bridal set</a></p>
  <div class="proof-row">
    <div class="stat"><span class="stat-num">{len(ALL)}</span><span class="stat-label">free designs</span></div>
    <div class="stat"><span class="stat-num">{len(diffs)}</span><span class="stat-label">difficulty levels</span></div>
    <div class="stat"><span class="stat-num">{len(STEP_VISUAL) * 4}</span><span class="stat-label">step-by-step pictures</span></div>
    <div class="stat"><span class="stat-num">0</span><span class="stat-label">sign-ups, ever</span></div>
  </div>
  <div class="hero-panel">
{panel_html}
  </div>
</section>
<section class="dotd">
  <p class="eyebrow">Featured today</p>
  <h2>Design of the Day</h2>
  <p class="lede">One design featured each day, rotating through the whole collection — today's is the <strong>{esc(dotd['name'])}</strong> ({esc(dotd['difficulty'])}, about {dotd['minutes']} minutes).</p>
  <div class="grid">
{card(dotd)}
  </div>
</section>
<section class="trending band band-tint">
  <p class="eyebrow">Studio picks</p>
  <h2>Trending this week — our editors' picks</h2>
  <p class="lede">Hand-picked by the studio from the newest additions and all-time favourites. Chosen by us, not by a counter.</p>
  <div class="grid">
{chr(10).join(card(d) for d in picks)}
  </div>
</section>
<section class="filters" id="gallery">
  <p class="eyebrow">The gallery</p>
  <h2>Browse all {len(ALL)} designs</h2>
  <div class="filter-row">
    <label>Difficulty <select id="f-difficulty"><option value="">All levels</option>{opts(diffs)}</select></label>
    <label>Occasion <select id="f-occasion"><option value="">All occasions</option>{opts(occs)}</select></label>
    <label>Style <select id="f-style"><option value="">All styles</option>{opts(styles)}</select></label>
    <label>Placement <select id="f-placement"><option value="">All placements</option>{opts(places)}</select></label>
    <label>Time <select id="f-time"><option value="">Any time</option><option value="t1">Under 10 min</option><option value="t2">10–20 min</option><option value="t3">20–40 min</option><option value="t4">Over 40 min</option></select></label>
  </div>
  <p class="count" id="result-count"></p>
  <div class="grid">
{grid_first}
  </div>
{AD_MID}  <div class="grid">
{grid_rest}
  </div>
  <p class="empty" id="no-results" hidden>No design matches that mix yet — try removing one filter.</p>
</section>
<section class="collections band band-tint">
  <p class="eyebrow">Tools &amp; collections</p>
  <div class="strip">
  <div><h2>Mandala Maker</h2><p>Draw on one wedge and watch your strokes mirror into a full mandala — henna-brown inks on paper, skin tones or a hand outline. Download it as a PNG or save it as your design in My Collection.</p><a class="btn" href="/maker/">Design your own →</a></div>
  <div><h2>Beginner Corner</h2><p>Your first five designs, in the order to learn them — from a 5-minute finger vine to a full simple palm.</p><a class="btn" href="/beginner/">Start learning →</a></div>
  <div><h2>Bridal Collection</h2><p>Full-hand classics, arms to the elbow, bridal feet — plus the modern minimal set for brides who want less.</p><a class="btn" href="/bridal/">See bridal designs →</a></div>
  <div><h2>Eid Collection</h2><p>Chaand (moon) designs, quick Eid-morning flowers and full festive palms, ready for Chaand Raat.</p><a class="btn" href="/eid/">See Eid designs →</a></div>
  </div>
</section>
<section class="closing band">
  <p class="eyebrow eyebrow-light">Mehndi Studio</p>
  <h2>Find a mehndi design you love — and learn to draw it yourself.</h2>
  <p class="closing-lede">Browse the full gallery, save favourites to <a href="/collection/">My Collection</a> on this device, or <a href="/bridal/#planner">plan a complete bridal set</a> in under a minute.</p>
  <p class="closing-cta"><a class="btn btn-light" href="#gallery">Browse all {len(ALL)} designs</a> <a class="btn btn-outline-light" href="/maker/">Design your own</a></p>
  <p class="fine">Every picture on this site is an original illustration, not a photograph — your own hand-drawn result will have its own character, and that's the charm. Free, no sign-up, nothing to buy.</p>
</section>
</main>
""" + AD_BOTTOM + '<script src="/assets/js/gallery.js" defer></script>\n' + COLL_JS + footer()
    write("index.html", head(f"Mehndi Studio — {len(ALL)} Free Mehndi & Henna Designs with Step-by-Step Guides",
          f"Browse {len(ALL)} free mehndi designs with difficulty, time and occasion for each — very simple beginner designs, Eid favourites and full bridal sets, every one with a step-by-step drawing guide.",
          "/", extra_ld=ld) + body)

# ================= DESIGN PAGES =================
def design_page(d):
    steps_ld = {"@type": "HowTo", "name": f"How to draw the {d['name']} mehndi design",
                "totalTime": f"PT{d['minutes']}M",
                "step": [{"@type": "HowToStep", "position": i + 1, "text": s}
                         for i, s in enumerate(d["steps"])]}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": d["name"],
         "item": f"{BASE}/designs/{d['slug']}/"}]}
    img_ld = {"@type": "ImageObject", "contentUrl": f"{BASE}/assets/img/{d['slug']}.jpg",
              "caption": f"{d['name']} mehndi design — original illustration"}
    ld = {"@context": "https://schema.org", "@graph": [steps_ld, crumbs, img_ld]}
    rel = [x for x in ALL if x is not d and (x["style"] == d["style"] or x["difficulty"] == d["difficulty"])][:3]
    def step_li(i, s):
        img = ""
        if d["slug"] in STEP_VISUAL and os.path.exists(
                os.path.join(ROOT, "assets", "img", "steps", f"{d['slug']}-step{i + 1}.jpg")):
            img = (f'<img class="step-img" src="/assets/img/steps/{d["slug"]}-step{i + 1}.jpg" '
                   f'alt="{esc(d["name"])} — step {i + 1} in progress, illustration" loading="lazy" width="300" height="400">')
        return f"<li>{esc(s)}{img}</li>"
    steps_html = "\n".join(step_li(i, s) for i, s in enumerate(d["steps"]))
    occ_links = " · ".join(d["occasions"])
    body = HEADER + AD_TOP + f"""
<main>
<article class="design">
  <section class="page-hero band">
  <nav class="crumbs"><a href="/">Gallery</a> › <span>{esc(d['name'])}</span></nav>
  <p class="eyebrow">{esc(d['style'])} design · {esc(d['difficulty'])}</p>
  <h1>{esc(d['name'])} — mehndi design</h1>
  <p class="lede">{esc(d['blurb'])}</p>
  </section>
  <div class="design-main">
    <figure class="design-fig">
      <img src="/assets/img/{d['slug']}.jpg" alt="{esc(d['name'])} mehndi design — illustration" width="600" height="800">
      <figcaption>Original illustration created for Mehndi Studio — your result will vary with your cone and hand, and that's the charm.</figcaption>
    </figure>
    <div class="design-side">
      <table class="facts-table">
        <tr><th>Difficulty</th><td>{esc(d['difficulty'])}</td></tr>
        <tr><th>Time to draw</th><td>About {d['minutes']} minutes</td></tr>
        <tr><th>Best for</th><td>{esc(occ_links)}</td></tr>
        <tr><th>Style</th><td>{esc(d['style'])}</td></tr>
        <tr><th>Placement</th><td>{esc(d['placement'])}</td></tr>
      </table>
      <p class="dl-row"><a class="btn" href="/assets/img/{d['slug']}.jpg" download>{ICON_DL} Download printable sheet</a> <button class="btn ghost" onclick="window.print()">{ICON_PRINT} Print</button> <button class="btn ghost save-btn" type="button" data-save="{d['slug']}" aria-pressed="false">♡ Save to My Collection</button></p>
      <p class="pin-note">Saving to Pinterest? The tall image above is pin-ready — pin it straight from this page. Saving here? My Collection lives on this device only — no account, nothing uploaded.</p>
      <h2>How to draw it</h2>
      <ol class="steps">{steps_html}</ol>
      <p class="tip"><strong>Artist's tip:</strong> {esc(d['tip'])}</p>
{AD_AFTER_STEPS}    </div>
  </div>
</article>
<section class="related"><h2>You may also like</h2><div class="grid">
{chr(10).join(card(x) for x in rel)}
</div></section>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write(f"designs/{d['slug']}/index.html",
          head(f"{d['name']} Mehndi Design — {d['difficulty']}, {d['minutes']} min | Mehndi Studio",
               f"{d['name']}: a {d['difficulty'].lower()} {d['style'].lower()} mehndi design for {occ_links.lower()}, about {d['minutes']} minutes, with a step-by-step drawing guide and printable sheet.",
               f"/designs/{d['slug']}/", og_img=f"{BASE}/assets/img/{d['slug']}.jpg", extra_ld=ld) + body)

# ================= COLLECTION PAGES =================
def collection(slugpath, title, desc, h1, intro, designs, faq=None, extra_html="", extra_scripts="", eyebrow="Collection"):
    ld_items = {"@context": "https://schema.org", "@graph": [
        {"@type": "ItemList", "name": title, "numberOfItems": len(designs),
         "itemListElement": [{"@type": "ListItem", "position": i + 1,
                              "url": f"{BASE}/designs/{d['slug']}/", "name": d["name"]}
                             for i, d in enumerate(designs)]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": h1, "item": BASE + "/" + slugpath + "/"}]}]}
    if faq:
        ld_items["@graph"].append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq]})
    faq_html = ""
    if faq:
        faq_html = '<section class="faq"><h2>Questions</h2>' + "".join(
            f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq) + "</section>"
    coll_cards = [card(d) for d in designs]
    if len(coll_cards) > 12:
        grid_html = ('<div class="grid">\n' + chr(10).join(coll_cards[:12]) +
                     '\n</div>\n' + AD_MID + '<div class="grid">\n' +
                     chr(10).join(coll_cards[12:]) + '\n</div>')
    else:
        grid_html = '<div class="grid">\n' + chr(10).join(coll_cards) + '\n</div>'
    body = HEADER + AD_TOP + f"""
<main>
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>{esc(h1)}</span></nav>
<p class="eyebrow">{esc(eyebrow)}</p>
<h1>{esc(h1)}</h1>
<p class="lede">{esc(intro)}</p>
</section>
{extra_html}
{grid_html}
{faq_html}
</main>
""" + AD_BOTTOM + extra_scripts + COLL_JS + footer()
    write(f"{slugpath}/index.html", head(title, desc, "/" + slugpath + "/", extra_ld=ld_items) + body)

def beginner():
    order = ["tiny-finger-vines", "single-mandala-palm", "dot-petal-wrist-band",
             "one-flower-back-hand", "simple-paisley-palm"]
    by = {d["slug"]: d for d in ALL}
    designs = [by[s] for s in order]
    steps_html = "".join(
        f'<li><a href="/designs/{d["slug"]}/"><strong>Lesson {i+1}: {esc(d["name"])}</strong></a> — {esc(d["difficulty"])}, about {d["minutes"]} minutes. {esc(d["blurb"])}</li>'
        for i, d in enumerate(designs))
    def step_strip(d):
        figs = ""
        for n in range(1, 5):
            if os.path.exists(os.path.join(ROOT, "assets", "img", "steps", f"{d['slug']}-step{n}.jpg")):
                figs += (f'<figure><img src="/assets/img/steps/{d["slug"]}-step{n}.jpg" '
                         f'alt="{esc(d["name"])} — step {n} in progress, illustration" loading="lazy" width="300" height="400">'
                         f'<figcaption>Step {n}</figcaption></figure>')
        if not figs:
            return ""
        return (f'<h3><a href="/designs/{d["slug"]}/">{esc(d["name"])}</a> — watch it grow</h3>'
                f'<div class="step-imgs">{figs}</div>')
    strips_html = "".join(step_strip(d) for d in designs)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ItemList", "name": "Beginner Corner — your first five mehndi designs",
         "numberOfItems": 5,
         "itemListElement": [{"@type": "ListItem", "position": i + 1,
                              "url": f"{BASE}/designs/{d['slug']}/", "name": d["name"]}
                             for i, d in enumerate(designs)]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Beginner Corner", "item": BASE + "/beginner/"}]}]}
    body = HEADER + AD_TOP + f"""
<main>
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>Beginner Corner</span></nav>
<p class="eyebrow">Learn · Start here</p>
<h1>Beginner Corner — your first five designs</h1>
<p class="lede">Never held a henna cone? Learn in this order. Each design teaches one new skill, and by Lesson 5 you will be drawing the paisley that sits inside almost every traditional design. All five together take under an hour of practice.</p>
</section>
<ol class="lessons">{steps_html}</ol>
<section class="step-visuals"><h2>See every step — in pictures</h2>
<p>Each lesson builds in four strokes. These pictures show the same design growing step by step, so you can copy exactly what each stage should look like before you move on.</p>
{strips_html}</section>
<section class="faq"><h2>Before you start</h2>
<h3>What do I need?</h3><p>One henna cone (natural, brown henna — see the safety note on our <a href="/about/">About &amp; Aftercare</a> page), a tissue, and a steady table. Nothing else.</p>
<h3>How long does the colour last?</h3><p>Natural henna stains for 1–3 weeks depending on where it is (palms last longest) and how long the paste stayed on. Leave paste on at least 2 hours; overnight gives the deepest colour.</p>
<h3>My lines are shaky. Is that normal?</h3><p>Completely. Rest both elbows on the table, squeeze gently, and keep the cone moving — slow, hovering lines wobble more than steady ones.</p>
</section>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("beginner/index.html",
          head("Beginner Corner — Learn Mehndi in 5 Simple Designs | Mehndi Studio",
               "New to henna? Learn mehndi step by step with five very simple designs in the right order — finger vines, mandala palm, wrist band, first flower and the classic paisley.",
               "/beginner/", extra_ld=ld) + body)

def designs_index():
    groups = {}
    for d in ALL:
        groups.setdefault(d["difficulty"], []).append(d)
    order = ["Very simple", "Simple", "Medium", "Detailed", "Bridal"]
    secs = ""
    for g in order:
        items = "".join(f'<li><a href="/designs/{d["slug"]}/">{esc(d["name"])}</a> — {d["minutes"]} min · {esc(d["style"])} · {esc(d["placement"])}</li>' for d in groups[g])
        secs += f'<h2>{esc(g)} designs</h2><ul class="plain-list">{items}</ul>'
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "All mehndi designs",
          "numberOfItems": len(ALL),
          "itemListElement": [{"@type": "ListItem", "position": i + 1,
                               "url": f"{BASE}/designs/{d['slug']}/", "name": d["name"]}
                              for i, d in enumerate(ALL)]}
    body = HEADER + AD_TOP + f"""
<main>
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>All designs A–Z by level</span></nav>
<p class="eyebrow">Full index</p>
<h1>All {len(ALL)} mehndi designs, by level</h1>
<p class="lede">Every design on the site, grouped from very simple to full bridal. Prefer pictures? Use the <a href="/#gallery">gallery with filters</a> instead.</p>
</section>
{secs}
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("designs/index.html",
          head(f"All {len(ALL)} Mehndi Designs by Level | Mehndi Studio",
               f"The complete Mehndi Studio index: {len(ALL)} henna designs grouped by difficulty, with time, style and placement for each.",
               "/designs/", extra_ld=ld) + body)

def about():
    faq = [("Is mehndi safe?",
            "Natural henna — a green-brown powder mixed into a brown paste — has been used on skin for thousands of years and is generally safe. Avoid anything sold as 'black henna': it can contain PPD, a chemical that can burn skin and cause lifelong allergies. Real henna is never jet black and never stains instantly."),
           ("How do I make the colour darker?",
            "Leave the paste on longer (4–6 hours or overnight), keep the design warm, and avoid water for the first 12 hours after removing the paste. The stain darkens over the following 24–48 hours."),
           ("How long does a design last?",
            "Typically 1–3 weeks. Palms and soles stain darkest and last longest; the backs of hands fade sooner."),
           ("Can children use henna?",
            "Natural henna is traditionally used for children at festivals, but always patch-test a small dot first, use only natural (never 'black') henna, and supervise application.")]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq)
    body = HEADER + AD_TOP + f"""
<main>
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>About &amp; Aftercare</span></nav>
<p class="eyebrow">About</p>
<h1>About mehndi — and how to look after it</h1>
<p class="lede">Mehndi is the art of drawing with henna paste — a plant dye used across South Asia, the Middle East and East Africa for weddings, Eid, Diwali and every celebration in between. Mehndi Studio collects designs for everyone: brides, beginners, children, party guests and working artists looking for fresh layouts.</p>
</section>
<h2>Aftercare: the five rules of a deep stain</h2>
<ol class="steps">
<li>Let the paste dry fully, then leave it on — 2 hours minimum, 4–6 for events, overnight for brides.</li>
<li>Seal it once dry with a lemon-and-sugar dab to keep the paste moist and in place.</li>
<li>Remove the paste by scraping, never by washing, and rub a natural oil (coconut or mustard) over the design.</li>
<li>Keep water off the design for the first 12 hours if you can.</li>
<li>Expect the colour to bloom: orange at first, deep maroon-brown by day two.</li>
</ol>
<h2>Safety, plainly</h2>
{faq_html}
<p>All artwork on this site is original illustration made for Mehndi Studio — designs are shown as illustrations, not photographs, so your own result will have its own character.</p>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("about/index.html",
          head("About Mehndi & Henna Aftercare | Mehndi Studio",
               "What mehndi is, the five aftercare rules for a deep stain, and honest safety guidance — including why to avoid 'black henna'.",
               "/about/", extra_ld=ld) + body)

def privacy():
    body = HEADER + f"""
<main>
<section class="page-hero band">
<p class="eyebrow">Privacy</p>
<h1>Privacy</h1>
<p class="lede">Mehndi Studio is a static website. We run no accounts, no sign-ups, no comments and no contact forms, and we collect no personal information about you.</p>
</section>
<h2>What runs on this site</h2>
<p>Pages are plain files. The gallery filters work entirely in your browser. Downloading a printable sheet simply downloads the image file — nothing is uploaded anywhere.</p>
<h2>Advertising</h2>
<p>When advertising is enabled on this site it is served by Adsterra, which may use cookies to measure and personalise ads. You can clear or block cookies in your browser settings at any time; the site works fully without them.</p>
<h2>Analytics</h2>
<p>If analytics are enabled, they are aggregate page-view statistics only (which pages are popular), never individual profiles.</p>
<h2>My Collection</h2>
<p>Designs you save with the ♡ button are stored only in your own browser's local storage on this device. Designs you draw in the Mandala Maker and save are stored in exactly the same place, in the same collection — as your own designs, kept separate from the gallery counts. Nothing is ever uploaded, never sent to us, and everything disappears if you clear your browser data. No account is involved.</p>
</main>
""" + COLL_JS + footer()
    write("privacy/index.html", head("Privacy | Mehndi Studio",
          "Mehndi Studio privacy: no accounts, no sign-ups, no personal data collected.", "/privacy/") + body)

def notfound():
    body = HEADER + """
<main>
<section class="page-hero band">
<p class="eyebrow">Page not found</p>
<h1>That page has faded away</h1>
<p class="lede">Like henna after three weeks, this page is gone. The designs are all still here though:</p>
</section>
<p><a class="btn" href="/">Browse the gallery →</a></p>
</main>
""" + COLL_JS + footer()
    write("404.html", head("Page not found | Mehndi Studio", "Page not found.", "/404.html") + body)

# ================= BRIDAL SET PLANNER (on /bridal/) =================
# Groups map onto real placements in the data; only Bridal-tier designs are
# offered, and every time shown is that design's own recorded minutes.
PLAN_GROUPS = [("hands-front", "Hands — front (palms)", "Front hand"),
               ("hands-back", "Hands — back", "Back hand"),
               ("both-hands", "Both hands — one matching set", "Both hands"),
               ("arms", "Arms & forearms", "Forearm"),
               ("feet", "Feet & ankles", "Feet"),
               ("legs", "Legs", "Legs")]

def planner_html():
    bridal = [d for d in ALL if d["difficulty"] == "Bridal"]
    controls = ""
    for gid, label, placement in PLAN_GROUPS:
        group = [d for d in bridal if d["placement"] == placement]
        if not group:
            continue
        opts = '<option value="">— none —</option>'
        for i, d in enumerate(group):
            sel = " selected" if i == 0 else ""
            opts += (f'<option value="{d["slug"]}" data-minutes="{d["minutes"]}"{sel}>'
                     f'{esc(d["name"])} — {d["minutes"]} min</option>')
        controls += (f'<label>{esc(label)} <select class="plan-select" data-group="{gid}" '
                     f'data-label="{esc(label)}">{opts}</select></label>\n    ')
    return f"""<section class="planner" id="planner">
  <h2>Plan my bridal set</h2>
  <p class="lede">Assemble a complete bridal look from the real collection — hands, arms, feet and legs — and see the true total drawing time before the big day. Every design below is already in the bridal collection on this page; nothing here is invented, and the plan is ready the moment this page loads.</p>
  <div class="plan-controls filter-row">
    {controls}</div>
  <div class="plan-output" id="plan-output" aria-live="polite"></div>
  <p class="plan-actions"><button class="btn" type="button" id="plan-print">{ICON_PRINT} Print my plan</button> <button class="btn ghost" type="button" id="plan-save">♡ Save plan to My Collection</button> <span class="plan-saved-note" id="plan-saved-note" hidden>Saved — find it any time under <a href="/collection/">My Collection</a> (this device only).</span></p>
  <p class="pin-note">Times are drawing time from each design's own page. Add paste-drying and stain-setting time on the day — see the bridal questions below.</p>
</section>"""

# ================= MY COLLECTION (/collection/) =================
def my_collection_page():
    data = [{"slug": d["slug"], "name": d["name"], "difficulty": d["difficulty"],
             "minutes": d["minutes"], "style": d["style"], "placement": d["placement"],
             "occasions": d["occasions"]} for d in ALL]
    data_json = json.dumps(data).replace("</", "<\\/")
    body = HEADER + AD_TOP + f"""
<main>
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>My Collection</span></nav>
<p class="eyebrow">Your designs · On this device</p>
<h1>My Collection — your saved designs</h1>
<p class="lede">Every design you save with the ♡ button lands here, ready to build your bridal set, your Eid shortlist, or your practice list. Saved on this device only: your collection lives in this browser's local storage — no account, nothing uploaded, nothing leaves your phone or computer. Clearing your browser data clears the collection.</p>
</section>
<p class="count" id="collection-summary"></p>
<div class="collection-sets" id="collection-sets"></div>
<div class="grid" id="collection-grid"></div>
<section class="own-designs" id="own-designs" hidden>
  <h2>Your own designs</h2>
  <p class="lede">Drawn by you in the <a href="/maker/">Mandala Maker</a> — these are your own drawings, not gallery designs, so they are counted separately and never mixed into the gallery totals above.</p>
  <p class="count" id="own-summary"></p>
  <div class="grid" id="own-grid"></div>
</section>
<div class="collection-empty" id="collection-empty" hidden>
  <h2>Nothing saved yet</h2>
  <p>Browse the gallery and tap <strong>♡ Save to My Collection</strong> on any design — it will wait for you here on this device. Or draw your own in the Mandala Maker and save it here as your design.</p>
  <p><a class="btn" href="/#gallery">Browse all {len(ALL)} designs →</a> <a class="btn ghost" href="/maker/">{ICON_PENCIL} Design your own</a> <a class="btn ghost" href="/bridal/#planner">Plan my bridal set</a></p>
</div>
<p class="plan-actions"><button class="btn ghost" type="button" onclick="window.print()">{ICON_PRINT} Print my collection</button> <a class="btn ghost" href="/maker/">{ICON_PENCIL} Design your own — Mandala Maker</a> <a class="btn ghost" href="/bridal/#planner">Plan my bridal set →</a></p>
</main>
""" + AD_BOTTOM + f'<script type="application/json" id="design-data">{data_json}</script>\n' + COLL_JS + footer()
    write("collection/index.html",
          head("My Collection — Your Saved Mehndi Designs | Mehndi Studio",
               "Your saved Mehndi Studio designs, stored on this device only — build your bridal set or occasion shortlist with no account and nothing uploaded.",
               "/collection/") + body)

# ================= MANDALA MAKER (/maker/) =================
def maker_page():
    seg_btns = "".join(
        f'<button class="maker-opt seg-btn{" active" if n == 8 else ""}" type="button" data-segments="{n}" aria-pressed="{"true" if n == 8 else "false"}">{n}</button>'
        for n in (4, 6, 8, 12))
    brush_btns = "".join(
        f'<button class="maker-opt brush-btn{" active" if i == 1 else ""}" type="button" data-brush="{i}" aria-pressed="{"true" if i == 1 else "false"}">{name}</button>'
        for i, name in enumerate(["Fine", "Medium", "Bold"]))
    ink_btns = "".join(
        f'<button class="maker-opt swatch ink-btn{" active" if i == 0 else ""}" type="button" data-ink="{hex_}" style="background:{hex_}" title="{name}" aria-label="Ink: {name}" aria-pressed="{"true" if i == 0 else "false"}"></button>'
        for i, (name, hex_) in enumerate([("Henna brown", "#6F3B12"), ("Deep maroon", "#7F1D1D"),
                                          ("Cocoa", "#3B2314"), ("Paste green", "#5B6236")]))
    bg_btns = "".join(
        f'<button class="maker-opt bg-btn{" active" if key == "skin" else ""}" type="button" data-bg="{key}" aria-pressed="{"true" if key == "skin" else "false"}">{label}</button>'
        for key, label in [("paper", "Paper"), ("skin-light", "Skin — light"), ("skin", "Skin — medium"),
                           ("skin-deep", "Skin — deep"), ("hand", "Hand outline")])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": "Mandala Maker — Mehndi Studio",
         "url": BASE + "/maker/", "applicationCategory": "DesignApplication",
         "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Mandala Maker", "item": BASE + "/maker/"}]}]}
    body = HEADER + AD_TOP + f"""
<main>
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>Mandala Maker</span></nav>
<p class="eyebrow">Studio tool</p>
<h1>Mandala Maker — design your own mehndi</h1>
<p class="lede">Draw on one wedge of the circle and your strokes mirror live into every segment — a full mandala from a few strokes. Pick your symmetry, ink and background (paper, skin tones, or a hand outline to draw over), then download your design as a PNG or save it into <a href="/collection/">My Collection</a> as your own design.</p>
<p class="lede honest-note">Honest note: the gallery pictures are illustrations made by the studio — but everything you make here is drawn by you. Your saved designs are your own drawings, they are labelled "your design" in My Collection, counted separately from the gallery, and stored only on this device. Nothing is uploaded.</p>
</section>
<div class="maker-layout">
  <div class="maker-panel">
    <h2>Symmetry</h2>
    <div class="maker-btnrow" role="group" aria-label="Mirror segments">{seg_btns}</div>
    <h2>Brush</h2>
    <div class="maker-btnrow" role="group" aria-label="Brush size">{brush_btns}</div>
    <h2>Henna ink</h2>
    <div class="maker-btnrow" role="group" aria-label="Ink colour">{ink_btns}</div>
    <h2>Background</h2>
    <div class="maker-btnrow" role="group" aria-label="Background">{bg_btns}</div>
    <label class="maker-check"><input type="checkbox" id="guides-toggle" checked> Show guide lines</label>
    <div class="maker-actions">
      <button class="btn ghost" type="button" id="undo-btn">{ICON_UNDO} Undo stroke</button>
      <button class="btn ghost" type="button" id="clear-btn">Clear</button>
    </div>
    <div class="maker-actions">
      <button class="btn" type="button" id="download-btn">{ICON_DL} Download PNG</button>
      <button class="btn ghost" type="button" id="save-btn">♡ Save as my design</button>
    </div>
    <p class="maker-note" id="save-note" hidden></p>
  </div>
  <div>
    <div class="maker-stage">
      <canvas id="maker-canvas" width="840" height="840" aria-label="Mandala drawing canvas"></canvas>
      <canvas id="maker-guides" width="840" height="840"></canvas>
    </div>
    <p class="pin-note">Tip: start at the centre and work outwards — a dot, a ring of petals, then dots between them is the classic mandala recipe. Changing the symmetry re-mirrors everything you have drawn so far, so try 8, then 12, and keep the one you love.</p>
  </div>
</div>
<section class="faq"><h2>Make it yours, then make it real</h2>
<h3>How do I practise this with a real cone?</h3><p>Download the PNG, print it, and trace over the printout with your cone — or copy it freehand onto paper first. When it flows on paper, it will flow on skin. The <a href="/beginner/">Beginner Corner</a> teaches the basic strokes in order.</p>
<h3>Where does my saved design live?</h3><p>In <a href="/collection/">My Collection</a> on this device only, in a section called "Your own designs" — labelled as yours, counted separately from gallery designs, and removable at any time. Clearing your browser data clears it, so download the PNG of anything you want to keep forever.</p>
<h3>Need inspiration first?</h3><p>Browse the <a href="/#gallery">gallery of {len(ALL)} designs</a> — open a mandala you like, copy its structure here in the Maker, then change the details until it is yours.</p>
</section>
</main>
""" + AD_BOTTOM + COLL_JS + '<script src="/assets/js/maker.js" defer></script>\n' + footer()
    write("maker/index.html",
          head("Mandala Maker — Design Your Own Mehndi | Mehndi Studio",
               "Draw your own mehndi mandala with live mirror symmetry (4, 6, 8 or 12 segments), henna-brown inks on paper, skin-tone or hand-outline backgrounds. Download as PNG or save it as your design in My Collection.",
               "/maker/", extra_ld=ld) + body)

def sitemap():
    urls = [("/", "weekly", "1.0"), ("/designs/", "weekly", "0.8"),
            ("/maker/", "monthly", "0.8"),
            ("/collection/", "monthly", "0.6"),
            ("/beginner/", "monthly", "0.8"), ("/bridal/", "monthly", "0.8"),
            ("/eid/", "monthly", "0.8"), ("/about/", "monthly", "0.6"),
            ("/privacy/", "yearly", "0.3")]
    urls += [(f"/designs/{d['slug']}/", "monthly", "0.7") for d in ALL]
    items = "\n".join(f'  <url><loc>{BASE}{u}</loc><changefreq>{c}</changefreq><priority>{p}</priority></url>'
                      for u, c, p in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')

def main():
    # IndexNow key file (kept stable across rebuilds)
    keyfile = os.path.join(ROOT, "indexnow_key.txt")
    if os.path.exists(keyfile):
        key = open(keyfile).read().strip()
    else:
        key = secrets.token_hex(16)
        open(keyfile, "w").write(key)
    with open(os.path.join(ROOT, key + ".txt"), "w") as f:
        f.write(key)
    home()
    for d in ALL:
        design_page(d)
    beginner()
    designs_index()
    bridal = [d for d in ALL if d["difficulty"] == "Bridal" or (d["difficulty"] == "Detailed" and "Wedding" in d["occasions"])]
    collection("bridal", "Bridal Mehndi Collection — Full-Hand & Modern Bridal Designs | Mehndi Studio",
               "Bridal mehndi designs: classic full-hand sets front and back, arms to the elbow, bridal feet, and a modern minimal bridal — each with time, steps and printable sheet.",
               "Bridal Mehndi Collection",
               "The full bridal shelf: classic full-hand sets, arms to the elbow, bridal feet and ankles — plus a modern minimal design for brides who want less. Every design lists its real drawing time, so you can plan the day honestly.",
               bridal,
               extra_html=planner_html(),
               eyebrow="Bridal collection",
               extra_scripts='<script src="/assets/js/planner.js" defer></script>\n',
               faq=[("When should bridal mehndi be applied?",
                     "One to two days before the wedding. Natural henna reaches its deepest colour 24–48 hours after the paste comes off."),
                    ("How long does a full bridal set take?",
                     "A classic front-and-back set with feet usually takes 3–5 hours of drawing in total, plus at least 30 minutes of drying before the bride needs to move around.")])
    eid = [d for d in ALL if "Eid" in d["occasions"]]
    collection("eid", "Eid Mehndi Designs — Chaand, Quick & Festive Henna | Mehndi Studio",
               "Eid mehndi designs from 5-minute chaand (moon) motifs to full festive palms — every design with difficulty, time and a step-by-step guide.",
               "Eid Mehndi Designs",
               "For Chaand Raat and Eid morning: the crescent-moon chaand, quick flowers you can draw in minutes, and full festive palms for when there is time to celebrate properly.",
               eid,
               eyebrow="Eid collection",
               faq=[("What is the most traditional Eid design?",
                     "The chaand — a crescent moon, often with a star — drawn for Chaand Raat, the night the Eid moon is sighted. Our Moon & Stars design takes about 8 minutes."),
                    ("I only have 10 minutes on Eid morning. What should I pick?",
                     "One-Flower Back Hand or the Simple Mandala Back Hand: both look complete in about 10–15 minutes.")])
    my_collection_page()
    maker_page()
    about()
    privacy()
    notfound()
    sitemap()
    print(f"Built {len(ALL)} designs.")

if __name__ == "__main__":
    main()
