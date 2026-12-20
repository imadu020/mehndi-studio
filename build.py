#!/usr/bin/env python3
"""Mehndi Studio — static site generator. Run: python3 build.py
Emits the whole site into the repo root. assets/js/ads.js and assets/css
are hand-maintained and NOT touched by this script (fleet pattern)."""
import json, os, secrets, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photos_data import PHOTOS

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://mehndi-studio-bh9.pages.dev"
BRAND = "#7F1D1D"  # deep henna maroon — hard colour, pure white canvas
NAME = "Mehndi Studio"
ALL = PHOTOS  # the verified real-photo catalogue (photos_data.py, via tools/ingest.py)

COMPLEXITY = {"Very simple": 1, "Simple": 2, "Medium": 3, "Detailed": 4, "Bridal": 5}

GSC_TOKEN = "4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo"
BING_TOKEN = "1E87C6B7FD19545AFC1FB12AB9DDC39A"

# ---------- fleet directory footer (copied from the fleet standard) ----------
FLEET_DIR = open(os.path.join(ROOT, "fleet_dir.html"), encoding="utf-8").read() \
    if os.path.exists(os.path.join(ROOT, "fleet_dir.html")) else ""

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))

def _fit_title(title):
    if len(title) <= 60:
        return title
    cut = title[:60].rsplit(" ", 1)[0].rstrip(" —|·,")
    return cut

def _fit_desc(desc):
    desc = " ".join(desc.split())
    if len(desc) > 160:
        cut = desc[:160].rsplit(" ", 1)[0].rstrip(" ,;·—")
        desc = cut if cut.endswith(".") else cut + "."
        while len(desc) > 160:
            desc = desc[:-2].rsplit(" ", 1)[0].rstrip(" ,;·—") + "."
    pads = [" Free, no sign-up — real photographs only, halal designs.",
            " Easiest designs first, with honest drawing times.",
            " Download or print any design to copy it at home.",
            " Free to download and print.", " No sign-up needed."]
    i = 0
    while len(desc) < 140 and i < len(pads):
        if len(desc) + len(pads[i]) <= 160:
            desc += pads[i]
        i += 1
    return desc

def head(title, desc, path, og_img=None, extra_ld=None, pin_desc=None, og_alt=None):
    title, desc = _fit_title(title), _fit_desc(desc)
    url = BASE + path
    og = og_img or (BASE + "/assets/og.png")
    og_alt = og_alt or "Mehndi Studio — real photographs of halal mehndi designs: flowers, paisleys, mandalas and patterns"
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
<meta property="og:image:alt" content="{esc(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og}">
<meta name="twitter:image:alt" content="{esc(og_alt)}">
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
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
{ld}</head>
"""

HEADER = f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-head">
  <a class="logo" href="/"><img class="logo-mark" src="/logo.svg" alt="" width="36" height="36">Mehndi<em>Studio</em></a>
  <span class="badge-free">{len(ALL)} real photo designs · step-by-step</span>
  <nav>
    <a href="/">Gallery</a>
    <a href="/easiest/">Simple designs</a>
    <a href="/collection/">My Collection <span class="coll-count" data-coll-count hidden></span></a>
    <a href="/maker/">Mandala Maker</a>
    <a href="/beginner/">Beginner Corner</a>
    <a href="/bridal/">Bridal</a>
    <a href="/eid/">Eid</a>
    <a href="/about/">About &amp; Aftercare</a>
  </nav>
</header>
"""

# Adsterra Smartlink (website 6268057, placement 32774668) — rendered in the
# footer as the labelled "Sponsored" link (fleet pattern).
SMARTLINK = "https://araplhn.org/4/be889b0948586a4db83cfc37d38bd4b3"


def footer(smartlink=SMARTLINK):
    sl = ""
    if smartlink:
        sl = f' · <a href="{smartlink}" target="_blank" rel="sponsored noopener">Sponsored</a>'
    return f"""{FLEET_DIR}
<footer class="site-foot">{NAME} — free mehndi &amp; henna designs with step-by-step guides. Every design is a real photograph, credited to its photographer — see <a href="/credits/">Photo Credits</a>. · <a href="/#all-our-websites">All our websites</a>{sl} · <a href="/how-to-make-mehndi-cone/">How to make a mehndi cone</a> · <a href="/how-to-draw-mandala-mehndi/">Draw a mandala step by step</a> · <a href="/how-to-make-mehndi-darker-and-last-longer/">Darker mehndi aftercare</a> · <a href="/privacy/">Privacy</a></footer>
<script src="/assets/js/ads.js" defer></script>
</body>
</html>
"""

# Exactly ONE Native slot per content page (fleet rule 20 Dec): placed near
# the gallery/content, never buried at page bottom. ads.js labels it only
# when it actually fills and collapses it when unfilled. Privacy + 404
# intentionally carry no ad slot.
AD_NATIVE = '<div class="ad-slot" data-slot="native"></div>\n'
AD_MID = AD_NATIVE
AD_AFTER_STEPS = AD_NATIVE
AD_TOP = AD_NATIVE  # pages with no in-content slot: native at content top
AD_BOTTOM = ""  # removed: no second/bottom slot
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

# Card/thumb derivatives (tools/make_derivatives.py): grids, hero panel and
# credits rows use small WebP copies; design pages, downloads, OG tags and
# the sitemap keep the full originals in assets/img/photos/. Dimensions here
# must match the generator: cap width, never upscale, proportional height.
def deriv(d, kind="cards", max_w=600):
    w = min(max_w, d["img_w"])
    h = round(d["img_h"] * w / d["img_w"])
    return f"/assets/img/{kind}/{d['slug']}.webp", w, h

def card(d):
    occ = "|".join(d["occasions"])  # pipe-joined: occasion names contain spaces
    t = d["minutes"]
    tband = "t1" if t < 10 else ("t2" if t <= 20 else ("t3" if t <= 40 else "t4"))
    src, w, h = deriv(d)
    return f"""<article class="card" data-slug="{d['slug']}" data-difficulty="{esc(d['difficulty'])}" data-occasions="{esc(occ)}" data-style="{esc(d['style'])}" data-placement="{esc(d['placement'])}" data-time="{tband}">
  <a href="/designs/{d['slug']}/"><img src="{src}" alt="{esc(d['name'])} mehndi design — real photo of henna on the {esc(d['placement'].lower())}" loading="lazy" decoding="async" width="{w}" height="{h}"></a>
  <div class="card-body">
    <h3><a href="/designs/{d['slug']}/">{esc(d['name'])}</a></h3>
    <p class="facts"><span class="chip diff">{esc(d['difficulty'])}</span> <span class="chip">{ICON_CLOCK} {t} min</span> <span class="chip">{esc(d['style'])}</span> <span class="chip">{esc(d['placement'])}</span></p>
    <p class="credit">Photo: {esc(d['photo_author'])} · {esc(d['photo_license'])}</p>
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

QA10_HOME = """<section class="qa10" aria-label="Answer in 10 seconds">
<h2>Answer in 10 seconds</h2>
<h3>What is the easiest mehndi design for beginners?</h3>
<p>A central mandala (gol tikki) with dots and fingertip bands on the front hand — circles, petals and dots forgive a shaky hand. Start with the <a href="/easiest/">easiest designs</a>, most under 20 minutes.</p>
<h3>How can I make my mehndi darker?</h3>
<p>Fresh paste, 6–8 hours of contact, scrape instead of washing, keep water away while the stain develops, and keep hands warm. Full <a href="/how-to-make-mehndi-darker-and-last-longer/">aftercare guide</a>.</p>
<h3>How long does mehndi last?</h3>
<p>Usually 7–14 days, with colour peaking around 48 hours after the paste comes off. Palms stain darkest and last longest.</p>
<h3>How do I draw a mandala mehndi step by step?</h3>
<p>Centre dot first, then rings outward: petal ring, guide circle, filler band, dotted halo. Plan your rings in the <a href="/how-to-draw-mandala-mehndi/">mandala step-by-step guide</a>.</p>
<p class="trust">Free · No sign-up · Real photographs only · Halal designs (flowers, paisleys, mandalas, patterns)</p>
</section>
"""

def home():
    import datetime
    diffs = ["Very simple", "Simple", "Medium", "Detailed", "Bridal"]
    occs = sorted({o for d in ALL for o in d["occasions"]})
    styles = sorted({d["style"] for d in ALL})
    place_order = ["Front hand", "Back hand", "Both hands", "Fingers", "Wrist", "Forearm", "Full arm", "Feet", "Legs"]
    places = [p for p in place_order if any(d["placement"] == p for d in ALL)]
    # Design of the Day: deterministic date-seeded rotation over the whole
    # catalogue — same pick all day, changes daily, no data invented.
    dotd = ALL[datetime.date.today().toordinal() % len(ALL)]
    # Hero panel + studio picks are hand-curated from the beauty screen's
    # top tier (beauty 3 = hero-grade), eyeballed by the coordinator from
    # the tier-3 contact sheet — the first screen must be undeniably
    # beautiful. The asserts keep the curation honest if data changes.
    by_slug = {d["slug"]: d for d in ALL}
    panel = [by_slug[s] for s in ("mandala-ring-chain-back-hand", "rose-floral-feet",
                                  "floral-mandala-back-hand")]
    picks = [by_slug[s] for s in ("mandala-dotwork-back-hand-ii", "mandala-dotwork-back-hand-iii",
                                  "mandala-jaali-lattice-forearm", "floral-leaf-both-hands-ii")]
    assert all(d["beauty"] == 3 for d in panel + picks), "hero/picks must be beauty tier 3"
    panel_html = "\n".join(
        f'    <a href="/designs/{d["slug"]}/"><img src="{deriv(d)[0]}" '
        f'alt="{esc(d["name"])} mehndi design — real photo" width="{deriv(d)[1]}" height="{deriv(d)[2]}"'
        f'{" fetchpriority=\"high\"" if i == 0 else " loading=\"lazy\""}></a>'
        for i, d in enumerate(panel))
    def opts(vals):
        return "".join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in vals)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": NAME, "url": BASE + "/"},
        {"@type": "ItemList", "name": "Mehndi designs", "numberOfItems": len(ALL)}]}
    # Home payload cap (20 Dec audit P1): preview the 24 easiest designs;
    # the full catalogue lives on /designs/ and the category collections.
    preview = sorted(ALL, key=lambda d: (COMPLEXITY[d["difficulty"]],
                                         d["minutes"], d["slug"]))[:24]
    preview_cards = [card(d) for d in preview]
    grid_first = chr(10).join(preview_cards[:12])
    grid_rest = chr(10).join(preview_cards[12:])
    body = HEADER + f"""
