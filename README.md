# Firing Order

An interactive atlas of famous car engines: exploded views, a live synthesized engine sound per source, and a lab to change the engine and hear the difference.

- `index.html`: sends each visitor to `fr/` or `en/` based on the browser language
- `fr/` and `en/`: the same three pages in French and English
  - home page and engine catalogue (`index.html`)
  - Toyota 2JZ-GTE: exploded view, live sound, lab (`2jz-gte.html`)
  - every engine part explained for beginners, with its sound healthy and failing (`fr/pieces.html`, `en/parts.html`)
- `assets/iso.js`: flat isometric engine drawings (SVG, no libraries)
- `assets/engine-audio.js`: engine sound synthesized with the Web Audio API (no audio files), including simulated faults

Static site: no build step and no server code. Open `index.html`, or upload the folder to any web host.

Status: mockup v0.1, in French and English. Spec figures still to be checked.
