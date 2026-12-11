// Firing Order — home page: assembled engine drawing and the animated firing-order strip.
(function () {
  const en = document.documentElement.lang === "en";
  FiringOrderIso.renderEngine(document.getElementById("hero-engine"), {
    scale: 7, exploded: false, fit: "assembled",
    label: en ? "Drawing of a twin-turbo inline-six engine" : "Dessin d'un moteur 6 cylindres en ligne biturbo",
  });
  const cells = document.querySelectorAll("#order span");
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  let i = 0;
  setInterval(() => { cells.forEach(c => c.classList.remove("on")); cells[i % cells.length].classList.add("on"); i++; }, 420);
})();

// Catalogue filter: all / turbo / naturally aspirated. Hidden without JavaScript.
(function () {
  const bar = document.querySelector(".cat-filter");
  if (!bar) return;
  bar.hidden = false;
  const none = document.querySelector(".cat-none");
  bar.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    bar.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", x === b ? "true" : "false"));
    const f = b.dataset.f; let shown = 0;
    document.querySelectorAll(".cat-group").forEach(g => {
      let n = 0;
      g.querySelectorAll(".fiche").forEach(c => { const on = f === "all" || c.dataset.induction === f; c.hidden = !on; if (on) n++; });
      g.hidden = n === 0; shown += n;
    });
    if (none) none.hidden = shown > 0;
  });
})();