<main id="main" tabindex="-1">
<section class="hero band">
  <p class="eyebrow eyebrow-light">Mehndi Studio · Free henna designs</p>
  <h1>Find a mehndi design you love — and learn to draw it <span class="hl">yourself.</span></h1>
  <p class="lede">{len(ALL)} real henna designs — very simple first-timers first, then Eid favourites and full bridal sets — each a real photograph with its difficulty, how long it takes, and a step-by-step guide to copy it.</p>
  <p class="lede honest-note">Our promise: every picture here is a <strong>real photograph</strong> of real henna on real skin — no illustrations, no AI images. And every design is <strong>halal</strong>: flowers, leaves, paisleys, mandalas and patterns only — no faces, no figures, no animals. <a href="/about/">How we choose designs →</a></p>
  <p class="hero-links"><a class="btn btn-light" href="/maker/">{ICON_PENCIL} Design your own — Mandala Maker</a> <a class="btn btn-outline-light" href="/beginner/">New to mehndi? Start in the Beginner Corner →</a> <a class="btn btn-outline-light" href="/bridal/">Bridal collection</a> <a class="btn btn-outline-light" href="/bridal/#planner">Plan my bridal set</a></p>
  <div class="proof-row">
    <div class="stat"><span class="stat-num">{len(ALL)}</span><span class="stat-label">free designs</span></div>
    <div class="stat"><span class="stat-num">{len(diffs)}</span><span class="stat-label">difficulty levels</span></div>
    <div class="stat"><span class="stat-num">{len(ALL)}</span><span class="stat-label">step-by-step guides</span></div>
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
<section class="doors">
  <p class="eyebrow">Start where you are</p>
  <h2>Pick your level — easiest first</h2>
  <p class="lede">New to mehndi? Start with the easiest door: real designs a beginner can genuinely copy, most in under 20 minutes.</p>
  <div class="door-grid">
    <a class="door" href="/easiest/"><strong>Easiest first →</strong><span>{sum(1 for d in ALL if d['difficulty'] in ('Very simple', 'Simple'))} very simple &amp; simple designs</span></a>
    <a class="door" href="/designs/#level-medium"><strong>Medium</strong><span>{sum(1 for d in ALL if d['difficulty'] == 'Medium')} designs — a relaxed weekend level</span></a>
    <a class="door" href="/designs/#level-detailed"><strong>Detailed</strong><span>{sum(1 for d in ALL if d['difficulty'] == 'Detailed')} designs — fine fill work</span></a>
    <a class="door" href="/bridal/"><strong>Bridal &amp; full sets</strong><span>{sum(1 for d in ALL if d['difficulty'] == 'Bridal')} full bridal designs</span></a>
  </div>
</section>
<section class="trending band band-tint">
  <p class="eyebrow">Studio picks</p>
  <h2>Our editors' picks — the most beautiful</h2>
  <p class="lede">The highest-rated photographs from our curation pass — the cleanest application and the best photography in the collection. Chosen by us, not by a counter.</p>
  <div class="grid">
{chr(10).join(card(d) for d in picks)}
  </div>
</section>
<section class="filters" id="gallery">
  <p class="eyebrow">The gallery</p>
  <h2>Start with the easiest designs</h2>
  <p class="lede">The 24 easiest of our {len(ALL)} real designs, simplest first. Browse the full collection by level, or jump straight to a style below.</p>
  <p class="count">Showing 24 of {len(ALL)} designs · <a href="/designs/">Browse all {len(ALL)} designs →</a> · <a href="/easiest/">Simple &amp; easiest</a> · <a href="/arabic/">Arabic</a> · <a href="/mandala/">Mandala</a> · <a href="/bridal/">Bridal</a> · <a href="/eid/">Eid</a></p>
  <div class="grid">
{grid_first}
  </div>
{AD_MID}  <div class="grid">
{grid_rest}
  </div>
  <p class="closing-cta"><a class="btn" href="/designs/">Browse all {len(ALL)} designs →</a></p>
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
<section class="cat-tiles">
  <p class="eyebrow">Browse by style &amp; placement</p>
  <h2>Find your kind of design</h2>
  <div class="tile-row">
    <a href="/arabic/">Arabic designs · {sum(1 for d in ALL if d['style'] == 'Arabic')}</a>
    <a href="/mandala/">Mandala designs · {sum(1 for d in ALL if d['style'] == 'Mandala')}</a>
    <a href="/back-hand/">Back-hand designs · {sum(1 for d in ALL if d['placement'] == 'Back hand')}</a>
    <a href="/front-hand/">Front-hand designs · {sum(1 for d in ALL if d['placement'] == 'Front hand')}</a>
    <a href="/feet/">Feet designs · {sum(1 for d in ALL if d['placement'] == 'Feet')}</a>
    <a href="/kids/">Simple for kids · {sum(1 for d in ALL if 'Kids' in d['occasions'])}</a>
    <a href="/floral/">Floral designs · {sum(1 for d in ALL if d['style'] == 'Floral')}</a>
    <a href="/traditional/">Traditional designs · {sum(1 for d in ALL if d['style'] == 'Traditional')}</a>
    <a href="/full-hand/">Full-hand &amp; both-hands sets · {sum(1 for d in ALL if d['placement'] == 'Both hands')}</a>
    <a href="/arm/">Arm &amp; forearm designs · {sum(1 for d in ALL if d['placement'] in ('Forearm', 'Full arm'))}</a>
    <a href="/finger/">Finger designs · {sum(1 for d in ALL if 'fingertips' in d['elements'])}</a>
    <a href="/wedding-guest/">Wedding-guest designs · {sum(1 for d in ALL if 'Wedding' in d['occasions'] and d['difficulty'] != 'Bridal')}</a>
    <a href="/how-to-make-mehndi-cone/">How to make a mehndi cone at home</a>
    <a href="/how-to-draw-mandala-mehndi/">How to draw a mandala mehndi step by step</a>
    <a href="/how-to-make-mehndi-darker-and-last-longer/">How to make mehndi darker &amp; last longer</a>
    <a href="/credits/">Photo credits</a>
  </div>
</section>
{QA10_HOME}<section class="closing band">
  <p class="eyebrow eyebrow-light">Mehndi Studio</p>
  <h2>Find a mehndi design you love — and learn to draw it yourself.</h2>
  <p class="closing-lede">Browse the full gallery, save favourites to <a href="/collection/">My Collection</a> on this device, or <a href="/bridal/#planner">plan a complete bridal set</a> in under a minute.</p>
  <p class="closing-cta"><a class="btn btn-light" href="#gallery">Browse all {len(ALL)} designs</a> <a class="btn btn-outline-light" href="/maker/">Design your own</a></p>
  <p class="fine">Every picture on this site is a real photograph of real henna, credited to its photographer on our <a href="/credits/">credits page</a> — and every design is halal: patterns and flowers only. Free, no sign-up, nothing to buy.</p>
