# -*- coding: utf-8 -*-
"""Compress selected screenshots + logo into base64 data URIs -> assets.json"""
import base64, io, json, os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SPECS = {
    "logo":      ("logo.png",                                   320,  "PNG"),
    "overview":  ("docs/screenshots/v0.3/01-overview.png",      1100, "JPEG"),
    "publish":   ("docs/screenshots/v0.17.0/publish-desktop.png",1100,"JPEG"),
    "source":    ("docs/screenshots/v0.16.0/02-source-analysis.png",1100,"JPEG"),
    "keywords":  ("docs/screenshots/v0.17.3/keywords-batch.png",1100, "JPEG"),
    "report":    ("docs/screenshots/v0.3/09-geo-report.png",    1100, "JPEG", 0.55),
    "board":     ("docs/screenshots/v0.3/12-data-board.png",    1100, "JPEG"),
    "mobile":    ("docs/screenshots/v0.17.0/publish-mobile.png", 420, "JPEG"),
}

out = {}
for key, spec in SPECS.items():
    rel, width, fmt = spec[0], spec[1], spec[2]
    crop_ratio = spec[3] if len(spec) > 3 else None
    path = os.path.join(ROOT, rel)
    im = Image.open(path)
    if im.width > width:
        h = round(im.height * width / im.width)
        im = im.resize((width, h), Image.LANCZOS)
    if crop_ratio:
        im = im.crop((0, 0, im.width, round(im.height * crop_ratio)))
    buf = io.BytesIO()
    if fmt == "PNG":
        im.save(buf, "PNG", optimize=True)
        mime = "image/png"
    else:
        im.convert("RGB").save(buf, "JPEG", quality=82, optimize=True, progressive=True)
        mime = "image/jpeg"
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    out[key] = "data:%s;base64,%s" % (mime, b64)
    print(key, im.size, len(b64)//1024, "KB")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets.json"), "w", encoding="utf-8") as f:
    json.dump(out, f)
total = sum(len(v) for v in out.values())
print("total", total//1024, "KB")
