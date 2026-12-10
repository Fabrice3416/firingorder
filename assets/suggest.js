// Firing Order — "suggest the next engine" form: validation in the browser, then a POST to the PHP endpoint.
(function () {
  const form = document.getElementById("suggest");
  if (!form) return;
  const en = document.documentElement.lang === "en";
  const T = en ? {
    engine: "Name an engine (2 to 80 characters).", email: "This email address doesn't look valid.", message: "1,000 characters at most.",
    sending: "Sending…", ok: "Thanks! Your suggestion has been sent.", too_fast: "That was very quick: please check the form and send it again.",
    rate: "Too many suggestions from your connection. Try again in an hour.", fail: "Sending failed. Please try again later.",
  } : {
    engine: "Indiquez un moteur (2 à 80 caractères).", email: "Cette adresse e-mail ne semble pas valide.", message: "1 000 caractères au maximum.",
    sending: "Envoi…", ok: "Merci ! Votre suggestion a bien été envoyée.", too_fast: "C'était très rapide : vérifiez le formulaire et renvoyez-le.",
    rate: "Trop de suggestions depuis votre connexion. Réessayez dans une heure.", fail: "L'envoi a échoué. Réessayez plus tard.",
  };
  const status = form.querySelector(".form-status"), button = form.querySelector("button[type=submit]");
  form.elements.t.value = Date.now();

  const check = () => {
    let ok = true;
    const set = (el, msg) => {
      const err = form.querySelector(`[data-err="${el.name}"]`);
      el.setAttribute("aria-invalid", msg ? "true" : "false"); err.textContent = msg || "";
      if (msg && ok) { el.focus(); ok = false; }
    };
    const e = form.elements;
    const v = e.engine.value.trim();
    set(e.engine, v.length < 2 || v.length > 80 ? T.engine : "");
    set(e.email, e.email.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e.email.value.trim()) ? T.email : "");
    set(e.message, e.message.value.length > 1000 ? T.message : "");
    return ok;
  };
  form.querySelectorAll("input, textarea").forEach(el => el.addEventListener("blur", () => { if (el.getAttribute("aria-invalid") === "true") check(); }));

  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    if (!check()) return;
    button.disabled = true; status.textContent = T.sending; status.dataset.state = "";
    try {
      const res = await fetch((window.FO_CONFIG || {}).suggestEndpoint || "/api/suggest.php", { method: "POST", body: new FormData(form) });
      const data = await res.json().catch(() => ({}));
      if (res.ok && data.ok) {
        status.textContent = T.ok; status.dataset.state = "ok"; form.reset(); form.elements.t.value = Date.now();
      } else {
        status.textContent = T[data.error] || T.fail; status.dataset.state = "err";
      }
    } catch { status.textContent = T.fail; status.dataset.state = "err"; }
    button.disabled = false;
  });
})();