</section>
</main>
""" + COLL_JS + footer()
    write("index.html", head(f"Mehndi Studio — {len(ALL)} Real Mehndi Designs & Guides",
          f"Browse {len(ALL)} real mehndi design photographs — halal designs only (flowers, paisleys, mandalas, patterns), easiest first, with difficulty, time and a step-by-step guide to copy each one.",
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
    img_ld = {"@type": "ImageObject", "contentUrl": f"{BASE}/assets/img/photos/{d['slug']}.jpg",
              "caption": f"{d['name']} mehndi design — real photograph of henna on the {d['placement'].lower()}",
              "creditText": f"Photo by {d['photo_author']}, {d['photo_license']}",
              "creator": {"@type": "Person", "name": d["photo_author"]},
              "license": d["photo_license_url"] or None,
              "acquireLicensePage": d["photo_page"]}
    ld = {"@context": "https://schema.org", "@graph": [steps_ld, crumbs, img_ld]}
    def _rel_score(x):
        return ((3 if x["style"] == d["style"] else 0)
                + (2 if x["placement"] == d["placement"] else 0)
                + (1 if x["difficulty"] == d["difficulty"] else 0)
                + len(set(x["elements"]) & set(d["elements"])))
    rel = sorted((x for x in ALL if x is not d),
                 key=lambda x: (-_rel_score(x), x["slug"]))[:3]
    def step_li(i, s):
        return f"<li>{esc(s)}</li>"
    steps_html = "\n".join(step_li(i, s) for i, s in enumerate(d["steps"]))
    _occ_url = {"Eid": "/eid/", "Kids": "/kids/", "Wedding": "/wedding-guest/"}
    occ_links = " · ".join(
        f'<a href="{_occ_url[o]}">{esc(o)}</a>' if o in _occ_url else esc(o)
        for o in d["occasions"])
    _style_url = {"Arabic": "/arabic/", "Mandala": "/mandala/", "Floral": "/floral/",
                  "Traditional": "/traditional/", "Bridal": "/bridal/"}
    _place_url = {"Back hand": "/back-hand/", "Front hand": "/front-hand/",
                  "Both hands": "/full-hand/", "Feet": "/feet/",
                  "Forearm": "/arm/", "Full arm": "/arm/", "Fingers": "/finger/"}
    style_html = (f'<a href="{_style_url[d["style"]]}">{esc(d["style"])}</a>'
                  if d["style"] in _style_url else esc(d["style"]))
    place_html = (f'<a href="{_place_url[d["placement"]]}">{esc(d["placement"])}</a>'
                  if d["placement"] in _place_url else esc(d["placement"]))
    body = HEADER + f"""
<main id="main" tabindex="-1">
<article class="design">
  <section class="page-hero band">
  <nav class="crumbs"><a href="/">Gallery</a> › <span>{esc(d['name'])}</span></nav>
  <p class="eyebrow">{esc(d['style'])} design · {esc(d['difficulty'])}</p>
  <h1>{esc(d['name'])} — mehndi design</h1>
  <p class="lede">{esc(d['blurb'])}</p>
  </section>
  <div class="design-main">
    <figure class="design-fig">
      <img src="/assets/img/photos/{d['slug']}.jpg" alt="{esc(d['name'])} mehndi design — real photo of henna on the {esc(d['placement'].lower())}" width="{d['img_w']}" height="{d['img_h']}" fetchpriority="high">
      <figcaption>Real photograph by {esc(d['photo_author'])} ({esc(d['photo_license'])}) via {esc(d['photo_src'])} — <a href="{esc(d['photo_page'])}" target="_blank" rel="noopener">original photo page</a>. Your own result will vary with your cone and hand, and that's the charm.</figcaption>
    </figure>
    <div class="design-side">
      <table class="facts-table">
        <tr><th>Difficulty</th><td>{esc(d['difficulty'])}</td></tr>
        <tr><th>Time to draw</th><td>About {d['minutes']} minutes</td></tr>
        <tr><th>Best for</th><td>{occ_links}</td></tr>
        <tr><th>Style</th><td>{style_html}</td></tr>
        <tr><th>Placement</th><td>{place_html}</td></tr>
        <tr><th>Photograph</th><td>Real photo · {esc(d['photo_src'])}</td></tr>
      </table>
      <h2>Elements in this design</h2>
      <p class="elem-chips">{' '.join(f'<span class="chip">{esc(e.replace("-", " "))}</span>' for e in d['elements'])}</p>
      <p class="dl-row"><a class="btn" href="/assets/img/photos/{d['slug']}.jpg" download>{ICON_DL} Download the photo</a> <button class="btn ghost" onclick="window.print()">{ICON_PRINT} Print</button> <button class="btn ghost save-btn" type="button" data-save="{d['slug']}" aria-pressed="false">♡ Save to My Collection</button></p>
      <p class="pin-note">Saving to Pinterest? Pin the photo straight from this page. Saving here? My Collection lives on this device only — no account, nothing uploaded.</p>
      <h2>How to copy this design</h2>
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
          head(f"{d['name']} Mehndi | Mehndi Studio",
               f"{d['name']}: {d['difficulty'].lower()} {d['style'].lower()} mehndi design in a real photo, about {d['minutes']} minutes. See its elements and follow the step-by-step copy guide.",
               f"/designs/{d['slug']}/", og_img=f"{BASE}/assets/img/photos/{d['slug']}.jpg", extra_ld=ld,
               og_alt=f"{d['name']} mehndi design — real photograph of henna on the {d['placement'].lower()}") + body)

# ================= COLLECTION PAGES =================
RELATED = [("easiest", "Simple & easiest designs"), ("arabic", "Arabic designs"),
           ("floral", "Floral designs"), ("traditional", "Traditional designs"),
           ("mandala", "Mandala designs"), ("back-hand", "Back-hand designs"),
           ("front-hand", "Front-hand & palm designs"), ("full-hand", "Full-hand sets"),
           ("arm", "Arm designs"), ("finger", "Finger designs"), ("feet", "Feet designs"),
           ("bridal", "Bridal designs"), ("wedding-guest", "Wedding-guest designs"),
           ("eid", "Eid designs"), ("kids", "Simple designs for kids")]

def collection(slugpath, title, desc, h1, intro, designs, faq=None, extra_html="", extra_scripts="", eyebrow="Collection"):
    designs = sorted(designs, key=lambda d: (COMPLEXITY[d["difficulty"]], d["minutes"], d["slug"]))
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
        grid_html = ('<div class="grid">\n' + chr(10).join(coll_cards) +
                     '\n</div>\n' + AD_MID)
    body = HEADER + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>{esc(h1)}</span></nav>
