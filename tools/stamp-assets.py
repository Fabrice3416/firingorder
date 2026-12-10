#!/usr/bin/env python3
"""Add a content fingerprint to every script and stylesheet URL (cache busting).

Run before each commit:  python3 tools/stamp-assets.py
assets/x.js becomes assets/x.js?v=<8 hex chars of its SHA-256>. When a file changes its URL changes,
so browsers fetch the new version at once, and the files can be cached for a long time.
"""
import hashlib, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]

# 1. Scripts that load other scripts: engine-audio.js loads the audio worklet.
audio = ASSETS / "engine-audio.js"
text = audio.read_text()
text = re.sub(r'"engine-worklet\.js(\?v=[0-9a-f]+)?"', f'"engine-worklet.js?v={fingerprint(ASSETS / "engine-worklet.js")}"', text)
audio.write_text(text)

# 2. Every page: stamp each local .js / .css URL with the file's current fingerprint.
pattern = re.compile(r'((?:\.\./|/)?assets/([\w.-]+\.(?:js|css)))(\?v=[0-9a-f]+)?"')
changed = 0
for page in [*ROOT.glob("*.html"), *ROOT.glob("fr/*.html"), *ROOT.glob("en/*.html")]:
    html = page.read_text()
    new = pattern.sub(lambda m: f'{m.group(1)}?v={fingerprint(ASSETS / m.group(2))}"', html)
    if new != html:
        page.write_text(new); changed += 1
print(f"stamped {changed} page(s)")
