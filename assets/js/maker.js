/* Mehndi Studio — Mandala Maker (/maker/).
   A symmetry drawing studio: draw on one wedge of the canvas and every
   stroke is mirrored live into all segments (4 / 6 / 8 / 12). Henna-brown
   inks on paper, skin-tone or hand-outline backgrounds. Finished designs
   download as a real PNG, or save into My Collection (device-only
   localStorage, via collection.js) labelled as the visitor's own work.
   Everything runs in the browser — nothing is uploaded anywhere. */
(function () {
  "use strict";

  var SIZE = 840; /* canvas backing store, square */
  var CENTER = SIZE / 2;

  /* ---- pure symmetry maths (unit-tested) ----
     A point maps to N points: itself rotated by k * (2π/N) around the
     centre, for k = 0..N-1. First point is always the point itself. */
  function segmentPoints(x, y, cx, cy, n) {
    var pts = [];
    var dx = x - cx, dy = y - cy;
    for (var k = 0; k < n; k++) {
      var a = (k * 2 * Math.PI) / n;
      var c = Math.cos(a), s = Math.sin(a);
      pts.push([cx + dx * c - dy * s, cy + dx * s + dy * c]);
    }
    return pts;
  }

  var INKS = [
    { name: "Henna brown", hex: "#6F3B12" },
    { name: "Deep maroon", hex: "#7F1D1D" },
    { name: "Cocoa", hex: "#3B2314" },
    { name: "Paste green", hex: "#5B6236" }
  ];
  var BRUSHES = [
    { name: "Fine", width: 3 },
    { name: "Medium", width: 6 },
    { name: "Bold", width: 11 }
  ];
  var BACKGROUNDS = {
    "paper": { name: "Paper", fill: "#FFFBF3", hand: false },
    "skin-light": { name: "Skin — light", fill: "#F3D3AE", hand: false },
    "skin": { name: "Skin — medium", fill: "#DCA06A", hand: false },
    "skin-deep": { name: "Skin — deep", fill: "#96613A", hand: false },
    "hand": { name: "Hand outline", fill: "#DCA06A", hand: true }
  };

  /* Clean vector hand silhouette (back of a hand, fingers up, thumb to the
     right) drawn as an outline guide on the 840×840 canvas. It is a simple
     line drawing to draw over — not a photograph. */
  var HAND_PATH = [
    "M 355 838",
    "L 348 600",
    "C 344 520 340 470 338 430",
    "C 336 380 334 330 336 285",
    "C 337 262 352 252 360 268",
    "C 366 300 366 340 368 375",
    "C 372 345 378 322 382 300",
    "C 384 240 386 180 390 140",
    "C 392 112 410 104 416 128",
    "C 420 180 420 250 422 302",
    "C 424 268 428 240 432 210",
    "C 436 150 440 110 446 92",
    "C 452 66 474 70 478 96",
    "C 482 160 482 245 484 308",
    "C 486 272 490 235 494 200",
    "C 498 155 502 128 508 116",
    "C 516 96 534 104 536 128",
    "C 538 180 536 245 534 302",
    "C 540 360 552 400 576 432",
    "C 612 472 634 522 628 560",
    "C 624 590 596 598 580 578",
    "C 560 552 538 522 524 500",
    "C 512 580 498 700 494 838",
    "Z"
  ].join(" ");

  function drawHandOutline(ctx) {
    var p = new Path2D(HAND_PATH);
    ctx.save();
    ctx.fillStyle = "rgba(255,240,220,0.20)";
    ctx.fill(p);
    ctx.strokeStyle = "rgba(80,44,18,0.60)";
    ctx.lineWidth = 4;
    ctx.lineJoin = "round";
    ctx.stroke(p);
    ctx.restore();
  }

  /* PNG export: the full drawing canvas, at its real size. */
  function exportPNG(canvas) {
    return canvas.toDataURL("image/png");
  }

  var api = {
    segmentPoints: segmentPoints,
    exportPNG: exportPNG,
    INKS: INKS,
    BRUSHES: BRUSHES,
    BACKGROUNDS: BACKGROUNDS,
    SIZE: SIZE
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  if (typeof window !== "undefined") window.MandalaMaker = api;

  /* ---- studio wiring (browser only) ---- */
  if (typeof document === "undefined") return;
  var canvas = document.getElementById("maker-canvas");
  if (!canvas) return;
  var guides = document.getElementById("maker-guides");
  var ctx = canvas.getContext("2d");
  var gtx = guides ? guides.getContext("2d") : null;

  var state = {
    segments: 8,
    brush: 1, /* Medium */
    ink: INKS[0].hex,
    bg: "skin",
    showGuides: true,
    strokes: [], /* {width, color, points:[[x,y],...]} */
    current: null
  };

  function paintBackground(target) {
    var bg = BACKGROUNDS[state.bg];
    target.fillStyle = bg.fill;
    target.fillRect(0, 0, SIZE, SIZE);
    if (bg.hand) drawHandOutline(target);
  }

  function drawStroke(target, stroke) {
    target.save();
    target.strokeStyle = stroke.color;
    target.fillStyle = stroke.color;
    target.lineWidth = stroke.width;
    target.lineCap = "round";
    target.lineJoin = "round";
    var pts = stroke.points;
    if (pts.length === 1) {
      /* a tap = a dot, in every segment */
      segmentPoints(pts[0][0], pts[0][1], CENTER, CENTER, state.segments).forEach(function (p) {
        target.beginPath();
        target.arc(p[0], p[1], stroke.width / 2, 0, Math.PI * 2);
        target.fill();
      });
      target.restore();
      return;
    }
    for (var i = 1; i < pts.length; i++) {
      var a = segmentPoints(pts[i - 1][0], pts[i - 1][1], CENTER, CENTER, state.segments);
      var b = segmentPoints(pts[i][0], pts[i][1], CENTER, CENTER, state.segments);
      for (var k = 0; k < state.segments; k++) {
        target.beginPath();
        target.moveTo(a[k][0], a[k][1]);
        target.lineTo(b[k][0], b[k][1]);
        target.stroke();
      }
    }
    target.restore();
  }

  function redraw() {
    paintBackground(ctx);
    state.strokes.forEach(function (s) { drawStroke(ctx, s); });
    if (state.current) drawStroke(ctx, state.current);
    paintGuides();
  }

  function paintGuides() {
    if (!gtx) return;
    gtx.clearRect(0, 0, SIZE, SIZE);
    if (!state.showGuides) return;
    gtx.save();
    gtx.strokeStyle = "rgba(127,29,29,0.28)";
    gtx.lineWidth = 1.5;
    gtx.setLineDash([8, 8]);
    for (var k = 0; k < state.segments; k++) {
      var a = (k * 2 * Math.PI) / state.segments;
      gtx.beginPath();
      gtx.moveTo(CENTER, CENTER);
      gtx.lineTo(CENTER + Math.cos(a) * CENTER, CENTER + Math.sin(a) * CENTER);
      gtx.stroke();
    }
    [0.25, 0.5, 0.75].forEach(function (f) {
      gtx.beginPath();
      gtx.arc(CENTER, CENTER, CENTER * f, 0, Math.PI * 2);
      gtx.stroke();
    });
    gtx.restore();
  }

  function canvasPos(evt) {
    var r = canvas.getBoundingClientRect();
    return [
      (evt.clientX - r.left) * (SIZE / r.width),
      (evt.clientY - r.top) * (SIZE / r.height)
    ];
  }

  var drawSurface = guides || canvas;
  drawSurface.addEventListener("pointerdown", function (evt) {
    evt.preventDefault();
    if (drawSurface.setPointerCapture) {
      try { drawSurface.setPointerCapture(evt.pointerId); } catch (e) {}
    }
    state.current = {
      width: BRUSHES[state.brush].width,
      color: state.ink,
      points: [canvasPos(evt)]
    };
    drawStroke(ctx, state.current); /* the dot, straight away */
  });
  drawSurface.addEventListener("pointermove", function (evt) {
    if (!state.current) return;
    evt.preventDefault();
    var p = canvasPos(evt);
    var last = state.current.points[state.current.points.length - 1];
    state.current.points.push(p);
    /* draw just the new piece, in every segment */
    var piece = { width: state.current.width, color: state.current.color, points: [last, p] };
    drawStroke(ctx, piece);
  });
  function endStroke() {
    if (!state.current) return;
    state.strokes.push(state.current);
    state.current = null;
    redraw();
  }
  drawSurface.addEventListener("pointerup", endStroke);
  drawSurface.addEventListener("pointercancel", endStroke);

  function bindGroup(selector, attr, fn) {
    document.querySelectorAll(selector).forEach(function (btn) {
      btn.addEventListener("click", function () {
        document.querySelectorAll(selector).forEach(function (b) {
          b.classList.toggle("active", b === btn);
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        fn(btn.getAttribute(attr));
      });
    });
  }
  bindGroup(".seg-btn", "data-segments", function (v) {
    state.segments = parseInt(v, 10) || 8;
    redraw(); /* existing strokes re-mirror at the new segment count */
  });
  bindGroup(".brush-btn", "data-brush", function (v) {
    state.brush = parseInt(v, 10) || 0;
  });
  bindGroup(".ink-btn", "data-ink", function (v) { state.ink = v; });
  bindGroup(".bg-btn", "data-bg", function (v) {
    if (BACKGROUNDS[v]) { state.bg = v; redraw(); }
  });

  var guidesToggle = document.getElementById("guides-toggle");
  if (guidesToggle) guidesToggle.addEventListener("change", function () {
    state.showGuides = guidesToggle.checked;
    paintGuides();
  });

  var undoBtn = document.getElementById("undo-btn");
  if (undoBtn) undoBtn.addEventListener("click", function () {
    state.strokes.pop();
    redraw();
  });
  var clearBtn = document.getElementById("clear-btn");
  if (clearBtn) clearBtn.addEventListener("click", function () {
    if (!state.strokes.length) return;
    if (window.confirm("Clear the whole design? This cannot be undone.")) {
      state.strokes = [];
      redraw();
    }
  });

  var note = document.getElementById("save-note");
  function showNote(text) {
    if (!note) return;
    note.textContent = text;
    note.hidden = false;
  }

  var dlBtn = document.getElementById("download-btn");
  if (dlBtn) dlBtn.addEventListener("click", function () {
    var url = exportPNG(canvas);
    var a = document.createElement("a");
    a.href = url;
    a.download = "my-mehndi-mandala.png";
    document.body.appendChild(a);
    a.click();
    a.remove();
    showNote("Downloaded as a PNG (" + SIZE + "×" + SIZE + "). Print it, pin it, or trace it onto paper to practise with a real cone.");
  });

  var saveBtn = document.getElementById("save-btn");
  if (saveBtn) saveBtn.addEventListener("click", function () {
    if (!state.strokes.length) {
      showNote("Draw something first — even one dot in the middle makes a mandala.");
      return;
    }
    if (!window.MehndiCollection || !window.MehndiCollection.addOwn) {
      showNote("Saving is unavailable in this browser right now — use Download PNG instead.");
      return;
    }
    /* store a 480×480 copy: big enough to view and re-download from the
       collection, small enough for device storage */
    var thumb = document.createElement("canvas");
    thumb.width = 480; thumb.height = 480;
    thumb.getContext("2d").drawImage(canvas, 0, 0, 480, 480);
    var entry = window.MehndiCollection.addOwn(thumb.toDataURL("image/png"));
    if (entry) {
      showNote("Saved to My Collection as your design — find it any time under My Collection (this device only).");
    } else {
      showNote("This device's storage is full, so the design could not be saved — use Download PNG instead so you don't lose it.");
    }
  });

  redraw();
})();
