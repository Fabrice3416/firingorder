// Firing Order — consent banner. Audience measurement runs only after the visitor accepts.
// The choice is kept 6 months in localStorage (no cookie is set by this banner itself).
(function () {
  const KEY = "fo-consent", MAX_AGE = 1000 * 60 * 60 * 24 * 182;
  const en = document.documentElement.lang === "en";
  const T = en ? {
    title: "Audience measurement",
    text: "We would like to count visits to improve the site. No advertising, no resale of data. You can change your mind at any time with the “Cookies” link at the bottom of each page.",
    accept: "Accept", refuse: "Refuse", more: "Privacy policy", href: "privacy.html",
  } : {
    title: "Mesure d'audience",
    text: "Nous aimerions compter les visites pour améliorer le site. Pas de publicité, pas de revente de données. Vous pouvez changer d'avis à tout moment avec le lien « Cookies » en bas de chaque page.",
    accept: "Accepter", refuse: "Refuser", more: "Politique de confidentialité", href: "confidentialite.html",
  };

  const read = () => {
    try {
      const c = JSON.parse(localStorage.getItem(KEY));
      return c && Date.now() - c.at < MAX_AGE ? c : null;
    } catch { return null; }
  };
  const save = analytics => { try { localStorage.setItem(KEY, JSON.stringify({ analytics, at: Date.now() })); } catch {} };

  function loadAnalytics() {
    const a = (window.FO_CONFIG || {}).analytics || {};
    if (!a.src || document.querySelector("script[data-fo-analytics]")) return;
    const s = document.createElement("script");
    s.src = a.src; s.defer = true; s.dataset.foAnalytics = "";
    for (const k in a.attrs || {}) s.setAttribute(k, a.attrs[k]);
    document.head.appendChild(s);
  }

  function show() {
    if (document.querySelector(".consent")) return;
    const box = document.createElement("section");
    box.className = "consent"; box.setAttribute("role", "dialog"); box.setAttribute("aria-labelledby", "consent-title");
    box.innerHTML = `<div><h2 id="consent-title">${T.title}</h2><p>${T.text} <a href="${T.href}">${T.more}</a></p></div>
      <div class="consent-actions"><button type="button" class="btn ghost" data-c="0">${T.refuse}</button><button type="button" class="btn" data-c="1">${T.accept}</button></div>`;
    box.querySelectorAll("button").forEach(b => b.onclick = () => {
      const yes = b.dataset.c === "1"; save(yes); box.remove();
      if (yes) loadAnalytics();
    });
    document.body.appendChild(box);
    box.querySelector("button").focus({ preventScroll: true });
  }

  const c = read();
  if (!c) show(); else if (c.analytics) loadAnalytics();
  document.addEventListener("click", e => {
    const t = e.target.closest("[data-consent-open]");
    if (t) { e.preventDefault(); show(); }
  });
})();
