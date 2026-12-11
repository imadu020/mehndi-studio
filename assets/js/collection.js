/* Mehndi Studio — My Collection (device-only saved designs).
   Saved designs live ONLY in this browser's localStorage under one key.
   No account, no upload, nothing leaves the device. Clearing browser
   data clears the collection — the site says so wherever it matters.
   The one key holds two clearly separate lists:
     gallery — slugs of gallery designs saved with the ♡ button
     own     — the visitor's own Mandala Maker drawings (data-URL image,
               labelled "your design", never counted as gallery designs)
   Older saves were a plain array of slugs; they migrate to `gallery`. */
(function () {
  var KEY = "mehndi-studio-collection-v1";

  function isStr(s) { return typeof s === "string"; }
  function validOwn(o) {
    return o && typeof o === "object" && typeof o.id === "string" &&
      typeof o.img === "string" && o.img.indexOf("data:image/") === 0;
  }
  function readStore() {
    try {
      var raw = window.localStorage.getItem(KEY);
      if (!raw) return { gallery: [], own: [] };
      var parsed = JSON.parse(raw);
      if (Array.isArray(parsed)) return { gallery: parsed.filter(isStr), own: [] };
      if (parsed && typeof parsed === "object") {
        return {
          gallery: Array.isArray(parsed.gallery) ? parsed.gallery.filter(isStr) : [],
          own: Array.isArray(parsed.own) ? parsed.own.filter(validOwn) : []
        };
      }
    } catch (e) {}
    return { gallery: [], own: [] };
  }
  function writeStore(store) {
    try {
      window.localStorage.setItem(KEY, JSON.stringify(store));
      return true;
    } catch (e) { return false; }
  }
  function get() { return readStore().gallery; }
  function set(arr) {
    var store = readStore();
    store.gallery = arr;
    writeStore(store);
  }

  /* ---- the visitor's own Mandala Maker designs ---- */
  function getOwn() { return readStore().own; }
  function addOwn(img) {
    if (typeof img !== "string" || img.indexOf("data:image/") !== 0) return null;
    var store = readStore();
    var entry = {
      id: "own-" + Date.now().toString(36) + "-" + Math.floor(Math.random() * 1e9).toString(36),
      img: img,
      ts: Date.now(),
      own: true
    };
    store.own.unshift(entry);
    if (!writeStore(store)) return null; /* storage full/blocked — caller says so honestly */
    refresh();
    return entry;
  }
  function removeOwn(id) {
    var store = readStore();
    var before = store.own.length;
    store.own = store.own.filter(function (o) { return o.id !== id; });
    if (store.own.length !== before) writeStore(store);
    refresh();
  }
  function has(slug) { return get().indexOf(slug) !== -1; }
  function add(slugs) {
    var cur = get();
    slugs.forEach(function (s) { if (cur.indexOf(s) === -1) cur.push(s); });
    set(cur);
    refresh();
    return cur;
  }
  function toggle(slug) {
    var cur = get();
    var i = cur.indexOf(slug);
    if (i === -1) cur.push(slug); else cur.splice(i, 1);
    set(cur);
    refresh();
    return cur;
  }

  function paintButton(btn) {
    var saved = has(btn.getAttribute("data-save"));
    btn.setAttribute("aria-pressed", saved ? "true" : "false");
    btn.classList.toggle("saved", saved);
    if (btn.classList.contains("save-btn")) {
      btn.textContent = saved ? "♥ Saved — in My Collection" : "♡ Save to My Collection";
    }
  }
  function paintCounts() {
    var n = get().length + getOwn().length;
    document.querySelectorAll("[data-coll-count]").forEach(function (el) {
      el.textContent = n ? "(" + n + ")" : "";
      el.hidden = !n;
    });
  }
  function refresh() {
    document.querySelectorAll("[data-save]").forEach(paintButton);
    paintCounts();
    renderCollectionPage();
  }

  /* ---- /collection/ page rendering (only runs where the page exists) ---- */
  function renderCollectionPage() {
    var grid = document.getElementById("collection-grid");
    if (!grid) return;
    var dataEl = document.getElementById("design-data");
    var all = [];
    try { all = JSON.parse(dataEl.textContent); } catch (e) { all = []; }
    var bySlug = {};
    all.forEach(function (d) { bySlug[d.slug] = d; });
    var saved = get().filter(function (s) { return bySlug[s]; });

    var summary = document.getElementById("collection-summary");
    var empty = document.getElementById("collection-empty");
    var sets = document.getElementById("collection-sets");
    grid.innerHTML = "";
    renderOwnDesigns();
    if (empty) empty.hidden = !(saved.length === 0 && getOwn().length === 0);
    if (!saved.length) {
      if (summary) summary.textContent = "No gallery designs saved yet — on this device.";
      if (sets) sets.innerHTML = "";
      return;
    }
    var totalMin = 0;
    var occCount = {};
    saved.forEach(function (slug) {
      var d = bySlug[slug];
      totalMin += d.minutes;
      d.occasions.forEach(function (o) { occCount[o] = (occCount[o] || 0) + 1; });
      var art = document.createElement("article");
      art.className = "card";
      art.setAttribute("data-slug", d.slug);
      var occ = d.occasions.join("|");
      art.setAttribute("data-occasions", occ);
      var a = document.createElement("a");
      a.href = "/designs/" + d.slug + "/";
      var img = document.createElement("img");
      img.src = "/assets/img/cards/" + d.slug + ".webp";
      img.alt = d.name + " mehndi design — real photo";
      img.loading = "lazy";
      img.width = 600; img.height = 800;
      a.appendChild(img);
      var bodyEl = document.createElement("div");
      bodyEl.className = "card-body";
      var h = document.createElement("h3");
      var ha = document.createElement("a");
      ha.href = "/designs/" + d.slug + "/";
      ha.textContent = d.name;
      h.appendChild(ha);
      var facts = document.createElement("p");
      facts.className = "facts";
      facts.innerHTML = "";
      [d.difficulty, "⏱ " + d.minutes + " min", d.style, d.placement].forEach(function (t, i) {
        var chip = document.createElement("span");
        chip.className = "chip" + (i === 0 ? " diff" : "");
        chip.textContent = t;
        facts.appendChild(chip);
        facts.appendChild(document.createTextNode(" "));
      });
      var occP = document.createElement("p");
      occP.className = "occ-line";
      occP.textContent = "For: " + d.occasions.join(", ");
      var saveRow = document.createElement("p");
      saveRow.className = "save-row";
      var btn = document.createElement("button");
      btn.className = "save-btn";
      btn.type = "button";
      btn.setAttribute("data-save", d.slug);
      btn.setAttribute("aria-pressed", "true");
      saveRow.appendChild(btn);
      bodyEl.appendChild(h);
      bodyEl.appendChild(facts);
      bodyEl.appendChild(occP);
      bodyEl.appendChild(saveRow);
      art.appendChild(a);
      art.appendChild(bodyEl);
      grid.appendChild(art);
    });
    if (summary) {
      summary.textContent = saved.length + " design" + (saved.length === 1 ? "" : "s") +
        " saved · about " + totalMin + " minutes of drawing in total · stored on this device only";
    }
    if (sets) {
      var parts = Object.keys(occCount).sort().map(function (o) {
        return o + ": " + occCount[o];
      });
      sets.innerHTML = "";
      var h2 = document.createElement("h2");
      h2.textContent = "Your sets, by occasion";
      var p = document.createElement("p");
      p.className = "lede";
      p.textContent = parts.join(" · ") +
        ". A design can belong to more than one occasion — counts come from each design's own page.";
      sets.appendChild(h2);
      sets.appendChild(p);
    }
    /* wire the freshly rendered remove buttons */
    grid.querySelectorAll("[data-save]").forEach(function (btn) {
      paintButton(btn);
      btn.addEventListener("click", function () { toggle(btn.getAttribute("data-save")); });
    });
  }

  /* ---- the visitor's own designs (rendered only on /collection/) ----
     Kept in their own section with their own count: the gallery totals
     and per-occasion sets above never include them. */
  function renderOwnDesigns() {
    var section = document.getElementById("own-designs");
    if (!section) return;
    var own = getOwn();
    var grid = document.getElementById("own-grid");
    var summary = document.getElementById("own-summary");
    section.hidden = own.length === 0;
    if (grid) grid.innerHTML = "";
    if (!own.length) {
      if (summary) summary.textContent = "";
      return;
    }
    if (summary) {
      summary.textContent = own.length + " design" + (own.length === 1 ? "" : "s") +
        " drawn by you in the Mandala Maker · stored on this device only · counted separately from the gallery designs above";
    }
    if (!grid) return;
    own.forEach(function (o) {
      var art = document.createElement("article");
      art.className = "card own-card";
      art.setAttribute("data-own-id", o.id);
      var img = document.createElement("img");
      img.src = o.img;
      img.alt = "Your own mandala design, drawn by you in the Mandala Maker";
      img.loading = "lazy";
      img.width = 480; img.height = 480;
      var bodyEl = document.createElement("div");
      bodyEl.className = "card-body";
      var h = document.createElement("h3");
      h.textContent = "Your design";
      var facts = document.createElement("p");
      facts.className = "facts";
      var chip1 = document.createElement("span");
      chip1.className = "chip diff";
      chip1.textContent = "✎ Drawn by you";
      facts.appendChild(chip1);
      facts.appendChild(document.createTextNode(" "));
      var chip2 = document.createElement("span");
      chip2.className = "chip";
      var when = "";
      try { when = new Date(o.ts).toLocaleDateString(); } catch (e) {}
      chip2.textContent = when ? "Saved " + when : "Mandala Maker";
      facts.appendChild(chip2);
      var row = document.createElement("p");
      row.className = "save-row";
      var dl = document.createElement("a");
      dl.className = "save-btn own-dl";
      dl.href = o.img;
      dl.setAttribute("download", "my-mehndi-design.png");
      dl.textContent = "⬇ Download PNG";
      var rm = document.createElement("button");
      rm.className = "save-btn";
      rm.type = "button";
      rm.setAttribute("data-remove-own", o.id);
      rm.textContent = "Remove";
      rm.addEventListener("click", function () { removeOwn(o.id); });
      row.appendChild(dl);
      row.appendChild(document.createTextNode(" "));
      row.appendChild(rm);
      bodyEl.appendChild(h);
      bodyEl.appendChild(facts);
      bodyEl.appendChild(row);
      art.appendChild(img);
      art.appendChild(bodyEl);
      grid.appendChild(art);
    });
  }

  function init() {
    document.querySelectorAll("[data-save]").forEach(function (btn) {
      if (btn.closest && btn.closest("#collection-grid")) return; /* wired on render */
      paintButton(btn);
      btn.addEventListener("click", function () { toggle(btn.getAttribute("data-save")); });
    });
    paintCounts();
    renderCollectionPage();
  }

  window.MehndiCollection = {
    get: get, add: add, toggle: toggle, has: has,
    getOwn: getOwn, addOwn: addOwn, removeOwn: removeOwn
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else { init(); }
})();
