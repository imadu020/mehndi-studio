#!/usr/bin/env python3
"""Turn screened photo records into Mehndi Studio catalogue records.

Input records (from the screening merge) carry: placement, style, motifs,
complexity (1-5), beauty (1-3), licence/author/page_url, local file.
Output records carry the site's design fields: slug, name, difficulty,
minutes, occasions, style, placement, blurb, steps, tip, elements,
plus photo credit fields. All copy is generated from the photo's own
screened tags — nothing is invented beyond standard drawing guidance.
"""
import hashlib, json, re, sys

DIFF = {1: "Very simple", 2: "Simple", 3: "Medium", 4: "Detailed", 5: "Bridal"}
BASE_MIN = {1: 8, 2: 15, 3: 25, 4: 45, 5: 90}
PLACE_MULT = {"Fingers": 0.6, "Wrist": 0.7, "Feet": 0.9, "Front hand": 1.0,
              "Back hand": 1.0, "Forearm": 1.2, "Full arm": 1.4,
              "Both hands": 1.6, "Legs": 1.2}
PLACE_NOUN = {"Front hand": "Palm", "Back hand": "Back Hand",
              "Both hands": "Both Hands", "Feet": "Feet", "Forearm": "Forearm",
              "Full arm": "Full Arm", "Wrist": "Wrist", "Fingers": "Fingers",
              "Legs": "Legs"}
MOTIF_WORD = {"mandala": "Mandala", "paisley": "Paisley", "flower": "Floral",
              "rose": "Rose", "leaves": "Leaf", "vine": "Vine", "dots": "Dotwork",
              "lines": "Line", "jaali": "Jaali Lattice",
              "peacock-feather-pattern": "Peacock Feather", "feather": "Feather",
              "heart": "Heart", "moon-star": "Moon & Star",
              "geometric": "Geometric", "diamond": "Diamond",
              "bracelet-band": "Bracelet Band", "ring-chain": "Ring Chain",
              "anklet": "Anklet", "toe-design": "Toe", "grid": "Grid",
              "swirls": "Swirl", "lotus": "Lotus", "mango": "Mango Paisley",
              "checker": "Checker", "border-band": "Border Band",
              "fingertips": "Fingertip"}
STEP_PHRASE = {
    "mandala": "Draw the central mandala first: a small circle, a ring of petals around it, then a ring of dots outside",
    "paisley": "Draw the main paisley (mango) shape nice and big, then outline it with a second line just inside the edge",
    "flower": "Draw the biggest flower first, petals bold and even, and let it anchor the whole design",
    "rose": "Draw the rose first — spiral centre, then two rings of rounded petals around it",
    "lotus": "Draw the lotus first: three pointed petals in the centre, then a wider petal each side",
    "vine": "Draw the flowing vine line in one confident stroke — everything else hangs off it",
    "leaves": "Draw the leaf shapes along the main line, alternating sides and shrinking as you go",
    "jaali": "Fill the background areas with the jaali net: fine diagonal lines one way, then the other way to make the lattice",
    "geometric": "Rule the main geometric shapes first — triangles and diamonds — keeping the spacing even",
    "diamond": "Draw the diamond shapes first, evenly spaced, and build the pattern out from them",
    "grid": "Draw the grid first, light and even, then fill each cell with its small motif",
    "checker": "Draw the checker band: a row of squares, alternate squares filled solid",
    "heart": "Draw the heart in two halves — left curve, then right curve — so it stays symmetrical",
    "moon-star": "Draw the crescent moon (a big curve with a smaller curve inside it), then add the star at its tip",
    "bracelet-band": "Draw the bracelet band around the wrist first: two lines with the pattern between them",
    "ring-chain": "Draw the ring chain: a slim line from the ring finger down to the wrist motif, with tiny links along it",
    "anklet": "Draw the anklet line around the ankle first, then hang the small motifs below it",
    "border-band": "Draw the border band first — two parallel lines — and fill between them with the repeating motif",
    "peacock-feather-pattern": "Draw the peacock-feather eye: a teardrop, a smaller teardrop inside, and fine strands fanning below",
    "feather": "Draw the feather's central stem as one curving line, then the fine strands off each side",
    "swirls": "Draw the big swirls first, curling them in opposite directions so the design flows",
    "mango": "Draw the mango paisley big and bold, tip curving to one side",
    "dots": "Place the dot rows: evenly spaced dots to frame the main motif and fill the empty skin",
    "lines": "Add the fine line work — parallel lines and hatching — to shade the main shapes",
    "fingertips": "Finish the fingers: a small motif or dot pattern on each fingertip, matching on every finger",
    "toe-design": "Finish the toes with a small matching motif on each toe",
}
TIPS = {
    1: "Keep your lines bold and few — at this size, confidence looks better than detail.",
    2: "Mark the main motif's position with a tiny dot first, so the design lands centred.",
    3: "Work from the centre outwards and turn the hand, not the cone, to keep curves smooth.",
    4: "Draw all the outlines first and let them settle for a minute before adding the fine fill.",
    5: "Plan the layout in pencil-thin henna dots first — a full bridal set rewards a map.",
}
STYLE_LEAD = {"Arabic": "Arabic", "Moroccan": "Moroccan", "Bridal": "Bridal",
              "Mandala": "Mandala"}


