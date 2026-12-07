/* Mehndi Studio — ad loader (fleet standard).
   Adsterra wiring is OWED: site not yet registered (chain step pending
   owner Chrome session). Slots ship EMPTY on purpose — the loader removes
   any slot with no code, so no blank box ever shows. When the Adsterra
   keys are issued, fill ADS_CONFIG.slots (page-top = 728x90,
   page-bottom = 300x250 + Native) exactly like the other fleet sites.
   NO popunder, NO social bar (fleet rule). */
window.ADS_CONFIG = {
  slots: {
    "page-top": "",
    "page-bottom": ""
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
