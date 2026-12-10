# -*- coding: utf-8 -*-
"""Inject base64 assets into template.html -> saker-geo-workbench.html"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "template.html"), encoding="utf-8") as f:
    html = f.read()
with open(os.path.join(HERE, "assets.json"), encoding="utf-8") as f:
    assets = json.load(f)

for key, uri in assets.items():
    html = html.replace("{{IMG:%s}}" % key, uri)

left = [t for t in html.split("{{IMG:")[1:]]
if left:
    raise SystemExit("unresolved tokens: %d" % len(left))

out = os.path.join(HERE, "saker-geo-workbench.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print("written:", out, os.path.getsize(out) // 1024, "KB")
