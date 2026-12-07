/* Mehndi Studio — My Collection (device-only saved designs).
   Saved designs live ONLY in this browser's localStorage under one key.
   No account, no upload, nothing leaves the device. Clearing browser
   data clears the collection — the site says so wherever it matters. */
(function () {
  var KEY = "mehndi-studio-collection-v1";

  function get() {
    try {
      var raw = window.localStorage.getItem(KEY);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr.filter(function (s) { return typeof s === "string"; }) : [];
    } catch (e) { return []; }
  }
  function set(arr) {
    try { window.localStorage.setItem(KEY, JSON.stringify(arr)); } catch (e) {}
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
    var n = get().length;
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
    if (empty) empty.hidden = saved.length !== 0;
    if (!saved.length) {
      if (summary) summary.textContent = "No designs saved yet — on this device.";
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
      img.src = "/assets/img/" + d.slug + ".jpg";
      img.alt = d.name + " mehndi design — illustration";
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

  function init() {
    document.querySelectorAll("[data-save]").forEach(function (btn) {
      if (btn.closest && btn.closest("#collection-grid")) return; /* wired on render */
      paintButton(btn);
      btn.addEventListener("click", function () { toggle(btn.getAttribute("data-save")); });
    });
    paintCounts();
    renderCollectionPage();
  }

  window.MehndiCollection = { get: get, add: add, toggle: toggle, has: has };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else { init(); }
})();
