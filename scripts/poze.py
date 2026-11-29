"""Face o plansa cu toate pozele unui produs (pentru alegerea pozei curate)."""
import json, sys, urllib.request, io
from pathlib import Path
from PIL import Image, ImageDraw
import os
cat = json.load(open(f"catalog/{os.environ.get('POVESTIO_BRAND', 'atentales')}.json"))
for h in Path("catalog/poze_cerere.txt").read_text().split():
    p = next(x for x in cat["produse"] if x["handle"] == h)
    ims = []
    for u in p["imagini"]:
        r = urllib.request.urlopen(urllib.request.Request(u + "&width=400", headers={"User-Agent": "Mozilla/5.0"}), timeout=30)
        ims.append(Image.open(io.BytesIO(r.read())).convert("RGB"))
    c = Image.new("RGB", (410 * len(ims), 440), "white"); d = ImageDraw.Draw(c)
    for i, im in enumerate(ims):
        im.thumbnail((400, 400)); c.paste(im, (i * 410, 40)); d.text((i * 410 + 10, 10), str(i), fill="red")
    Path("catalog/poze").mkdir(exist_ok=True); c.save(f"catalog/poze/{h}.jpg", quality=80)

# Poza principală (index 0) la rezoluție mare, pentru cardul CTA
for h in Path("catalog/poze_cerere.txt").read_text().split():
    p = next(x for x in cat["produse"] if x["handle"] == h)
    u = p["imagini"][0]
    r = urllib.request.urlopen(urllib.request.Request(u + ("&" if "?" in u else "?") + "width=1400", headers={"User-Agent": "Mozilla/5.0"}), timeout=30)
    Path("catalog/poze/mari").mkdir(parents=True, exist_ok=True)
    Image.open(io.BytesIO(r.read())).convert("RGB").save(f"catalog/poze/mari/{h}_0.jpg", quality=92)