def minutes_for(rec):
    m = BASE_MIN[rec["complexity"]] * PLACE_MULT.get(rec["placement"], 1.0)
    return max(5, int(round(m / 5.0)) * 5)


def occasions_for(rec):
    occ = []
    if rec["style"] == "Bridal" or rec["complexity"] == 5:
        occ = ["Wedding"]
    if "moon-star" in rec["motifs"]:
        occ.append("Eid")
    if rec["complexity"] == 1 or (rec["complexity"] == 2 and rec["placement"] in ("Fingers", "Wrist", "Back hand")):
        occ.append("Kids")
    if rec["complexity"] <= 2:
        occ += ["Eid", "Party", "Daily"]
    elif rec["complexity"] == 3:
        occ += ["Party", "Festivals"]
    if rec["placement"] == "Feet" and "Wedding" not in occ:
        occ.append("Wedding")
    seen, out = set(), []
    for o in occ:
        if o not in seen:
            seen.add(o); out.append(o)
    return out[:4] or ["Party"]


def name_for(rec, used):
    motifs = [m for m in rec["motifs"].split(",") if m]
    words = []
    lead = STYLE_LEAD.get(rec["style"])
    mwords = [MOTIF_WORD.get(m, m.title()) for m in motifs[:2]]
    parts = ([lead] if lead else []) + mwords + [PLACE_NOUN[rec["placement"]]]
    name = " ".join(dict.fromkeys(parts))  # dedupe preserving order
    base, n = name, 2
    while name in used:
        name = f"{base} {['II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX'][n-2]}" if n <= 20 else f"{base} {n}"
        n += 1
    used.add(name)
    return name


def blurb_for(rec):
    motifs = [m for m in rec["motifs"].split(",") if m]
    mtxt = ", ".join(MOTIF_WORD.get(m, m).lower() for m in motifs[:4])
    c = rec["complexity"]
    who = {1: "A perfect first design — a few bold shapes and lots of bare skin.",
           2: "An easy win for beginners: one main motif and simple extras.",
           3: "A relaxed weekend design — several motifs, but nothing fussy.",
           4: "A patient, detailed piece with fine fill work — allow a quiet hour.",
           5: "Full bridal density: fine lines and complete coverage, the real celebration set."}[c]
    return (f"A real photograph of a {rec['style'].lower()} mehndi design on the "
            f"{rec['placement'].lower()}, built from {mtxt}. {who}")


FILL_MOTIFS = {"jaali", "dots", "lines", "checker", "grid"}

def steps_for(rec):
    raw = [m for m in rec["motifs"].split(",") if m]
    motifs = [m for m in raw if m not in FILL_MOTIFS] + [m for m in raw if m in FILL_MOTIFS]
    steps = []
    for m in motifs:
        if m in STEP_PHRASE and len(steps) < 3:
            steps.append(STEP_PHRASE[m] + ".")
    if not steps:
        steps.append("Draw the largest shape in the photograph first and let it anchor the design.")
    steps.append("Add the smaller details last — dots, tiny leaves and fine lines — once the big shapes are in place.")
    steps.append("Let the paste dry completely (at least 30 minutes, longer for a deeper stain), then scrape it off gently — no water for the first hours.")
    return steps


def slugify(name, used):
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    base, n = s, 2
    while s in used:
        s = f"{base}-{n}"; n += 1
    used.add(s)
    return s


def convert(records):
    used_names, used_slugs, out = set(), set(), []
    for rec in records:
        rec = dict(rec)
        rec["motifs"] = ",".join(m.strip() for m in rec["motifs"].split(",") if m.strip())
        name = name_for(rec, used_names)
        slug = slugify(name, used_slugs)
        out.append({
            "slug": slug, "name": name,
            "difficulty": DIFF[rec["complexity"]],
            "minutes": minutes_for(rec),
            "occasions": occasions_for(rec),
            "style": rec["style"], "placement": rec["placement"],
            "blurb": blurb_for(rec), "steps": steps_for(rec),
            "tip": TIPS[rec["complexity"]],
            "elements": [m for m in rec["motifs"].split(",") if m],
            "beauty": rec["beauty"], "complexity": rec["complexity"],
            "photo": {"src": rec["src"], "page_url": rec["page_url"],
                      "license": rec["license"], "license_url": rec.get("license_url"),
                      "author": rec.get("author"), "file": rec["file"]},
        })
    return out


if __name__ == "__main__":
    records = json.load(open(sys.argv[1]))
    result = convert(records)
    json.dump(result, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
    print(f"{len(result)} catalogue records")
    for r in result[:8]:
        print("-", r["name"], "|", r["difficulty"], "|", r["minutes"], "min |",
              r["style"], "|", r["placement"], "|", ", ".join(r["occasions"]))
