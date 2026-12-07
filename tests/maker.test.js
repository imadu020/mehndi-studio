/* Mehndi Studio — Mandala Maker tests (Wave D).
   Run: node tests/maker.test.js
   Covers: symmetry maths, save-to-collection round-trip (incl. legacy
   migration + quota failure), PNG export validity at canvas size, and
   per-occasion counts staying gallery-only. */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const assert = require("assert");

const ROOT = path.join(__dirname, "..");
let passed = 0;
function ok(name, fn) {
  fn();
  passed++;
  console.log("  ✓ " + name);
}

/* ---------- 1. symmetry maths ---------- */
const maker = require(path.join(ROOT, "assets/js/maker.js"));
console.log("symmetry maths");
ok("a point maps to N segment points (N = 4, 6, 8, 12)", () => {
  for (const n of [4, 6, 8, 12]) {
    const pts = maker.segmentPoints(520, 420, 420, 420, n);
    assert.strictEqual(pts.length, n, "count for n=" + n);
  }
});
ok("first point is the point itself; radius preserved; angles exact", () => {
  const cx = 420, cy = 420;
  const pts = maker.segmentPoints(cx + 100, cy, cx, cy, 4);
  const want = [[520, 420], [420, 520], [320, 420], [420, 320]];
  pts.forEach((p, i) => {
    assert.ok(Math.abs(p[0] - want[i][0]) < 1e-9, "x at k=" + i);
    assert.ok(Math.abs(p[1] - want[i][1]) < 1e-9, "y at k=" + i);
  });
  for (const n of [6, 8, 12]) {
    maker.segmentPoints(cx + 37, cy + 91, cx, cy, n).forEach((p) => {
      const r = Math.hypot(p[0] - cx, p[1] - cy);
      assert.ok(Math.abs(r - Math.hypot(37, 91)) < 1e-9, "radius n=" + n);
    });
    // consecutive points are exactly 2π/n apart
    const ps = maker.segmentPoints(cx + 50, cy, cx, cy, n);
    const a0 = Math.atan2(ps[0][1] - cy, ps[0][0] - cx);
    const a1 = Math.atan2(ps[1][1] - cy, ps[1][0] - cx);
    assert.ok(Math.abs((a1 - a0) - (2 * Math.PI) / n) < 1e-9, "step angle n=" + n);
  }
});
ok("centre point maps to itself N times", () => {
  maker.segmentPoints(420, 420, 420, 420, 8).forEach((p) => {
    assert.deepStrictEqual(p, [420, 420]);
  });
});

/* ---------- DOM + localStorage stubs for collection.js ---------- */
class El {
  constructor(tag) {
    this.tagName = tag; this.children = []; this.attrs = {};
    this._text = ""; this._html = ""; this.hidden = false; this.className = "";
    this.classList = { toggle() {}, contains() { return false; } };
  }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attrs[k] = v; }
  getAttribute(k) { return this.attrs[k]; }
  addEventListener() {}
  querySelectorAll() { return []; }
  set textContent(v) { this._text = String(v); this.children = []; }
  get textContent() { return this._text + this.children.map((c) => c.textContent || "").join(""); }
  set innerHTML(v) { this._html = v; if (v === "") this.children = []; }
  get innerHTML() { return this._html; }
}
function makeLocalStorage(seed) {
  const map = new Map(Object.entries(seed || {}));
  return {
    getItem: (k) => (map.has(k) ? map.get(k) : null),
    setItem: (k, v) => { map.set(k, String(v)); },
    removeItem: (k) => { map.delete(k); },
    _map: map
  };
}
const DESIGNS_JSON = JSON.stringify([
  { slug: "design-a", name: "Design A", difficulty: "Simple", minutes: 10, style: "Arabic", placement: "Back hand", occasions: ["Eid", "Wedding"] },
  { slug: "design-b", name: "Design B", difficulty: "Simple", minutes: 15, style: "Indian", placement: "Front hand", occasions: ["Eid"] }
]);
function loadCollection(ls) {
  const byId = {};
  ["collection-grid", "collection-summary", "collection-empty", "collection-sets",
   "own-designs", "own-grid", "own-summary"].forEach((id) => { byId[id] = new El("div"); });
  const dataEl = new El("script");
  dataEl.textContent = DESIGNS_JSON;
  byId["design-data"] = dataEl;
  const document = {
    readyState: "complete",
    getElementById: (id) => byId[id] || null,
    createElement: (t) => new El(t),
    createTextNode: (t) => ({ textContent: t }),
    querySelectorAll: () => [],
    addEventListener() {}
  };
  const window = { localStorage: ls };
  const sandbox = { window, document, console, JSON, Date, Math };
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "assets/js/collection.js"), "utf8"), sandbox);
  return { api: window.MehndiCollection, byId };
}

