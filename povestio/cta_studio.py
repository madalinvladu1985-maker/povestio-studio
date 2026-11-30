"""Finalul „studio” (aprobat de Mădălin pe 29.11.2026): poza principală de pe site pe fond crem luminos,
fără card, cu intrare din neclar, dungă de lumină și apropiere lentă; text puțin, cu litere serif;
buton închis „Găsește-l pe AtentAles.ro”. Se leagă lin de încheierea cu logo (același fond crem)."""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

RAD = Path(__file__).resolve().parent.parent
W, H = 1080, 1920
CREM = (255, 250, 242); INK = (24, 28, 40); TEAL = (23, 110, 104); GRI = (110, 112, 120)
PS = 640          # latura maximă a pozei produsului (zona sigură 30.11)
Y_PRODUS = 930    # centrul pozei
CX = 495          # centrul elementelor de jos (zona sigură: x 120–870 sub y=680)


def _f(nume, px):
    return ImageFont.truetype(str(RAD / "fonts" / nume), int(px))


def _ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3


def _easeio(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def _potriveste(nume, px, text, lat_max):
    f = _f(nume, px)
    while f.getlength(text) > lat_max and px > 30:
        px -= 2; f = _f(nume, px)
    return f


def _strat(fn):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(im))
    b = im.getbbox()
    return (im.crop(b), b[0], b[1]) if b else None


def _fundal():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / 700) ** 2 + ((yy - 900) / 900) ** 2)
    lum = np.clip(1 - r, 0, 1) ** 1.5
    bg = np.array(CREM, np.float32)[None, None, :] * (1 - lum[..., None]) + 255.0 * lum[..., None]
    vig = np.clip(np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 1.4 - 0.35, 0, 1)[..., None]
    bg = bg * (1 - 0.08 * vig)
    return Image.fromarray(bg.astype(np.uint8)).convert("RGB")


def construieste(sc, poza_cale):
    """Pregătește straturile statice. sc: scena CTA (ecran, studio{eticheta, fapte, buton})."""
    st = sc.get("studio", {})
    P = Image.open(poza_cale).convert("RGB")
    k = PS / max(P.size); P = P.resize((int(P.width * k), int(P.height * k)), Image.LANCZOS)
    rand = [r.replace("*", "").strip() for r in sc.get("ecran", "").split("\n") if r.strip()][:2]
    eticheta = st.get("eticheta", "PRODUSUL DIN CLIP").upper()
    fapte = "   ·   ".join(st.get("fapte", [])[:3])
    buton = st.get("buton", "Găsește-l pe AtentAles.ro")
    fCap = _f("Inter-SemiBold.otf", 30)

    def cap(d):
        tr = 8; w = sum(fCap.getlength(c) for c in eticheta) + tr * (len(eticheta) - 1); x = W / 2 - w / 2
        for c in eticheta:
            d.text((x, 300), c, font=fCap, fill=TEAL); x += fCap.getlength(c) + tr
        d.rectangle([W / 2 - 40, 355, W / 2 + 40, 358], fill=TEAL)
    L = {"fundal": _fundal(), "poza": P, "cap": _strat(cap), "titlu": []}
    for i, r in enumerate(rand):
        nume = "CrimsonText-SemiBold.ttf" if i == 0 else "CrimsonText-Italic.ttf"
        f = _potriveste(nume, 92, r, 820)
        L["titlu"].append(_strat(lambda d, r=r, f=f, i=i: d.text((W / 2, 385 + i * 100), r, font=f,
                                                                    fill=INK if i == 0 else TEAL, anchor="ma")))
    yjos = Y_PRODUS + P.height / 2
    L["umbra_y"] = yjos
    if fapte:
        f = _potriveste("Inter-Medium.otf", 34, fapte, 720)
        L["fapte"] = _strat(lambda d: d.text((CX, yjos + 30), fapte, font=f, fill=GRI, anchor="ma"))
    fB = _potriveste("Inter-SemiBold.otf", 44, buton, 620)

    def btn(d):
        w = fB.getlength(buton) + 110; y0 = min(yjos + 95, 1500)
        d.rounded_rectangle([CX - w / 2, y0, CX + w / 2, y0 + 100], 50, fill=INK)
        d.text((CX, y0 + 50), buton, font=fB, fill=(255, 255, 255), anchor="mm")
    L["buton"] = _strat(btn)
    um = Image.new("L", (W, H), 0)
    ImageDraw.Draw(um).ellipse([CX - P.width * 0.44, yjos - 55, CX + P.width * 0.44, yjos + 5], fill=80)
    L["umbra"] = um.filter(ImageFilter.GaussianBlur(40))
    return L


def _pune(fr, st, a, dy=0):
    if not st or a <= 0.01:
        return
    im, x, y = st
    if a < 1:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    fr.alpha_composite(im, (int(x), int(y + dy)))


def deseneaza(L, lt, D):
    c = L["fundal"].copy()
    a = _easeio((lt - 0.15) / 0.9)
    sc = 1.06 - 0.06 * a + 0.025 * max(0.0, lt - 1.05) / max(D - 1.05, 1.0)
    P = L["poza"]
    p = P.resize((max(1, int(P.width * sc)), max(1, int(P.height * sc))), Image.BILINEAR)
    if (1 - a) * 12 > 0.3:
        p = p.filter(ImageFilter.GaussianBlur((1 - a) * 12))
    sw = (lt - 1.3) / 0.9
    if 0 < sw < 1:  # dunga de lumină
        m = Image.new("L", p.size, 0); x0 = -300 + sw * (p.width + 600)
        ImageDraw.Draw(m).polygon([(x0, 0), (x0 + 120, 0), (x0 - 180, p.height), (x0 - 300, p.height)], fill=70)
        p = Image.composite(Image.new("RGB", p.size, (255, 255, 255)), p, m.filter(ImageFilter.GaussianBlur(30)))
    x = int(CX - p.width / 2); y = int(Y_PRODUS - p.height / 2)
    x0, y0 = max(x, 0), max(y, 0)
    p = p.crop((x0 - x, y0 - y, x0 - x + min(p.width, W - x0), y0 - y + min(p.height, H - y0)))
    sub = c.crop((x0, y0, x0 + p.width, y0 + p.height))
    mix = Image.blend(sub, ImageChops.multiply(sub, p), a)
    c = c.convert("RGBA")
    sh = Image.new("RGBA", (W, H), (60, 50, 40, 0)); sh.putalpha(L["umbra"].point(lambda v: int(v * a)))
    c.alpha_composite(sh)
    c.paste(mix, (x0, y0))
    for st, t0 in [(L["cap"], 0.0)] + [(s, 0.2 + 0.18 * i) for i, s in enumerate(L["titlu"])] + \
                  [(L.get("fapte"), 1.25), (L["buton"], 1.6)]:
        e = _ease((lt - t0) / 0.6)
        _pune(c, st, e, int((1 - e) * 26))
    return c
