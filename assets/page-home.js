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