/* ---------- 2. save-to-collection round-trip ---------- */
console.log("collection round-trip");
const PNG_THUMB = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==";
ok("legacy array saves migrate to the gallery list", () => {
  const ls = makeLocalStorage({ "mehndi-studio-collection-v1": JSON.stringify(["design-a"]) });
  const { api } = loadCollection(ls);
  assert.strictEqual(JSON.stringify(api.get()), JSON.stringify(["design-a"]));
  assert.strictEqual(api.getOwn().length, 0);
});
ok("own design saves, round-trips, and removes — gallery untouched", () => {
  const ls = makeLocalStorage({});
  const { api } = loadCollection(ls);
  api.add(["design-a"]);
  const entry = api.addOwn(PNG_THUMB);
  assert.ok(entry && entry.own === true && entry.id.indexOf("own-") === 0);
  const own = api.getOwn();
  assert.strictEqual(own.length, 1);
  assert.strictEqual(own[0].img, PNG_THUMB);
  assert.strictEqual(JSON.stringify(api.get()), JSON.stringify(["design-a"]), "gallery list unaffected by own save");
  // both lists live under the SAME localStorage key
  const stored = JSON.parse(ls._map.get("mehndi-studio-collection-v1"));
  assert.strictEqual(JSON.stringify(stored.gallery), JSON.stringify(["design-a"]));
  assert.strictEqual(stored.own.length, 1);
  api.removeOwn(entry.id);
  assert.strictEqual(api.getOwn().length, 0);
  assert.strictEqual(JSON.stringify(api.get()), JSON.stringify(["design-a"]), "gallery survives own removal");
});
ok("non-image saves are refused; quota failure returns null, gallery intact", () => {
  const ls = makeLocalStorage({ "mehndi-studio-collection-v1": JSON.stringify(["design-b"]) });
  const { api } = loadCollection(ls);
  assert.strictEqual(api.addOwn("https://example.com/x.png"), null);
  ls.setItem = () => { throw new Error("QuotaExceededError"); };
  assert.strictEqual(api.addOwn(PNG_THUMB), null);
  assert.strictEqual(JSON.stringify(api.get()), JSON.stringify(["design-b"]));
});
ok("per-occasion counts remain gallery-only on the collection page", () => {
  const ls = makeLocalStorage({});
  const { api, byId } = loadCollection(ls);
  api.add(["design-a", "design-b"]);
  api.addOwn(PNG_THUMB);
  api.addOwn(PNG_THUMB);
  const summary = byId["collection-summary"].textContent;
  assert.ok(summary.indexOf("2 designs saved") === 0, "gallery summary counts 2, got: " + summary);
  const setsText = byId["collection-sets"].textContent;
  assert.ok(setsText.includes("Eid: 2"), "Eid count from gallery only, got: " + setsText);
  assert.ok(setsText.includes("Wedding: 1"), "Wedding count from gallery only");
  const ownSummary = byId["own-summary"].textContent;
  assert.ok(ownSummary.includes("2 designs drawn by you"), "own count separate, got: " + ownSummary);
  assert.strictEqual(byId["own-grid"].children.length, 2, "two own cards rendered");
  assert.strictEqual(byId["own-designs"].hidden, false, "own section visible");
  const card = byId["own-grid"].children[0];
  assert.ok(card.textContent.includes("Your design"), "own card labelled 'Your design'");
  assert.ok(card.textContent.includes("Drawn by you"), "own card labelled as the visitor's work");
});

/* ---------- 3. PNG export ---------- */
console.log("PNG export");
ok("export is a valid PNG at the full canvas size", () => {
  const fixture = fs.readFileSync(path.join(__dirname, "fixture-840.png"));
  const dataUrl = "data:image/png;base64," + fixture.toString("base64");
  const stubCanvas = {
    width: maker.SIZE, height: maker.SIZE,
    toDataURL(type) { assert.strictEqual(type, "image/png"); return dataUrl; }
  };
  const out = maker.exportPNG(stubCanvas);
  assert.ok(out.indexOf("data:image/png;base64,") === 0, "PNG data URL");
  const buf = Buffer.from(out.split(",")[1], "base64");
  // PNG signature
  assert.deepStrictEqual([...buf.subarray(0, 8)], [137, 80, 78, 71, 13, 10, 26, 10], "PNG magic bytes");
  // IHDR width/height must equal the canvas size
  assert.strictEqual(buf.toString("ascii", 12, 16), "IHDR");
  assert.strictEqual(buf.readUInt32BE(16), stubCanvas.width, "PNG width == canvas width");
  assert.strictEqual(buf.readUInt32BE(20), stubCanvas.height, "PNG height == canvas height");
  assert.strictEqual(maker.SIZE, 840, "canvas backing store is 840×840");
});

console.log("\nAll " + passed + " maker tests passed.");