<p class="eyebrow">{esc(eyebrow)}</p>
<h1>{esc(h1)}</h1>
<p class="lede">{esc(intro)}</p>
</section>
{extra_html}
<p class="count">{len(designs)} real designs, easiest first — every card shows its difficulty and honest drawing time. New to henna? Read <a href="/how-to-make-mehndi-cone/">how to make a mehndi cone at home</a>, then start in the <a href="/beginner/">Beginner Corner</a>.</p>
{grid_html}
{faq_html}
<section class="cat-tiles"><h2>Browse more mehndi designs</h2><div class="tile-row">{''.join(f'<a href="/{p}/">{label}</a>' for p, label in RELATED if p != slugpath)}</div></section>
</main>
""" + AD_BOTTOM + extra_scripts + COLL_JS + footer()
    write(f"{slugpath}/index.html", head(title, desc, "/" + slugpath + "/", extra_ld=ld_items) + body)

def beginner():
    easy = sorted((d for d in ALL if COMPLEXITY[d["difficulty"]] <= 2),
                  key=lambda d: (COMPLEXITY[d["difficulty"]], d["minutes"]))
    designs = easy[:5]
    steps_html = "".join(
        f'<li><a href="/designs/{d["slug"]}/"><strong>Lesson {i+1}: {esc(d["name"])}</strong></a> — {esc(d["difficulty"])}, about {d["minutes"]} minutes. {esc(d["blurb"])}</li>'
        for i, d in enumerate(designs))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ItemList", "name": "Beginner Corner — your first five mehndi designs",
         "numberOfItems": len(designs),
         "itemListElement": [{"@type": "ListItem", "position": i + 1,
                              "url": f"{BASE}/designs/{d['slug']}/", "name": d["name"]}
                             for i, d in enumerate(designs)]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Beginner Corner", "item": BASE + "/beginner/"}]}]}
    body = HEADER + AD_TOP + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>Beginner Corner</span></nav>
<p class="eyebrow">Learn · Start here</p>
<h1>Beginner Corner — learn mehndi with the easiest real designs</h1>
<p class="lede">Never held a henna cone? Learn in this order. These five lessons are the simplest real designs in our photo collection — fewest elements first, judged copyable by a beginner — and each one teaches a skill the next one uses.</p>
</section>
<section class="howto">
<h2>How to use this site</h2>
<ol class="steps">
<li><strong>Find</strong> a design you love: start with the <a href="/easiest/">easiest designs</a>, or browse the <a href="/designs/">full gallery</a> by level, style and placement.</li>
<li><strong>Copy</strong> it: open the design and follow its "How to copy this design" steps — they break the photo down element by element, in drawing order.</li>
<li><strong>Save</strong> favourites with the ♡ button into <a href="/collection/">My Collection</a> (stored on this device only), <strong>download</strong> the photo to study it up close, or <strong>print</strong> the design page to trace over.</li>
</ol>
<h2>How to apply mehndi, step by step</h2>
<ol class="steps">
<li><strong>Set up:</strong> wash and dry the skin (no lotion — it blocks the stain), put a tissue under your hand, and snip the tiniest tip off the cone. A smaller hole means finer, steadier lines.</li>
<li><strong>Hold the cone</strong> like a pen, close to the tip, and squeeze from the top of the cone — never from the middle. Rest both elbows on the table; a floating arm is a wobbly line.</li>
<li><strong>Basic strokes first:</strong> practise on paper — straight lines, dots, teardrops (press, then lift while moving), small spirals, and leaf shapes (a teardrop with a centre line). Five minutes of paper practice shows in the real design.</li>
<li><strong>Draw the main motif</strong> in the centre of the palm or hand first, then add the supporting elements around it, then the fill (dots and tiny lines) last — exactly the order on every design page here.</li>
<li><strong>Let it dry</strong> flat for at least 30 minutes without touching anything, then leave the paste on 2 hours or more (overnight for the deepest colour). Scrape it off — never wash it off — and keep water away for the first 12 hours.</li>
</ol>
<p>Full aftercare and stain-darkening tips live on the <a href="/about/">About &amp; Aftercare</a> page.</p>
</section>
<h2>The classic beginner shapes (learn these names)</h2>
<p>Almost every simple mehndi design is built from a few named shapes. Learn to draw these five and you can read — and copy — most beginner designs:</p>
<ul class="plain-list">
<li><strong>Gol tikki</strong> — a round motif in the centre of the palm: a small circle, a ring of petals, dots around it. The classic first palm design; our <a href="/mandala/">mandala designs</a> are its grown-up form.</li>
<li><strong>Arabic bail</strong> — a diagonal vine (bail) of leaves and flowers flowing from wrist to finger with open skin around it. See the <a href="/arabic/">Arabic collection</a>.</li>
<li><strong>Fingertip caps</strong> — the tips of the fingers filled solid or with tiny lines; they finish almost any hand design. See <a href="/finger/">finger designs</a>.</li>
<li><strong>Bracelet band (kangan)</strong> — a band around the wrist like a bangle, often with a chain up the back of the hand. Look in <a href="/back-hand/">back-hand designs</a>.</li>
<li><strong>Payal border</strong> — an anklet-style band for the foot with toe details. See <a href="/feet/">feet designs</a>.</li>
</ul>
<p>Before your first design you need paste and a cone: our <a href="/how-to-make-mehndi-cone/">step-by-step guide to making a mehndi cone at home</a> covers the recipe, dye-release timing and safety.</p>
<h2>Your first five designs, in learning order</h2>
<ol class="lessons">{steps_html}</ol>
<section class="faq"><h2>Before you start</h2>
<h3>What do I need?</h3><p>One henna cone (natural, brown henna — see the safety note on our <a href="/about/">About &amp; Aftercare</a> page), a tissue, and a steady table. Nothing else.</p>
<h3>How long does the colour last?</h3><p>Natural henna stains for 1–3 weeks depending on where it is (palms last longest) and how long the paste stayed on. Leave paste on at least 2 hours; overnight gives the deepest colour.</p>
<h3>My lines are shaky. Is that normal?</h3><p>Completely. Rest both elbows on the table, squeeze gently, and keep the cone moving — slow, hovering lines wobble more than steady ones.</p>
</section>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("beginner/index.html",
          head("Beginner Corner — Learn Mehndi, Easiest First | Mehndi Studio",
               "New to henna? How to use Mehndi Studio, how to apply mehndi step by step (cone handling, basic strokes), and the five easiest real designs to learn with, in order.",
               "/beginner/", extra_ld=ld) + body)

def designs_index():
    groups = {}
    for d in ALL:
        groups.setdefault(d["difficulty"], []).append(d)
    order = ["Very simple", "Simple", "Medium", "Detailed", "Bridal"]
    secs = ""
    for g in order:
        items = "".join(f'<li><a href="/designs/{d["slug"]}/">{esc(d["name"])}</a> — {d["minutes"]} min · {esc(d["style"])} · {esc(d["placement"])}</li>' for d in groups[g])
        secs += f'<h2 id="level-{g.lower().replace(" ", "-")}">{esc(g)} designs</h2><ul class="plain-list">{items}</ul>'
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "All mehndi designs",
          "numberOfItems": len(ALL),
          "itemListElement": [{"@type": "ListItem", "position": i + 1,
                               "url": f"{BASE}/designs/{d['slug']}/", "name": d["name"]}
                              for i, d in enumerate(ALL)]}
    body = HEADER + AD_TOP + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>All designs A–Z by level</span></nav>
<p class="eyebrow">Full index</p>
<h1>All {len(ALL)} mehndi designs, by level</h1>
<p class="lede">Every design on the site, grouped from very simple to full bridal. Prefer pictures? Start with the <a href="/#gallery">easiest designs on the home page</a> or a style collection instead.</p>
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
           ("How do I remove mehndi faster?",
            "There is no safe instant remover — natural henna fades as skin renews, usually over 1–3 weeks. Gentle exfoliation, warm water soaks and moisturising oil speed fading a little. Never use bleach or harsh chemicals on stained skin."),
           ("Can children use henna?",
            "Natural henna is traditionally used for children at festivals, but always patch-test a small dot first, use only natural (never 'black') henna, and supervise application.")]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq)
    body = HEADER + AD_TOP + f"""
<main id="main" tabindex="-1">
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
<h2>How we choose every design (our standards)</h2>
<p><strong>Real photographs only.</strong> Every design on Mehndi Studio is a real photograph of real henna on real skin, sourced from Wikimedia Commons and Openverse under free licences (CC0, public domain, CC BY or CC BY-SA). There are no illustrations and no AI-generated images in the gallery. Every photograph is credited to its photographer — see the <a href="/credits/">Photo Credits</a> page.</p>
<p><strong>Halal designs only.</strong> We keep the classic halal mehndi vocabulary: flowers, leaves and vines, paisleys, mandalas, geometric patterns, jewellery-style chains, dots and lines, crescents and stars. Designs that depict animate beings are excluded — no faces or portraits, no human figures, no animals, birds or fish, and no deity imagery. Borderline motifs are resolved conservatively: anything that reads as a creature — including animal-feather eye patterns — is left out.</p>
<p><strong>Beautiful, or it doesn't ship.</strong> A real, halal design still has to earn its place: clean, skilled application and clear photography. Sloppy, stained or poorly photographed designs are rejected in our curation pass, and the first screen of the gallery shows only the highest-rated photographs.</p>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("about/index.html",
          head("About Mehndi & Henna Aftercare | Mehndi Studio",
               "What mehndi is, the five aftercare rules for a deep stain, and honest safety guidance — including why to avoid 'black henna'.",
               "/about/", extra_ld=ld) + body)

def privacy():
    body = HEADER + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<p class="eyebrow">Privacy</p>
<h1>Privacy</h1>
<p class="lede">Mehndi Studio is a static website. We run no accounts, no sign-ups, no comments and no contact forms, and we collect no personal information about you.</p>
</section>
<h2>What runs on this site</h2>
<p>Pages are plain files and work entirely in your browser. Downloading a printable sheet simply downloads the image file — nothing is uploaded anywhere.</p>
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
<main id="main" tabindex="-1">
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
               ("legs", "Legs", "Legs"),
               ("full-arm", "Full arms — sleeves to the elbow", "Full arm")]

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
<main id="main" tabindex="-1">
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
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>Mandala Maker</span></nav>
<p class="eyebrow">Studio tool</p>
<h1>Mandala Maker — design your own mehndi</h1>
<p class="lede">Draw on one wedge of the circle and your strokes mirror live into every segment — a full mandala from a few strokes. Pick your symmetry, ink and background (paper, skin tones, or a hand outline to draw over), then download your design as a PNG or save it into <a href="/collection/">My Collection</a> as your own design.</p>
<p class="lede honest-note">Honest note: the gallery is all real photographs — but everything you make here is drawn by you. Your saved designs are your own drawings, they are labelled "your design" in My Collection, counted separately from the gallery, and stored only on this device. Nothing is uploaded.</p>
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


# ================= GUIDE: HOW TO MAKE A MEHNDI CONE =================
def cone_guide():
    steps = [
        ("Sift the henna powder", "Push 25 g of body-art-quality natural henna powder through a fine sieve into a glass or ceramic bowl. Sifting removes grit that would clog the cone tip and break your lines."),
        ("Mix the paste", "Stir in 1 teaspoon of sugar, then add lemon juice (or cooled strong black tea for sensitive skin) a little at a time — about 60–75 ml in total — until the paste is as thick as yoghurt and holds a soft peak."),
        ("Rest for dye release", "Press cling film directly onto the paste surface, cover the bowl, and leave it in a warm room for 6–12 hours. The top darkens from green to brownish-olive when the dye has released; a dab on your palm wiped off after five minutes should leave a faint orange mark."),
        ("Add oil and adjust", "Stir in 1 teaspoon of a skin-safe essential oil such as lavender, tea tree or cajeput (adults only; skip it for children or sensitive skin). Thin with a few drops of liquid until the paste falls off the spoon in a ribbon — toothpaste consistency pipes best."),
        ("Roll the cone", "Cut a rectangle of cellophane about 15 × 20 cm. Roll it into a tight cone with a closed point, and tape the outside seam so it cannot unroll."),
        ("Fill and seal", "Spoon paste in until the cone is about two-thirds full — overfilling makes it burst at the back. Fold the wide top down twice and tape it shut."),
        ("Snip the tip and test", "Snip the smallest possible hole in the tip — you can always cut more, never less. Test a line on paper, then practise dots, lines and teardrops before drawing on skin."),
        ("Patch test, then draw", "Always patch-test new paste on the inner arm first and wait. Then pick an easy design, rest both elbows on the table, and draw the main motif first, fill last."),
    ]
    faq = [("How long does homemade mehndi paste keep?",
            "Use released paste within about 12 hours at room temperature, or freeze filled cones — frozen natural henna paste keeps for months and thaws ready to use. Powder keeps best sealed, cool and dark."),
           ("Why did my mehndi stain pale orange?",
            "Usually the paste was used before dye release finished, the powder was old, or the paste came off too soon. Rest the paste 6–12 hours, leave it on skin at least 2 hours (overnight for the deepest colour), and expect the stain to darken over 24–48 hours."),
           ("Can I use water instead of lemon juice?",
            "Yes. Warm water or cooled black tea makes a gentler paste for sensitive skin; lemon juice gives a slightly slower, often deeper dye release. Either way, sugar keeps the paste flexible so it clings without cracking."),
           ("Is 'black henna' ever safe?",
            "No. Real henna stains orange to deep maroon-brown and never jet black. Pastes sold as instant 'black henna' can contain PPD, a chemical that can burn skin and cause lifelong allergies. Only use natural, PPD-free henna — see our safety guidance on the About & Aftercare page.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "HowTo", "name": "How to make a mehndi cone at home",
         "description": "Make natural henna paste and roll a mehndi cone at home: recipe, dye-release timing, filling, safety and storage.",
         "totalTime": "PT12H",
         "supply": [{"@type": "HowToSupply", "name": n} for n in
                    ("Body-art-quality natural henna powder (25 g)", "Lemon juice or cooled black tea",
                     "Sugar (1 teaspoon)", "Lavender, tea tree or cajeput oil (optional, adults only)",
                     "Cellophane sheet, tape, fine sieve, glass bowl")],
         "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": x}
                  for i, (t, x) in enumerate(steps)]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "How to make a mehndi cone",
             "item": BASE + "/how-to-make-mehndi-cone/"}]}]}
    steps_html = "".join(f"<li><strong>{esc(t)}.</strong> {esc(x)}</li>" for t, x in steps)
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq)
    easy = sorted((d for d in ALL if d["difficulty"] in ("Very simple", "Simple")),
                  key=lambda d: (COMPLEXITY[d["difficulty"]], d["minutes"], d["slug"]))[:4]
    body = HEADER + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>How to make a mehndi cone</span></nav>
