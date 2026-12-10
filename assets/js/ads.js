/* Mehndi Studio — ad loader (fleet standard).
   Adsterra website 6268057 (registered 10 Dec 2026, Approved) — slots are
   filled with the site's own keys: page-top = 728x90 (every page),
   page-bottom = 300x250 + Native (every page), gallery-mid = 300x250
   (in-flow inside the homepage gallery grid and inside collection-page
   grids — bridal, Eid), after-steps = 300x250 (design pages, in the
   content column right after the step-by-step guide). The loader removes
   any slot with no code, so no blank box ever shows.
   NO popunder, NO social bar (fleet rule). Smartlink (placement 32774668)
   is wired the fleet way: a clearly labelled "Sponsored" link in the
   footer — see build.py's SMARTLINK constant. The site's genuine
   downloads (printable design sheets, Mandala Maker PNG) stay clean. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'a4e7f8f227c35d01d20964f3cf3e68e1','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/a4e7f8f227c35d01d20964f3cf3e68e1/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'82bf1ec4487f69b23e53ec42cf6367c8','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/82bf1ec4487f69b23e53ec42cf6367c8/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/32eb8e6af04475317558799178da9b23/invoke.js\"></script><div id=\"container-32eb8e6af04475317558799178da9b23\"></div>",
    "gallery-mid": "<script>atOptions={'key':'82bf1ec4487f69b23e53ec42cf6367c8','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/82bf1ec4487f69b23e53ec42cf6367c8/invoke.js\"></script>",
    "after-steps": "<script>atOptions={'key':'82bf1ec4487f69b23e53ec42cf6367c8','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/82bf1ec4487f69b23e53ec42cf6367c8/invoke.js\"></script>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
