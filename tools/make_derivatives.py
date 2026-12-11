#!/usr/bin/env python3
"""Generate card/thumb WebP derivatives from the full-size photo originals.

Performance fix (11 Dec 2026): the homepage referenced 42+ MB of 1000px
JPEGs for ~270px card slots. Grids/hero/credits now use derivatives;
design pages, downloads, OG tags and the sitemap keep the FULL originals
in assets/img/photos/ (never modified by this script).

  assets/img/cards/<slug>.webp   max width 600, quality 80  (grid cards,
                                 hero panel, related, My Collection)
  assets/img/thumbs/<slug>.webp  max width 160, quality 80  (credits rows)

Never upscales: a source narrower than the cap keeps its own width.
Idempotent: skips derivatives newer than their source. Orphan derivatives
(slug no longer in the catalogue) are removed. Run after adding photos,
before build.py. build.py computes the same derivative dimensions from
photos_data (see deriv() there) — keep the caps in sync.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from photos_data import PHOTOS  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPECS = [("cards", 600), ("thumbs", 160)]
QUALITY = 80


def make(src, dst, max_w):
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return False
    im = Image.open(src).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)),
                       Image.LANCZOS)
    im.save(dst, "WEBP", quality=QUALITY, method=4)
    return True


def main():
    slugs = {p["slug"] for p in PHOTOS}
    for kind, max_w in SPECS:
        outdir = os.path.join(ROOT, "assets", "img", kind)
        os.makedirs(outdir, exist_ok=True)
        made = skipped = removed = 0
        total = 0
        for p in PHOTOS:
            src = os.path.join(ROOT, "assets", "img", "photos",
                               p["slug"] + ".jpg")
            dst = os.path.join(outdir, p["slug"] + ".webp")
            if make(src, dst, max_w):
                made += 1
            else:
                skipped += 1
            total += os.path.getsize(dst)
        for fn in os.listdir(outdir):
            if fn.endswith(".webp") and fn[:-5] not in slugs:
                os.remove(os.path.join(outdir, fn))
                removed += 1
        print(f"{kind}: {made} made, {skipped} up-to-date, {removed} orphans "
              f"removed, total {total / 1e6:.2f} MB for {len(PHOTOS)} photos")


if __name__ == "__main__":
    main()
