// Firing Order — public site settings. Nothing secret belongs here: this file is sent to every visitor.
window.FO_CONFIG = {
  // Audience measurement, loaded only after the visitor accepts it in the cookie banner.
  // Leave src empty to disable. Example for a privacy-friendly tool:
  //   analytics: { src: "https://plausible.io/js/script.js", attrs: { "data-domain": "firingorder.dev-dynamics.org" } }
  // Remember to allow that host in the Content-Security-Policy of .htaccess.
  analytics: {
    src: "https://cloud.umami.is/script.js",
    attrs: {
      "data-website-id": "b63ad473-75d6-4c3d-943d-46e3fb119ea3", // public site id, not a secret
      "data-domains": "firingorder.dev-dynamics.org",            // count visits on the live site only
    },
  },
  // Endpoint of the "suggest an engine" form (PHP, on the same host).
  suggestEndpoint: "/api/suggest.php",
};
