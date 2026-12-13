# Firing Order

An interactive atlas of famous car engines: exploded views, a live synthesized engine sound per source, and a lab to change the engine and hear the difference.

- `index.html`: sends each visitor to `fr/` or `en/` based on the browser language
- `fr/` and `en/`: the same three pages in French and English
  - home page and engine catalogue (`index.html`)
  - Toyota 2JZ-GTE, Nissan RB26DETT, Mazda 13B-REW (rotary), GM LS3 (pushrod V8), Subaru EJ20 (boxer) and Honda B18C (VTEC): 3D view, live sound, lab (`2jz-gte.html`, `rb26dett.html`, `13b-rew.html`, `ls3.html`, `ej20.html`, `b18c.html`)
  - every engine part explained for beginners, with its sound healthy and failing (`fr/pieces.html`, `en/parts.html`)
- `assets/iso.js`: piston engine model and flat isometric drawing (SVG); `assets/model-rotary.js`: Wankel rotary model; `assets/model-boxer.js`: flat-four boxer model
- `assets/engine3d.js`: real 3D view (Canvas 2D, no libraries); `assets/page-engine.js`: engine page logic, one profile per engine
- `assets/engine-audio.js` and `assets/engine-worklet.js`: engine sound synthesized with the Web Audio API (no audio files), including simulated faults
- `assets/consent.js`, `assets/config.js`: consent banner and public settings
- `api/suggest.php`: "suggest an engine" form endpoint (PHP)

Static site: no build step and no server code. Open `index.html`, or upload the folder to any web host.

Status: mockup v0.1, in French and English. Spec figures still to be checked.

## Every change

Run `python3 tools/stamp-assets.py` before committing. It adds a content fingerprint to each script and stylesheet URL, so visitors get the new files at once despite the long browser cache.

## Adding an engine

1. Add the engine to `tools/engines.json`: its slug (page file name), catalogue number, maker, name, family (`inline`, `v`, `flat`, `rotary`, or a new family added to `categories`), induction (`turbo` or `na`), the card drawing and the FR/EN spec lines.
2. Write `tools/content/<slug>.py` (see `mezger.py`), run `python3 tools/new-engine.py <slug>` to create both pages and the sitemap entries, and add a profile in `assets/page-engine.js`.
3. Run `python3 tools/build-nav.py`. It rebuilds the grouped catalogue on both home pages and the "switch engine" bar and previous/next links on every engine page.
4. Check with `node tools/check-3d.mjs` (3D drawing) and `node tools/test-page.mjs <slug>` (pages in Chrome), then run `python3 tools/stamp-assets.py` before committing.

## Before going live

1. Upload the folder to the subdomain on Hostinger (e.g. `firingorder.dev-dynamics.org`) and turn on the free SSL certificate.
   If the subdomain is different, replace `https://firingorder.dev-dynamics.org` in the HTML pages, `sitemap.xml` and `robots.txt`.
2. Copy `api/config.example.php` to `api/config.php` on the server and fill it in. Never commit `config.php`.
3. Fill in the parts marked "à compléter" / "to be completed" in the privacy and legal pages.
4. To measure the audience, set `analytics` in `assets/config.js` and add the tool's host to the CSP in `.htaccess`.

## Launch checklist

Legal and security: privacy policy, legal notice and terms, no secrets in the front end (form settings in a server-side file outside git), HTTPS forced with security headers and a strict Content-Security-Policy, consent banner gating audience measurement.
SEO and sharing: titles and descriptions, canonical and hreflang links, Open Graph images (`assets/og-fr.png`, `assets/og-en.png`), favicon set, `sitemap.xml` and `robots.txt`, text alternatives on drawings.
Speed and mobile: optimized images, compression and caching in `.htaccess`, WCAG AA contrast, mobile navigation, custom `404.html`.
Quality and conversion: internal links checked, form validated in the browser and on the server, anti-spam (honeypot, minimum fill time, rate limit), audience measurement hook, clear call to action on every page.
