/* Mehndi Studio — ad loader (fleet standard, 20 Dec 2026).
   Exactly ONE Native slot per content page, placed near the gallery /
   content / result in build.py (never buried at page bottom). Existing
   Native key only (Adsterra website 6268057); the old 728x90 and 300x250
   banner slots were removed 20 Dec. NO popunder, NO social bar.
   The "Advertisement" label is added ONLY when the Native container
   actually fills; an unfilled slot is removed (collapsed, no blank box).
   Smartlink stays a clearly labelled "Sponsored" footer link (build.py). */
(function () {
  var NATIVE_KEY = "32eb8e6af04475317558799178da9b23";
  function run() {
    var slots = document.querySelectorAll(".ad-slot[data-slot]");
    slots.forEach(function (slot, i) {
      if (i > 0) { slot.remove(); return; } /* exactly one per page */
      var container = document.createElement("div");
      container.id = "container-" + NATIVE_KEY;
      slot.appendChild(container);
      var script = document.createElement("script");
      script.async = true;
      script.setAttribute("data-cfasync", "false");
      script.src = "https://bauval.org/21/" + NATIVE_KEY + "/invoke.js";
      slot.appendChild(script);
      var done = false;
      function filled() {
        return container.childElementCount > 0 ||
               container.textContent.trim().length > 0;
      }
      function finish(ok) {
        if (done) return;
        done = true;
        observer.disconnect();
        if (!ok) { slot.remove(); return; } /* collapse unfilled */
        var label = document.createElement("div");
        label.className = "ad-label";
        label.textContent = "Advertisement";
        slot.insertBefore(label, container);
        slot.classList.add("filled");
      }
      var observer = new MutationObserver(function () {
        if (filled()) finish(true);
      });
      observer.observe(container, { childList: true, subtree: true });
      var checks = 0;
      var timer = setInterval(function () {
        if (filled()) { clearInterval(timer); finish(true); }
        else if (++checks >= 24) { clearInterval(timer); finish(false); }
      }, 500); /* give up after ~12s: collapse, no label, no blank box */
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
