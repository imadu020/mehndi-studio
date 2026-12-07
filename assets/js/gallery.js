/* Mehndi Studio — gallery filters (client-side only). */
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll(".card[data-difficulty]"));
  if (!cards.length) return;
  var sel = {
    difficulty: document.getElementById("f-difficulty"),
    occasion: document.getElementById("f-occasion"),
    style: document.getElementById("f-style"),
    placement: document.getElementById("f-placement"),
    time: document.getElementById("f-time")
  };
  var count = document.getElementById("result-count");
  var empty = document.getElementById("no-results");
  function apply() {
    var shown = 0;
    cards.forEach(function (c) {
      var ok = true;
      if (sel.difficulty.value && c.dataset.difficulty !== sel.difficulty.value) ok = false;
      if (sel.occasion.value && c.dataset.occasions.split(" ").indexOf(sel.occasion.value) === -1 &&
          c.dataset.occasions.indexOf(sel.occasion.value) === -1) ok = false;
      if (sel.style.value && c.dataset.style !== sel.style.value) ok = false;
      if (sel.placement.value && c.dataset.placement !== sel.placement.value) ok = false;
      if (sel.time.value && c.dataset.time !== sel.time.value) ok = false;
      c.style.display = ok ? "" : "none";
      if (ok) shown++;
    });
    if (count) count.textContent = "Showing " + shown + " of " + cards.length + " designs";
    if (empty) empty.hidden = shown !== 0;
  }
  Object.keys(sel).forEach(function (k) {
    if (sel[k]) sel[k].addEventListener("change", apply);
  });
  apply();
})();