<p class="eyebrow">Guide · Start here</p>
<h1>How to make a mehndi cone at home — paste recipe &amp; steps</h1>
<p class="lede">Fresh homemade paste stains darker than a shop cone that has sat on a shelf for months. This small batch (25 g of powder) fills about 2–3 cones — enough for both hands — and takes about 15 minutes of work plus 6–12 hours of resting while the dye releases. Natural henna only: if a paste promises instant jet-black colour, it is not henna and it is not safe.</p>
</section>
<section class="howto">
<h2>What you need</h2>
<ul class="plain-list">
<li><strong>25 g body-art-quality natural henna powder</strong>, finely sifted — fresh, greenish-brown, smelling of hay. This is the ingredient never to economise on.</li>
<li><strong>Lemon juice</strong> (about 60–75 ml), or cooled strong black tea / warm water for sensitive skin.</li>
<li><strong>1 teaspoon sugar</strong> — keeps the paste tacky and flexible so lines cling instead of cracking.</li>
<li><strong>1 teaspoon essential oil</strong> (lavender, tea tree or cajeput), optional and adults only — deepens the stain. Skip it for children.</li>
<li><strong>Cellophane sheet</strong> (about 15 × 20 cm per cone), tape, a fine sieve, and a glass or ceramic bowl.</li>
</ul>
<h2>Step by step</h2>
<ol class="steps">{steps_html}</ol>
<h2>Consistency troubleshooting</h2>
<ul class="plain-list">
<li><strong>Lines break or the tip clogs:</strong> paste too thick or unsifted — stir in liquid a few drops at a time and re-sift.</li>
<li><strong>Lines spread and blur:</strong> paste too thin — stir in a little more sifted powder and rest 30 minutes.</li>
<li><strong>Paste cracks and falls off skin:</strong> not enough sugar, or the room is very dry — add a pinch more sugar next batch and keep the design warm.</li>
<li><strong>Weak, pale stain:</strong> dye release was skipped or the paste was old — rest the full 6–12 hours and use fresh powder.</li>
</ul>
<p>Safety first: patch-test every new batch, keep paste away from eyes, and read the plain-language safety notes on our <a href="/about/">About &amp; Aftercare</a> page — including why 'black henna' must always be avoided. Aftercare (how long to leave paste on, how to get the darkest colour) lives there too.</p>
</section>
{AD_MID}<section class="faq"><h2>Questions</h2>{faq_html}</section>
<section>
<h2>Your cone is ready — draw one of these first</h2>
<p class="lede">The simplest real designs in the collection, easiest first. Each opens with elements, honest drawing time and step-by-step copy instructions. More in <a href="/easiest/">simple mehndi designs</a> and the <a href="/beginner/">Beginner Corner</a>.</p>
<div class="grid">
{chr(10).join(card(d) for d in easy)}
</div>
</section>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("how-to-make-mehndi-cone/index.html",
          head("How to Make a Mehndi Cone at Home | Mehndi Studio",
               "How to make a mehndi cone at home: natural henna paste recipe (powder, lemon, sugar), 6–12 hour dye release, rolling and filling the cone, safety and storage.",
               "/how-to-make-mehndi-cone/", extra_ld=ld) + body)


def darker_guide():
    faq = [("How can I make my mehndi darker?",
            "Fresh paste, 6–8 hours of contact, scrape instead of washing, keep water away while the stain develops, and keep hands warm."),
           ("How long does mehndi last?",
            "Usually 7–14 days, with colour peaking around 48 hours after the paste comes off. Palms stain darkest; arms and feet fade faster."),
           ("How long should I keep mehndi on before removing it?",
            "6–8 hours is a good target; overnight gives the deepest stain for most people. Under 2 hours usually means a pale orange result."),
           ("What is the easiest mehndi design for beginners?",
            "A central mandala with dots and fingertip bands on the front hand — see our easiest-first collection and the step-by-step mandala guide.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "How can I make my mehndi darker and last longer?",
         "description": "How long mehndi lasts, how long to keep it on, and honest aftercare for a darker stain.",
         "mainEntityOfPage": BASE + "/how-to-make-mehndi-darker-and-last-longer/"},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Darker mehndi aftercare",
             "item": BASE + "/how-to-make-mehndi-darker-and-last-longer/"}]}]}
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq)
    body = HEADER + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>Darker mehndi aftercare</span></nav>
<p class="eyebrow">Guide · Aftercare</p>
<h1>How to make mehndi darker &amp; last longer</h1>
<p class="lede">Dark mehndi is mostly patience: fresh paste, hours of contact, warmth, and keeping water away while the stain develops. No shortcuts, and no chemical “black henna” — ever.</p>
</section>
<section class="qa10" aria-label="Answer in 10 seconds">
<h2>Answer in 10 seconds</h2>
<p><strong>Darker:</strong> fresh paste + 6–8 hours on skin + scrape off, don't wash + no water/soap while it develops + warm hands. <strong>Lasts:</strong> 7–14 days, deepest at about 48 hours. <strong>Keep paste on:</strong> 6–8 hours, overnight for the deepest colour.</p>
</section>
<section class="howto">
<h2>The aftercare that works</h2>
<ul class="plain-list">
<li><strong>Fresh, natural paste</strong> — old shop cones give weak colour. Make your own with our <a href="/how-to-make-mehndi-cone/">mehndi cone guide</a> (25 g powder, 6–12 hour dye release).</li>
<li><strong>Keep it on 6–8 hours</strong> if you can; overnight is common before Eid or a wedding. Longer contact, darker stain.</li>
<li><strong>Scrape, do not wash</strong> — remove dried paste by rubbing/scraping, then avoid water and soap on the design for as long as practical (many people aim for 12–24 hours).</li>
<li><strong>Warmth helps</strong> — warm hands develop colour faster than cold ones; keep hands warm while the paste is on and after removal.</li>
<li><strong>Moisturise after the first day</strong> to slow fading, and avoid exfoliating scrubs on the design.</li>
</ul>
<h2>How long does mehndi last?</h2>
<p>Typically <strong>7–14 days</strong>. Colour peaks around <strong>48 hours</strong> after removal — it often looks orange at first and deepens — then fades as skin renews. Palms stain darkest and hold longest; the back of the hand, arms and feet fade faster. That is why bridal and Eid mehndi is applied one to two days before the event, not the same morning.</p>
<h2>Safety, plainly</h2>
<p>Avoid “black henna”: it can contain PPD, a chemical that causes serious allergic reactions and scarring. Natural henna is reddish-brown, never jet black. Patch-test new paste on the inner arm first. Every design in this studio is a real photograph, halal-curated: flowers, leaves, paisleys, mandalas and geometric patterns only — no faces, figures or animals.</p>
<p>Start with the <a href="/easiest/">easiest designs</a> or the <a href="/beginner/">Beginner Corner</a>, and draw a mandala step by step from the centre dot outward with our <a href="/how-to-draw-mandala-mehndi/">mandala guide</a>.</p>
</section>
{AD_MID}<section class="faq"><h2>Questions, answered</h2>{faq_html}</section>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("how-to-make-mehndi-darker-and-last-longer/index.html",
          head("How to Make Mehndi Darker & Last Longer | Mehndi Studio",
               "How long mehndi lasts (7–14 days, peak at 48 hours), how long to keep paste on (6–8 hours), and honest aftercare for a darker stain — no black henna, ever.",
               "/how-to-make-mehndi-darker-and-last-longer/", extra_ld=ld) + body)

