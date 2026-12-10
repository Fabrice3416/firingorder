// Send each visitor to the language of their browser (French or English).
(function () {
  var langs = navigator.languages || [navigator.language || "en"];
  var fr = false;
  for (var i = 0; i < langs.length; i++) if (/^fr\b/i.test(langs[i])) { fr = true; break; }
  location.replace(fr ? "fr/" : "en/");
})();
