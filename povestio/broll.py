"""Fundaluri reale pentru scene (cerut de Mădălin pe 29.11):
- `video`: un cadru video Pexels (licență Pexels: folosire comercială gratuită), descărcat după ID, decupat 9:16;
- `imagine`: o porțiune dintr-o poză a produsului de pe site, pusă pe un fundal estompat din aceeași poză.
Rulează în GitHub Actions (rețeaua sesiunii Claude nu ajunge la Pexels/Shopify)."""
from __future__ import annotations

import hashlib
import subprocess
import urllib.request
from pathlib import Path

from PIL import Image, ImageFilter

W, H = 1080, 1920
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"}


def _descarca(url, dest):
    if not dest.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
            dest.write_bytes(r.read())
    return dest


def cadre_video(v, cache, durata, fps=30, ffmpeg="ffmpeg"):
    """v = {"pexels": id, "x": 0.5, "y": 0.5, "start": 0} sau {"fisier": cale_mp4, ...}.
    Întoarce lista de cadre JPG 1080x1920."""
    cache = Path(cache); cache.mkdir(parents=True, exist_ok=True)
    if v.get("fisier"):
        src = Path(v["fisier"]); pid = hashlib.sha1(str(src).encode()).hexdigest()[:10]
    else:
        pid = int(v["pexels"])
        src = _descarca(f"https://www.pexels.com/download/video/{pid}/", cache / f"pexels_{pid}.mp4")
    x, y, st = float(v.get("x", 0.5)), float(v.get("y", 0.5)), float(v.get("start", 0))
    cheie = hashlib.sha1(f"{pid}|{x}|{y}|{st}|{durata:.2f}|{fps}".encode()).hexdigest()[:12]
    d = cache / f"pexels_{pid}_{cheie}"
    if not d.exists() or not any(d.iterdir()):
        d.mkdir(exist_ok=True)
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H}:(iw-{W})*{x}:(ih-{H})*{y},fps={fps}")
        # dacă clipul e mai scurt decât scena, îl rulăm în buclă
        subprocess.run([ffmpeg, "-nostdin", "-loglevel", "error", "-y", "-stream_loop", "-1", "-ss", str(st),
                        "-i", str(src), "-t", f"{durata:.2f}", "-an", "-vf", vf, "-q:v", "3",
                        str(d / "%05d.jpg")], check=True)
    return sorted(d.glob("*.jpg"))


def imagine_produs(im_cfg, cache):
    """im_cfg = {"url": ..., "zona": [x0,y0,x1,y1]} -> cale PNG 1080x1920: porțiunea, lată pe tot cadrul,
    peste aceeași poză mărită și estompată."""
    cache = Path(cache); cache.mkdir(parents=True, exist_ok=True)
    url, zona = im_cfg["url"], im_cfg.get("zona", [0, 0, 1, 1])
    out = cache / ("prod_" + hashlib.sha1(f"{url}|{zona}".encode()).hexdigest()[:14] + ".png")
    if out.exists():
        return out
    u = url if "width=" in url else url + ("&" if "?" in url else "?") + "width=1600"
    src = _descarca(u, cache / ("img_" + hashlib.sha1(u.encode()).hexdigest()[:14]))
    im = Image.open(src).convert("RGB")
    w0, h0 = im.size
    z = im.crop((int(zona[0] * w0), int(zona[1] * h0), int(zona[2] * w0), int(zona[3] * h0)))
    k = max(W / im.width, H / im.height)
    fond = im.resize((int(im.width * k) + 1, int(im.height * k) + 1)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(40))
    fond = Image.blend(fond, Image.new("RGB", (W, H), (250, 244, 236)), 0.35)
    k2 = min(W / z.width, (H * 0.62) / z.height)
    z = z.resize((int(z.width * k2), int(z.height * k2)), Image.LANCZOS)
    fond.paste(z, ((W - z.width) // 2, int(H * 0.56 - z.height / 2)))
    fond.save(out)
    return out


def imagine_intreaga(im_cfg, cache, latime=720, y=670, fond=(254, 250, 242), cx=495, inaltime_max=700):
    """Poza de pe site, ÎNTREAGĂ, exact cum e expusă acolo (fără decupare, zoom sau estompare; doar micșorată
    proporțional), pe fond crem simplu. Cerut de Mădălin pe 29.11."""
    cache = Path(cache); cache.mkdir(parents=True, exist_ok=True)
    url = im_cfg["url"]
    out = cache / ("intreaga_" + hashlib.sha1(f"{url}|{latime}|{y}|{cx}|{inaltime_max}".encode()).hexdigest()[:14] + ".png")
    if out.exists():
        return out
    u = url if "width=" in url else url + ("&" if "?" in url else "?") + "width=1600"
    src = _descarca(u, cache / ("img_" + hashlib.sha1(u.encode()).hexdigest()[:14]))
    im = Image.open(src).convert("RGB")
    # zona sigură (30.11): poza stă în x 135–855, y 670–1370 (sub titlu, deasupra subtitrării)
    k = min(latime / im.width, inaltime_max / im.height)
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    c = Image.new("RGB", (W, H), fond)
    c.paste(im, (cx - im.width // 2, y))
    c.save(out)
    return out