def mandala_guide():
    faq = [("How do I draw a mandala mehndi step by step?",
            "Centre dot first, then work outward ring by ring: small circle, petal ring (compass points first), guide circle, filler band, dotted halo. Each ring checks the one before it."),
           ("What is the easiest mandala for a beginner?",
            "A three-ring palm mandala with eight petals and a dotted halo — about 10–15 minutes, and the dots forgive uneven spacing."),
           ("How long does a simple mandala mehndi design take?",
            "About 10–15 minutes for three rings, 20–30 minutes for four or five rings with finger bands or a wrist cuff. First attempts run slower; practise the rings on paper first."),
           ("Why does my mandala look lopsided?",
            "Usually the petal ring was drawn in order around the circle, so small spacing errors added up. Draw petals at 12, 3, 6 and 9 o'clock first, then fill the gaps — and let the dotted halo absorb what is left.")]
    steps = [
        ("Place the centre dot", "Rest the hand flat, fingers relaxed. Put one neat dot at the centre of the palm (or back of hand) — roughly where the main creases cross. Everything is measured from this dot."),
        ("Draw the heart circle", "A small circle about 1 cm wide around the dot. Fill it solid, leave the dot alone inside, or ring it with eight mini-dots."),
        ("Add the petal ring — compass first", "Draw four petals at 12, 3, 6 and 9 o'clock, then fill the four gaps. This is the whole secret to even spacing: never draw petals one after another around the circle."),
        ("Pull a guide circle", "One thin circle around the petal tips. It audits the ring — a petal that sits wide or short shows up here, while you can still balance it with the next ring."),
        ("Add a filler band", "Between guide circles, choose one forgiving filler: dots, scallops (humps), or small leaves. Dots forgive the most; scallops look like lace."),
        ("Second petals, offset", "A ring of larger petals sitting in the gaps of the first ring, not aligned with it. A dot or vein line inside each petal adds depth for almost no effort."),
        ("Finish with the dotted halo", "A ring of dots standing off the petals by a finger's width of clear skin, then one fine circle beyond the dots to close the medallion. The halo hides small unevenness better than any other ring."),
        ("Fingers and wrist (optional)", "Two fine lines with dots between them at each finger's middle joint, a small petal at each finger base pointing at the mandala, and a scalloped band at the wrist. Quiet fingers make the centre look richer."),
    ]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "HowTo", "name": "How to draw a mandala mehndi design step by step",
         "description": "Draw a mandala mehndi ring by ring: centre dot, petal ring, guide circle, filler band and dotted halo, with a ring planner for placement, size and honest time.",
         "totalTime": "PT20M",
         "supply": [{"@type": "HowToSupply", "name": n} for n in
                    ("One fresh natural henna cone with a fine tip", "Paper for a practice ring", "Tissue for blotting")],
         "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": x}
                  for i, (t, x) in enumerate(steps)]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Gallery", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "How to draw a mandala mehndi",
             "item": BASE + "/how-to-draw-mandala-mehndi/"}]}]}
    steps_html = "".join(f"<li><strong>{esc(t)}.</strong> {esc(x)}</li>" for t, x in steps)
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq)
    easy = sorted((d for d in ALL if d["style"] == "Mandala"),
                  key=lambda d: (COMPLEXITY[d["difficulty"]], d["minutes"], d["slug"]))[:4]
    planner = """
<section class="planner" id="ring-planner">
<h2>Mandala ring planner — your design, planned before the cone</h2>
<p class="lede">Pick where it goes, how many rings, and how it finishes. You get the exact ring-by-ring plan, a size guide, and an honest time estimate — copy it, print it, or save it on this device.</p>
<div class="plan-controls filter-row">
<label>Placement <select id="mp-place">
<option value="palm" selected>Front hand (palm)</option>
<option value="back">Back of hand</option>
<option value="foot">Top of foot</option>
<option value="wrist">Wrist mini</option>
</select></label>
<label>Rings <select id="mp-rings">
<option value="3" selected>3 rings — easiest first mandala</option>
<option value="4">4 rings — classic</option>
<option value="5">5 rings — full medallion</option>
</select></label>
<label>Petals per ring <select id="mp-petals">
<option value="8" selected>8 petals</option>
<option value="12">12 petals — denser</option>
</select></label>
<label>Finish <select id="mp-finish">
<option value="none" selected>Mandala only</option>
<option value="fingers">+ finger bands</option>
<option value="full">+ fingers &amp; wrist cuff</option>
</select></label>
</div>
<div class="plan-output" id="mp-output" aria-live="polite"></div>
<p class="plan-actions"><button class="btn" type="button" id="mp-copy">Copy my plan</button>
<button class="btn ghost" type="button" id="mp-print">Print my plan</button>
<button class="btn ghost" type="button" id="mp-clear">Clear saved plan</button>
<span class="plan-saved-note" id="mp-note" hidden></span></p>
<p class="pin-note">Times are honest estimates for a careful beginner, not a promise — your first mandala runs slower, the third much faster. Saved on this device only.</p>
</section>
<script>
(function(){
var place=document.getElementById('mp-place'),rings=document.getElementById('mp-rings'),
petals=document.getElementById('mp-petals'),finish=document.getElementById('mp-finish'),
out=document.getElementById('mp-output'),note=document.getElementById('mp-note');
var SIZES={palm:['Front hand (palm)','6–7 cm across','the palm stains darkest, so even thin lines read clearly'],
back:['Back of hand','5–6 cm across','the most-photographed view; leave clear skin around the halo'],
foot:['Top of foot','5–6 cm across','centre it over the instep, toes left quiet or dotted'],
wrist:['Wrist mini','3–4 cm across','small and quick; three rings is plenty here']};
var RINGNAMES=['Heart circle around the centre dot','Petal ring (compass points first, then fill gaps)',
'Guide circle + filler band (dots, scallops or small leaves)','Second petal ring, offset into the gaps',
'Dotted halo + closing circle'];
function plan(){
 var r=+rings.value,p=+petals.value,sz=SIZES[place.value];
 var mins=4+r*3+(p===12?3:0)+(finish.value==='fingers'?6:finish.value==='full'?10:0);
 var lines=[];
 for(var i=0;i<r;i++){lines.push('Ring '+(i+1)+': '+RINGNAMES[i]+(i===1||i===3?' — '+p+' petals':''));}
 if(finish.value!=='none')lines.push('Fingers: two fine lines with dots between at each middle joint; small petal at each finger base.');
 if(finish.value==='full')lines.push('Wrist: scalloped band between two lines, one dot inside each scallop.');
 var text='My mandala plan — '+sz[0]+', '+r+' rings, '+p+' petals\\nSize: about '+sz[1]+' ('+sz[2]+')\\n'+
   lines.map(function(l,i){return (i+1)+'. '+l;}).join('\\n')+
   '\\nEstimated drawing time: about '+mins+'–'+(mins+8)+' minutes (careful beginner).\\nKeep paste on 6–8 hours; colour peaks at about 48 hours.';
 out.innerHTML='<p><strong>'+sz[0]+'</strong> · about '+sz[1]+' — '+sz[2]+'.</p><ol class="steps">'+
   lines.map(function(l){return '<li>'+l+'</li>';}).join('')+'</ol>'+
   '<p><strong>Estimated drawing time: about '+mins+'–'+(mins+8)+' minutes.</strong> Then keep the paste on 6–8 hours; see the <a href="/how-to-make-mehndi-darker-and-last-longer/">aftercare guide</a> for the darkest stain.</p>';
 try{localStorage.setItem('mehndi-mandala-plan',JSON.stringify({place:place.value,rings:rings.value,petals:petals.value,finish:finish.value}));}catch(e){}
 return text;
}
try{var saved=JSON.parse(localStorage.getItem('mehndi-mandala-plan')||'null');
 if(saved){place.value=saved.place;rings.value=saved.rings;petals.value=saved.petals;finish.value=saved.finish;}}catch(e){}
[place,rings,petals,finish].forEach(function(el){el.addEventListener('change',plan);});
plan();
document.getElementById('mp-copy').addEventListener('click',function(){
 var t=plan();
 if(navigator.clipboard){navigator.clipboard.writeText(t).then(function(){note.hidden=false;note.textContent='Plan copied.';});}
 else{note.hidden=false;note.textContent=t;}});
document.getElementById('mp-print').addEventListener('click',function(){window.print();});
document.getElementById('mp-clear').addEventListener('click',function(){
 try{localStorage.removeItem('mehndi-mandala-plan');}catch(e){}
 note.hidden=false;note.textContent='Saved plan cleared from this device.';});
})();
</script>
"""
    body = HEADER + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>How to draw a mandala mehndi</span></nav>
