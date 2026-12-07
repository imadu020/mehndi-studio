/* Mehndi Studio — "Plan my bridal set" (on /bridal/).
   Assembles hands + arms + feet + legs picks from the Bridal-tier designs
   already in the collection. Times are each design's own recorded minutes
   (data-minutes on the options, straight from the design data). Nothing is
   invented; the plan renders on page load and on every change. */
(function () {
  var out = document.getElementById("plan-output");
  if (!out) return;
  var selects = Array.prototype.slice.call(document.querySelectorAll(".plan-select"));

  function fmt(total) {
    if (total < 60) return total + " min";
    var h = Math.floor(total / 60), m = total % 60;
    return h + " h" + (m ? " " + m + " min" : "");
  }

  function currentPlan() {
    var items = [];
    selects.forEach(function (sel) {
      var opt = sel.options[sel.selectedIndex];
      if (!sel.value || !opt) return;
      items.push({
        slug: sel.value,
        label: sel.getAttribute("data-label"),
        name: opt.textContent.replace(/ — \d+ min$/, ""),
        minutes: parseInt(opt.getAttribute("data-minutes"), 10) || 0
      });
    });
    return items;
  }

  function render() {
    var items = currentPlan();
    out.innerHTML = "";
    if (!items.length) {
      var p = document.createElement("p");
      p.className = "lede";
      p.textContent = "Pick at least one design above and your plan — with its true total drawing time — appears here.";
      out.appendChild(p);
      return;
    }
    var total = 0;
    var list = document.createElement("div");
    list.className = "plan-list";
    items.forEach(function (it) {
      total += it.minutes;
      var row = document.createElement("div");
      row.className = "plan-item";
      var img = document.createElement("img");
      img.src = "/assets/img/" + it.slug + ".jpg";
      img.alt = it.name + " mehndi design — illustration";
      img.loading = "lazy";
      img.width = 120; img.height = 160;
      var txt = document.createElement("div");
      var lab = document.createElement("p");
      lab.className = "plan-label";
      lab.textContent = it.label;
      var link = document.createElement("a");
      link.href = "/designs/" + it.slug + "/";
      link.textContent = it.name;
      var name = document.createElement("p");
      name.className = "plan-name";
      name.appendChild(link);
      var mins = document.createElement("p");
      mins.className = "plan-mins";
      mins.textContent = "About " + it.minutes + " minutes of drawing";
      txt.appendChild(lab);
      txt.appendChild(name);
      txt.appendChild(mins);
      row.appendChild(img);
      row.appendChild(txt);
      list.appendChild(row);
    });
    var totalP = document.createElement("p");
    totalP.className = "plan-total";
    totalP.textContent = "Your set: " + items.length + " design" + (items.length === 1 ? "" : "s") +
      " · total drawing time about " + fmt(total) + " (" + total + " minutes).";
    out.appendChild(list);
    out.appendChild(totalP);
  }

  selects.forEach(function (sel) { sel.addEventListener("change", render); });
  render();

  var printBtn = document.getElementById("plan-print");
  if (printBtn) {
    printBtn.addEventListener("click", function () {
      document.body.classList.add("plan-print");
      window.print();
    });
    window.addEventListener("afterprint", function () {
      document.body.classList.remove("plan-print");
    });
  }
  var saveBtn = document.getElementById("plan-save");
  if (saveBtn) {
    saveBtn.addEventListener("click", function () {
      var slugs = currentPlan().map(function (it) { return it.slug; });
      if (slugs.length && window.MehndiCollection) {
        window.MehndiCollection.add(slugs);
        var note = document.getElementById("plan-saved-note");
        if (note) note.hidden = false;
      }
    });
  }
})();
