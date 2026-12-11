#!/usr/bin/env python3
"""Release verification for the real-photo catalogue.

Checks, against the BUILT html (not just the data):
  1. every catalogue photo file exists and is a valid JPEG;
  2. homepage card count == catalogue count; each card's data attributes
     match the data record (filter truth: for every filter value, the set
     the gallery would show equals the set computed from the data);
  3. every design page exists and references its photo;
  4. collection page card counts equal the data counts;
  5. no page still claims the photos are illustrations;
  6. sitemap contains every design URL + image entry.
Run after build.py. Exit code 0 = all pass.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from photos_data import PHOTOS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
    return cond


# 1. photo files
from PIL import Image
for p in PHOTOS:
    f = os.path.join(ROOT, "assets", "img", "photos", p["slug"] + ".jpg")
    if not check(os.path.exists(f), f"missing photo file {p['slug']}"):
        continue
    im = Image.open(f)
    check(im.format == "JPEG" and im.size == (p["img_w"], p["img_h"]),
          f"photo mismatch {p['slug']}: {im.format} {im.size}")

# 1b. derivatives (tools/make_derivatives.py): cards <=600w, thumbs <=160w,
# WebP, same aspect as the original; homepage must not reference full-size
# photos in <img> at all (grids/hero use derivatives, detail keeps original)
for p in PHOTOS:
    for kind, cap in (("cards", 600), ("thumbs", 160)):
        f = os.path.join(ROOT, "assets", "img", kind, p["slug"] + ".webp")
        if not check(os.path.exists(f), f"missing {kind} derivative {p['slug']}"):
            continue
        im = Image.open(f)
        want_w = min(cap, p["img_w"])
        want_h = round(p["img_h"] * want_w / p["img_w"])
        check(im.format == "WEBP" and im.size == (want_w, want_h),
              f"{kind} derivative mismatch {p['slug']}: {im.format} {im.size} "
              f"!= {(want_w, want_h)}")
_home_full = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
check(not re.search(r'<img[^>]+src="/assets/img/photos/', _home_full),
      "homepage <img> still references a full-size photo")
check(len(re.findall(r'<img[^>]+src="/assets/img/cards/[^"]+\.webp"',
                     _home_full)) >= len(PHOTOS),
      "homepage card derivatives missing")

# 2. homepage cards + filter truth
home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
# gallery.js filters only the cards inside the .filters section (the Design
# of the Day and editors' picks cards elsewhere on the page are featured
# copies of gallery designs, by design).
home = home[home.index('<section class="filters"'):home.index('<section class="collections band')]
cards = re.findall(r'<article class="card" data-slug="([^"]+)" data-difficulty="([^"]+)" '
                   r'data-occasions="([^"]*)" data-style="([^"]+)" data-placement="([^"]+)" data-time="([^"]+)"', home)
check(len(cards) == len(PHOTOS), f"homepage cards {len(cards)} != catalogue {len(PHOTOS)}")
by_slug = {p["slug"]: p for p in PHOTOS}
for slug, diff, occ, style, place, tband in cards:
    p = by_slug.get(slug)
    if not check(p is not None, f"card for unknown slug {slug}"):
        continue
    t = p["minutes"]
    want_band = "t1" if t < 10 else ("t2" if t <= 20 else ("t3" if t <= 40 else "t4"))
    check(diff == p["difficulty"] and occ == "|".join(p["occasions"]) and
          style == p["style"] and place == p["placement"] and tband == want_band,
          f"card attrs mismatch {slug}")
for field, key in (("difficulty", "difficulty"), ("style", "style"), ("placement", "placement")):
    for val in sorted({p[key] for p in PHOTOS}):
        shown = {c[0] for c in cards if c[{"difficulty": 1, "style": 3, "placement": 4}[field]] == val}
        want = {p["slug"] for p in PHOTOS if p[key] == val}
        check(shown == want, f"filter {field}={val}: shown {len(shown)} != data {len(want)}")
for val in sorted({o for p in PHOTOS for o in p["occasions"]}):
    shown = {c[0] for c in cards if val in c[2].split("|")}
    want = {p["slug"] for p in PHOTOS if val in p["occasions"]}
    check(shown == want, f"filter occasion={val}: shown {len(shown)} != data {len(want)}")

# 3. design pages
for p in PHOTOS:
    f = os.path.join(ROOT, "designs", p["slug"], "index.html")
    if not check(os.path.exists(f), f"missing design page {p['slug']}"):
        continue
    html = open(f, encoding="utf-8").read()
    check(f"/assets/img/photos/{p['slug']}.jpg" in html, f"design page lacks photo {p['slug']}")
    check(f'href="/assets/img/photos/{p["slug"]}.jpg" download' in html,
          f"design page download is not the full original {p['slug']}")
    check(p["photo_author"] in html, f"design page lacks credit {p['slug']}")

# 4. collection counts
def page_cards(path):
    html = open(os.path.join(ROOT, path), encoding="utf-8").read()
    return len(re.findall(r'<article class="card"', html))

expect = {
    "easiest/index.html": sum(1 for p in PHOTOS if p["difficulty"] in ("Very simple", "Simple")),
    "arabic/index.html": sum(1 for p in PHOTOS if p["style"] == "Arabic"),
    "mandala/index.html": sum(1 for p in PHOTOS if p["style"] == "Mandala"),
    "back-hand/index.html": sum(1 for p in PHOTOS if p["placement"] == "Back hand"),
    "front-hand/index.html": sum(1 for p in PHOTOS if p["placement"] == "Front hand"),
    "feet/index.html": sum(1 for p in PHOTOS if p["placement"] == "Feet"),
    "kids/index.html": sum(1 for p in PHOTOS if "Kids" in p["occasions"]),
    "eid/index.html": sum(1 for p in PHOTOS if "Eid" in p["occasions"]),
    "bridal/index.html": sum(1 for p in PHOTOS if p["difficulty"] == "Bridal" or (p["difficulty"] == "Detailed" and "Wedding" in p["occasions"])),
    "floral/index.html": sum(1 for p in PHOTOS if p["style"] == "Floral"),
    "traditional/index.html": sum(1 for p in PHOTOS if p["style"] == "Traditional"),
    "full-hand/index.html": sum(1 for p in PHOTOS if p["placement"] == "Both hands"),
    "arm/index.html": sum(1 for p in PHOTOS if p["placement"] in ("Forearm", "Full arm")),
    "finger/index.html": sum(1 for p in PHOTOS if "fingertips" in p["elements"]),
    "wedding-guest/index.html": sum(1 for p in PHOTOS if "Wedding" in p["occasions"] and p["difficulty"] != "Bridal"),
}
for path, want in expect.items():
    got = page_cards(path)
    check(got == want, f"{path}: {got} cards != {want} expected")

# 5. no illustration claims remain
for dirpath, _, files in os.walk(ROOT):
    if ".git" in dirpath or "photos" in dirpath.split(os.sep):
        continue
    for fn in files:
        if fn.endswith(".html"):
            t = open(os.path.join(dirpath, fn), encoding="utf-8").read()
            check("— illustration" not in t and "original illustration" not in t,
                  f"illustration claim left in {os.path.join(dirpath, fn)}")

# 6. sitemap
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
for p in PHOTOS:
    check(f"/designs/{p['slug']}/" in sm and f"/assets/img/photos/{p['slug']}.jpg" in sm,
          f"sitemap missing {p['slug']}")

print(f"photos: {len(PHOTOS)} | checks failed: {len(fails)}")
for f in fails[:20]:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