<p class="eyebrow">Guide · Step by step</p>
<h1>How to draw a mandala mehndi design step by step</h1>
<p class="lede">A mandala is not one hard drawing — it is three to five easy rings, each one checking the ring before it. Centre dot, petals, dots, halo: a beginner's first clean mandala takes about 10–15 minutes.</p>
</section>
<section class="qa10" aria-label="Answer in 10 seconds">
<h2>Answer in 10 seconds</h2>
<p><strong>Order:</strong> centre dot → heart circle → petal ring (compass points first) → guide circle → filler band → dotted halo. <strong>Easiest:</strong> 3 rings, 8 petals, palm centre. <strong>Time:</strong> about 10–15 minutes; 20–30 with finger bands. Sketch it first in the <a href="/maker/">Mandala Maker</a>.</p>
</section>
{planner}
<section class="howto">
<h2>Step by step</h2>
<ol class="steps">{steps_html}</ol>
<h2>Fixing the three beginner problems</h2>
<ul class="plain-list">
<li><strong>Lopsided petals:</strong> you drew around the circle in order and errors added up. Compass points first (12, 3, 6, 9), then fill gaps — every ring, every time.</li>
<li><strong>Wobbly circles:</strong> turn the hand, not the wrist, and let the paste fall as a thread just off the skin instead of dragging the tip. A dotted halo over a wobbly circle hides it completely.</li>
<li><strong>Blobs at joins:</strong> ease off the squeeze before you stop moving, then lift. Pausing with pressure on is what makes the blob.</li>
</ul>
<p>Before your first design you need paste and a cone: our <a href="/how-to-make-mehndi-cone/">step-by-step cone guide</a> covers the recipe, dye-release timing and safety. After drawing, the <a href="/how-to-make-mehndi-darker-and-last-longer/">aftercare guide</a> covers keeping it on 6–8 hours for the darkest colour.</p>
</section>
{AD_MID}<section class="faq"><h2>Questions</h2>{faq_html}</section>
<section>
<h2>Copy a real one — easiest mandalas first</h2>
<p class="lede">Real photographs from the collection, easiest first. Each opens with elements, honest drawing time and step-by-step copy instructions. More in <a href="/mandala/">mandala designs</a> and the <a href="/easiest/">easiest collection</a>.</p>
<div class="grid">
{chr(10).join(card(d) for d in easy)}
</div>
</section>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("how-to-draw-mandala-mehndi/index.html",
          head("How to Draw Mandala Mehndi Step by Step | Mehndi Studio",
               "How to draw a mandala mehndi step by step: centre dot, petal rings, dotted halo — with a free ring planner for placement, size and honest drawing time.",
               "/how-to-draw-mandala-mehndi/", extra_ld=ld) + body)

def credits_page():
    rows = "".join(
        f'<li class="credit-row"><a href="/designs/{d["slug"]}/"><img src="{deriv(d, "thumbs", 160)[0]}" alt="" loading="lazy" decoding="async" width="60" height="75"></a>'
        f'<span><a href="/designs/{d["slug"]}/">{esc(d["name"])}</a> — photo by {esc(d["photo_author"])}, '
        f'<a href="{esc(d["photo_license_url"])}" target="_blank" rel="noopener">{esc(d["photo_license"])}</a>, '
        f'via {esc(d["photo_src"])} (<a href="{esc(d["photo_page"])}" target="_blank" rel="noopener">original</a>)</span></li>'
        for d in ALL)
    body = HEADER + AD_TOP + f"""
<main id="main" tabindex="-1">
<section class="page-hero band">
<nav class="crumbs"><a href="/">Gallery</a> › <span>Photo Credits</span></nav>
<p class="eyebrow">Credits &amp; licences</p>
<h1>Photo credits — every photograph, credited</h1>
<p class="lede">All {len(ALL)} designs on Mehndi Studio are real photographs shared by their photographers under free licences (CC0, public domain, CC BY or CC BY-SA) via Wikimedia Commons and Openverse. Each photograph is listed here with its author, licence and original page, and the same credit appears on every design page.</p>
</section>
<ul class="credit-list">{rows}</ul>
</main>
""" + AD_BOTTOM + COLL_JS + footer()
    write("credits/index.html",
          head("Photo Credits & Licences | Mehndi Studio",
               "Every Mehndi Studio photograph credited: author, licence and original source page for all real mehndi photos, from Wikimedia Commons and Openverse.",
               "/credits/") + body)

def sitemap():
    urls = [("/", "weekly", "1.0"), ("/designs/", "weekly", "0.8"),
            ("/maker/", "monthly", "0.8"),
            ("/collection/", "monthly", "0.6"),
            ("/beginner/", "monthly", "0.8"), ("/bridal/", "monthly", "0.8"),
            ("/eid/", "monthly", "0.8"), ("/about/", "monthly", "0.6"),
            ("/easiest/", "monthly", "0.8"), ("/arabic/", "monthly", "0.7"),
            ("/mandala/", "monthly", "0.7"), ("/back-hand/", "monthly", "0.7"),
            ("/front-hand/", "monthly", "0.7"), ("/feet/", "monthly", "0.7"),
            ("/kids/", "monthly", "0.7"), ("/floral/", "monthly", "0.7"),
            ("/traditional/", "monthly", "0.7"), ("/full-hand/", "monthly", "0.7"),
            ("/arm/", "monthly", "0.7"), ("/finger/", "monthly", "0.7"),
            ("/wedding-guest/", "monthly", "0.7"),
            ("/how-to-make-mehndi-cone/", "monthly", "0.8"),
            ("/how-to-draw-mandala-mehndi/", "monthly", "0.8"),
            ("/how-to-make-mehndi-darker-and-last-longer/", "monthly", "0.8"),
            ("/credits/", "monthly", "0.4"),
            ("/privacy/", "yearly", "0.3")]
    items = "\n".join(f'  <url><loc>{BASE}{u}</loc><changefreq>{c}</changefreq><priority>{p}</priority></url>'
                      for u, c, p in urls)
    for d in ALL:
        lic = f"<image:license>{esc(d['photo_license_url'])}</image:license>" if d["photo_license_url"] else ""
        items += (f'\n  <url><loc>{BASE}/designs/{d["slug"]}/</loc><changefreq>monthly</changefreq><priority>0.7</priority>'
                  f'<image:image><image:loc>{BASE}/assets/img/photos/{d["slug"]}.jpg</image:loc>'
                  f'<image:title>{esc(d["name"])} mehndi design — real photo</image:title>{lic}</image:image></url>')
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n{items}\n</urlset>\n')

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
    collection("bridal", "Bridal Mehndi Designs — Full Sets | Mehndi Studio",
               "Bridal mehndi designs: classic full-hand sets front and back, arms to the elbow, bridal feet, and a modern minimal bridal — each with time, steps and printable sheet.",
               "Bridal Mehndi Collection",
               "The full bridal shelf: classic full-hand sets, arms to the elbow, bridal feet and ankles — every one a real photograph. Every design lists its real drawing time, so you can plan the day honestly.",
               bridal,
               extra_html=planner_html(),
               eyebrow="Bridal collection",
               extra_scripts='<script src="/assets/js/planner.js" defer></script>\n',
               faq=[("When should bridal mehndi be applied?",
                     "One to two days before the wedding. Natural henna reaches its deepest colour 24–48 hours after the paste comes off."),
                    ("How long does a full bridal set take?",
                     "A classic front-and-back set with feet usually takes 3–5 hours of drawing in total, plus at least 30 minutes of drying before the bride needs to move around.")])
    eid = [d for d in ALL if "Eid" in d["occasions"]]
    collection("eid", "Eid Mehndi Designs — Chaand & Quick | Mehndi Studio",
               "Eid mehndi designs from 5-minute chaand (moon) motifs to full festive palms — every design with difficulty, time and a step-by-step guide.",
               "Eid Mehndi Designs",
               "For Chaand Raat and Eid morning: quick designs you can draw in minutes, crescent-moon motifs, and full festive palms for when there is time to celebrate properly — all real photographs.",
               eid,
               eyebrow="Eid collection",
               faq=[("What is the most traditional Eid design?",
                     "The chaand — a crescent moon, often with a star — drawn for Chaand Raat, the night the Eid moon is sighted. Look for the designs with moon and star elements in this collection."),
                    ("I only have a few minutes on Eid morning. What should I pick?",
                     "Start with the simplest designs in this collection — the very simple ones take about 5–15 minutes and still look complete. The Easiest collection gathers all of them in one place.")])
    easiest = [d for d in ALL if d["difficulty"] in ("Very simple", "Simple")]
    collection("easiest", "Simple Mehndi Designs for Beginners | Mehndi Studio",
               "The easiest mehndi designs: very simple and simple real photographs a beginner can copy, most in under 20 minutes, each with elements and step-by-step copy guides.",
               "Simple Mehndi Designs — Easiest First",
               "Start here: the simplest real designs in the collection — few bold elements, lots of bare skin, most finished in under 20 minutes. Every one was judged copyable by a beginner in our curation pass: simplest lines and fewest elements first.",
               easiest, eyebrow="Easiest first")
    collection("arabic", "Arabic Mehndi Designs — Real Photos | Mehndi Studio",
               "Arabic mehndi designs in real photographs: bold flowing vines, leaves and flowers with open space, each with difficulty, time and a step-by-step copy guide.",
               "Arabic Mehndi Designs",
               "Arabic style: bold, flowing trails of vines, leaves and flowers with plenty of open skin — the most forgiving style to copy, and one of the fastest to draw.",
               [d for d in ALL if d["style"] == "Arabic"], eyebrow="Style collection")
    collection("mandala", "Mandala Mehndi Designs — Real Photos | Mehndi Studio",
               "Mandala mehndi designs in real photographs: centred circles of petals, dots and rings for palms and hands, each with a step-by-step copy guide.",
               "Mandala Mehndi Designs",
               "The mandala shelf: one strong centre — a ring of petals, dots and circles — built outwards. Perfect symmetry practice, and the Mandala Maker can help you sketch your own first.",
               [d for d in ALL if d["style"] == "Mandala"], eyebrow="Style collection",
               extra_html='<section class="qa10"><h2>Learn to draw one yourself</h2><p>Every mandala here is built ring by ring from a centre dot. Our <a href="/how-to-draw-mandala-mehndi/">step-by-step mandala guide</a> plans your rings, petals and honest drawing time before you touch the cone — or sketch it first in the <a href="/maker/">Mandala Maker</a>.</p></section>',
               faq=[("What is the easiest mandala mehndi design to draw?",
                     "A three-ring palm mandala: centre dot, one ring of eight petals, and a dotted halo. It takes about 10–15 minutes and forgives wobbly lines because the dots hide small unevenness."),
                    ("How long does a simple mandala mehndi take?",
                     "About 10–15 minutes for a simple three-ring design, 20–30 minutes for four or five rings with finger bands. Every design card on this page shows its own honest drawing time.")])
    collection("back-hand", "Back Hand Mehndi Designs — Real Photos | Mehndi Studio",
               "Back-of-hand mehndi designs in real photographs, from 5-minute vines to full bridal backs, each with difficulty, time and a step-by-step copy guide.",
               "Back Hand Mehndi Designs",
               "Designs for the back of the hand — the most-photographed view in mehndi: trailing vines, centred mandalas, bracelet bands and full bridal coverage.",
               [d for d in ALL if d["placement"] == "Back hand"], eyebrow="Placement collection")
    collection("front-hand", "Front Hand & Palm Mehndi Designs | Mehndi Studio",
               "Front hand and palm mehndi designs in real photographs: centred palms, full coverage and simple first designs, each with a step-by-step copy guide.",
               "Front Hand Mehndi Designs",
               "Designs for the palm side: the deepest-staining skin on the hand, home of the classic centred palm design and full bridal fronts.",
               [d for d in ALL if d["placement"] == "Front hand"], eyebrow="Placement collection")
    collection("feet", "Feet Mehndi Designs — Real Photos | Mehndi Studio",
               "Mehndi designs for feet and ankles in real photographs: anklets, toe designs and full bridal feet, each with difficulty, time and a step-by-step copy guide.",
               "Feet Mehndi Designs",
               "For feet and ankles: anklet chains, toe rings of dots, and full bridal feet — the finishing touch of a complete set.",
               [d for d in ALL if d["placement"] == "Feet"], eyebrow="Placement collection")
    collection("kids", "Simple Mehndi Designs for Kids | Mehndi Studio",
               "Simple mehndi designs for kids: the easiest real photographs — small flowers, dots and vines a child can sit still for, each with a step-by-step copy guide.",
               "Simple Mehndi for Kids",
               "The smallest, quickest designs in the collection — little flowers, dot trails and simple vines that take minutes, chosen for short attention spans and small hands. Natural henna only, and always patch-test first (see About & Aftercare).",
               [d for d in ALL if "Kids" in d["occasions"]], eyebrow="Kids collection")
    collection("floral", "Floral Mehndi Designs — Real Photos | Mehndi Studio",
               "Floral mehndi designs in real photographs: roses, flower vines and leafy trails for hands, arms and feet, easiest first, each with difficulty, time and copy steps.",
               "Floral Mehndi Designs",
               "Flowers are the heart of halal mehndi: roses, buds, vines and leaves, from a single five-petal flower to full floral bridal coverage. Every design here is a real photograph, sorted easiest first so a beginner can start at the top.",
               [d for d in ALL if d["style"] == "Floral"], eyebrow="Style collection",
               faq=[("What is the easiest floral mehndi design to copy?",
                     "A single five-petal flower with a short leaf stem, or a simple flower vine along one side of the hand. Start with the very simple and simple designs at the top of this page — most take under 20 minutes."),
                    ("Are floral designs suitable for Eid and weddings?",
                     "Yes — floral trails suit Eid mornings and wedding guests alike. For a fuller festive look, pair a floral back hand with fingertip caps and a bracelet band at the wrist.")])
    collection("traditional", "Traditional Mehndi Designs — Real Photos | Mehndi Studio",
               "Traditional mehndi designs in real photographs: paisleys, jaali lattice, borders and full classic coverage, easiest first, each with difficulty, time and copy steps.",
               "Traditional Mehndi Designs",
               "The classic vocabulary: paisleys (ambi), jaali lattice netting, border bands, dots and fingertip caps, built up into full traditional coverage. Real photographs only, easiest first — the dense bridal-style sets are at the end.",
               [d for d in ALL if d["style"] == "Traditional"], eyebrow="Style collection",
               faq=[("What makes a mehndi design 'traditional'?",
                     "Full, structured coverage built from paisleys, jaali (lattice) filling, borders and dots — the style worn for weddings and festivals across Pakistan and India for generations, as opposed to open Arabic trails."),
                    ("How long does a traditional full-hand design take?",
                     "A medium traditional design takes roughly 30–45 minutes per hand; detailed and bridal coverage can take hours. Every card here shows that design's own honest drawing time.")])
    collection("full-hand", "Full Hand Mehndi Designs — Both Hands | Mehndi Studio",
               "Full hand mehndi designs for both hands in real photographs: matching front-and-back sets from simple pairs to full bridal coverage, easiest first, with times and steps.",
               "Full Hand Mehndi Designs — Both Hands",
               "Matching sets for both hands together — the way mehndi is actually worn for Eid, weddings and festivals. Sorted easiest first: simple pairs at the top, full bridal coverage at the end. Planning a complete bridal look? Use the set planner on the bridal page.",
               [d for d in ALL if d["placement"] == "Both hands"], eyebrow="Placement collection",
               faq=[("Should both hands match exactly?",
                     "Traditionally the two hands mirror each other, but many people now wear a fuller design on one hand and a lighter echo on the other. Either reads beautifully — matching sets here show the classic mirrored approach."),
                    ("How do I draw on my own dominant hand?",
                     "Draw the non-dominant hand first while both hands are free, let it dry fully, then copy onto the dominant hand slowly with elbows rested. Simpler designs from the top of this page are the forgiving place to start.")])
    collection("arm", "Arm & Forearm Mehndi Designs | Mehndi Studio",
               "Mehndi designs for arms and forearms in real photographs: forearm trails, bracelet bands and full bridal sleeves to the elbow, easiest first, with times and steps.",
               "Arm & Forearm Mehndi Designs",
               "From a single forearm vine to full bridal sleeves reaching the elbow. Arm designs finish a bridal set and photograph beautifully with bangles — every one here is a real photograph, easiest first.",
               [d for d in ALL if d["placement"] in ("Forearm", "Full arm")], eyebrow="Placement collection",
               faq=[("How far up the arm does bridal mehndi go?",
                     "Classic bridal sets reach the elbow or just below it; modern brides often stop mid-forearm. The full-arm designs at the end of this page show the complete sleeve look with honest drawing times.")])
    collection("finger", "Finger Mehndi Designs — Real Photos | Mehndi Studio",
               "Finger mehndi designs in real photographs: fingertip caps, ring chains and leaf trails that finish a hand design, easiest first, each with difficulty, time and steps.",
               "Finger Mehndi Designs",
               "Fingertip caps, ring chains and slim leaf trails — the details that finish a hand. Every design here includes real fingertip work in the photograph, sorted easiest first so you can practise caps on their own before a full hand.",
               [d for d in ALL if "fingertips" in d["elements"]], eyebrow="Placement collection",
               faq=[("What is the simplest finger mehndi design?",
                     "Fingertip caps: fill each fingertip solid or with a few neat lines, add one dot or tiny leaf below each nail. It takes minutes, suits every occasion, and is the classic finish for Eid and wedding-guest hands.")])
    collection("wedding-guest", "Wedding Guest Mehndi Designs | Mehndi Studio",
               "Mehndi designs for wedding guests in real photographs: festive but not bridal — medium and detailed hands, arms and feet, easiest first, each with time and copy steps.",
               "Wedding Guest Mehndi Designs",
               "For the wedding party, not the bride: festive, photogenic designs that stop short of full bridal coverage, so you celebrate without upstaging — or sitting for hours. Real photographs, easiest first; apply one to two days before the event for the deepest colour.",
               [d for d in ALL if "Wedding" in d["occasions"] and d["difficulty"] != "Bridal"],
               eyebrow="Occasion collection",
               faq=[("When should a wedding guest apply mehndi?",
                     "One to two days before the wedding. Natural henna reaches its deepest colour 24–48 hours after the paste comes off, so Chaand-style last-minute application looks pale in photos."),
                    ("How much mehndi is right for a guest?",
                     "Hands front and back with fingertip caps is the classic guest look; add feet for a multi-day celebration. Full sleeves to the elbow are traditionally the bride's — the designs here keep you festive and appropriate.")])
    cone_guide()
    darker_guide()
    mandala_guide()
    credits_page()
    my_collection_page()
    maker_page()
    about()
    privacy()
    notfound()
    sitemap()
    print(f"Built {len(ALL)} designs.")

if __name__ == "__main__":
    main()
