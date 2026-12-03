"""Povestio v5 — „produsul întâi” (aprobat de Mădălin pe 03.12).

Clip scurt (15–25 s), fără ilustrații: produsul se vede din primul cadru, pe pozele de pe site, ÎNTREGI
(fără decupare; doar o mișcare lentă a pozei întregi). Fiecare scenă = o poză + un titlu mare (hook / fapt
din fișă) + subtitrare; contor „01 / 04” și bară de progres sus; final cu produsul, 3 fapte și butonul CTA.
Zona sigură din 30.11 se respectă: x 120–960, y 280–1630; sub y=680 marginea dreaptă e x=870.

Spec (versiune_motor 5):
  scene: [{tip: hook|fapt|cta, voce, subtitlu?, ecran: "rând 1\n*rând accent*", fond: deschis|inchis,
           imagine: {url}, cercuri: [[fx, fy, rx, ry]] (fracții din poză), eticheta: "2 capete de bucle"}]
  ultima scenă (cta): studio: {fapte: [...], buton: "Alege-l pe AtentAles.ro"}
"""
from __future__ import annotations

import math
import os
import re
import subprocess
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from povestio import muzica, voce
from povestio.render3 import ease, ease_out_back, ffmpeg_exe

RAD = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
Z_ST, Z_DR_SUS, Z_DR, Z_SUS, Z_JOS, Z_PRAG = 120, 960, 870, 280, 1630, 680
CX = (Z_ST + Z_DR) // 2  # 495
CREM = (247, 241, 232)
INK = (28, 26, 24)
GRI = (96, 90, 84)
ACC = (196, 128, 64)        # caramel, lizibil pe alb
ACC_INCHIS = (255, 200, 140)  # accentul brandului, pe fond închis
TRANZ = 0.22
TITLU_Y = 372
POZA_BOX = (Z_ST, 600, Z_DR, 1370)   # x0, y0, x1, y1 (sub prag, deci marginea dreaptă 870)
SUB_Y = 1405


def F(px, greutate="SemiBold"):
    return ImageFont.truetype(str(RAD / "fonts" / f"Inter-{greutate}.otf"), px)


def pune(fr, im, x, y, a=1.0):
    if im is None or a <= 0.01:
        return
    if a < 1.0:
        im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    x, y = int(round(x)), int(round(y))
    cx0, cy0 = max(0, -x), max(0, -y)
    cx1, cy1 = min(im.width, W - x), min(im.height, H - y)
    if cx1 > cx0 and cy1 > cy0:
        fr.alpha_composite(im.crop((cx0, cy0, cx1, cy1)), (x + cx0, y + cy0))


# ---------- titlul: rânduri cu *accent*, cuvânt cu cuvânt ----------
def _segmente(rand):
    """„Nu *sunt.*” -> [(„Nu”, False), („sunt.”, True)]"""
    out, acc = [], False
    for bucata in re.split(r"(\*)", rand):
        if bucata == "*":
            acc = not acc; continue
        for c in bucata.split():
            out.append((c, acc))
    return out


def straturi_titlu(text, inchis, px=76, latime=Z_DR_SUS - Z_ST):
    """Întoarce [(imagine_cuvânt, x, y)] + înălțimea totală. Fontul scade până încape fiecare rând."""
    randuri = [r for r in text.split("\n") if r.strip()]
    while px > 44:
        f = F(px)
        if all(f.getlength(" ".join(c for c, _ in _segmente(r))) <= latime for r in randuri):
            break
        px -= 2
    f = F(px); sp = f.getlength(" ")
    culoare, accent = ((255, 255, 255), ACC_INCHIS) if inchis else (INK, ACC)
    cuv, y = [], TITLU_Y
    for r in randuri:
        x = Z_ST
        for c, acc in _segmente(r):
            w = int(f.getlength(c)) + 8
            im = Image.new("RGBA", (w, int(px * 1.35)), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((0, 0), c, font=f, fill=(accent if acc else culoare) + (255,))
            cuv.append((im, x, y)); x += w - 8 + sp
        y += int(px * 1.16)
    return cuv, y


# ---------- poza produsului, întreagă ----------
def incadreaza(poza, box=POZA_BOX, rezerva=1.045):
    """Poza întreagă, micșorată proporțional ca să încapă în cutie (cu loc pentru mișcarea lentă)."""
    x0, y0, x1, y1 = box
    k = min((x1 - x0) / poza.width, (y1 - y0) / poza.height) / rezerva
    return poza.resize((max(1, int(poza.width * k)), max(1, int(poza.height * k))), Image.LANCZOS)


def _rotunjeste(im, raza=28):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], raza, fill=255)
    out = im.convert("RGBA"); out.putalpha(m)
    return out


def culoare_margine(poza):
    """Culoarea fundalului pozei (colțuri), ca poza pe fond alb să se lege de cadru fără margine vizibilă."""
    p = poza.convert("RGB"); w, h = p.size
    px = [p.getpixel((x, y)) for x, y in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3), (w // 2, 2), (w // 2, h - 3))]
    if all(min(c) > 236 for c in px):
        return tuple(int(sum(c[i] for c in px) / len(px)) for i in range(3)), True
    return CREM, False


def fundal_inchis(poza):
    """Fundal din aceeași poză, estompat și întunecat (aprobat în previzualizarea din 03.12)."""
    k = max(W / poza.width, H / poza.height)
    im = poza.convert("RGB").resize((int(poza.width * k) + 1, int(poza.height * k) + 1), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(46))
    return Image.blend(im, Image.new("RGB", (W, H), (14, 12, 10)), 0.58).convert("RGBA")


# ---------- elemente mici ----------
def strat_subtitlu(text, inchis):
    px = 44; f = F(px)
    while px > 30 and f.getlength(text) + 70 > Z_DR - Z_ST:
        px -= 2; f = F(px)
    lat = int(f.getlength(text)) + 70; inalt = 92
    im = Image.new("RGBA", (lat, inalt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fond = (255, 255, 255, 236) if inchis else INK + (232,)
    d.rounded_rectangle([0, 0, lat - 1, inalt - 1], inalt // 2, fill=fond)
    d.text((lat / 2, inalt / 2 + 1), text, font=f, fill=INK if inchis else (255, 255, 255), anchor="mm")
    return im


def strat_eticheta(text):
    f = F(38); lat = int(f.getlength(text)) + 56; inalt = 70
    im = Image.new("RGBA", (lat, inalt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, lat - 1, inalt - 1], inalt // 2, fill=ACC + (255,))
    d.text((lat / 2, inalt / 2 + 1), text, font=f, fill=(255, 255, 255), anchor="mm")
    return im


def deseneaza_chrome(fr, k_progres, idx, n, inchis):
    st = Image.new("RGBA", (W, 360), (0, 0, 0, 0))
    d = ImageDraw.Draw(st)
    c = (255, 255, 255) if inchis else INK
    d.rounded_rectangle((Z_ST, 292, Z_DR_SUS, 299), 4, fill=(255, 255, 255, 70) if inchis else (0, 0, 0, 34))
    d.rounded_rectangle((Z_ST, 292, Z_ST + max(8, int((Z_DR_SUS - Z_ST) * k_progres)), 299), 4,
                        fill=ACC_INCHIS if inchis else ACC)
    f = F(28, "Medium")
    d.text((Z_ST, 314), f"{idx:02d} / {n:02d}", font=f, fill=c)
    t = "Realizat cu AI"; d.text((Z_DR_SUS - f.getlength(t), 314), t, font=f, fill=c)
    fr.alpha_composite(st, (0, 0))


def deseneaza_cercuri(fr, cercuri, bx, by, bw, bh, k):
    if not cercuri or k <= 0:
        return
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    for fx, fy, rx, ry in cercuri:
        cx, cy, ax, ay = bx + fx * bw, by + fy * bh, rx * bw, ry * bh
        pts = [(cx + ax * math.cos(-math.pi / 2 + 2 * math.pi * u / 90 * k), cy + ay * math.sin(-math.pi / 2 + 2 * math.pi * u / 90 * k))
               for u in range(91)]
        d.line(pts, fill=ACC + (255,), width=8, joint="curve")
    fr.alpha_composite(st)


# ---------- scenele ----------
def construieste(sc, cache):
    from povestio.imagine import descarca
    L = {}
    poza = Image.open(descarca(sc["imagine"]["url"], cache)).convert("RGB")
    L["inchis"] = sc.get("fond", "deschis") == "inchis"
    if sc.get("tip") == "cta":
        box = (Z_ST, 600, Z_DR, 1230)
    else:
        box = POZA_BOX
    if L["inchis"]:
        L["fundal"] = fundal_inchis(poza)
        L["poza"] = _rotunjeste(incadreaza(poza, box))
    else:
        culoare, alb = culoare_margine(poza)
        L["fundal"] = Image.new("RGBA", (W, H), culoare + (255,))
        L["poza"] = incadreaza(poza, box).convert("RGBA") if alb else _rotunjeste(incadreaza(poza, box))
    L["box"] = box
    L["titlu"], L["titlu_jos"] = straturi_titlu(sc.get("ecran", ""), L["inchis"],
                                                px=sc.get("marime_ecran", 76)) if sc.get("ecran") else ([], TITLU_Y)
    if sc.get("eticheta"):
        L["eticheta"] = strat_eticheta(sc["eticheta"])
    if sc.get("tip") == "cta":
        st = sc.get("studio", {})
        if st.get("fapte"):
            f = F(40, "Medium"); t = "  ·  ".join(st["fapte"])
            while f.size > 28 and f.getlength(t) > Z_DR - Z_ST:
                f = F(f.size - 2, "Medium")
            im = Image.new("RGBA", (int(f.getlength(t)) + 10, 60), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((0, 4), t, font=f, fill=GRI)
            L["fapte"] = im
        b = st.get("buton", "Alege-l pe AtentAles.ro")
        f = F(46); lat = min(int(f.getlength(b)) + 120, Z_DR - Z_ST); inalt = 116
        im = Image.new("RGBA", (lat, inalt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, lat - 1, inalt - 1], inalt // 2, fill=INK + (255,))
        d.text((lat / 2, inalt / 2 + 1), b, font=f, fill=(255, 255, 255), anchor="mm")
        L["buton"] = im
        lp = RAD / "brands" / sc.get("_brand", "atentales") / "logo.png"
        if lp.exists():
            lg = Image.open(lp).convert("RGBA"); k = 230 / lg.width
            L["logo"] = lg.resize((230, int(lg.height * k)), Image.LANCZOS)
    return L


def deseneaza(L, sc, lt, D, idx, n, i_sc, n_sc):
    fr = L["fundal"].copy()
    hook = sc.get("tip") == "hook"
    # poza: intră (în afară de hook, care e complet din primul cadru) și se mișcă lent, întreagă
    x0, y0, x1, y1 = L["box"]
    k_int = 1.0 if hook else ease(lt / 0.32)
    s = 1.0 + 0.04 * ease(min(lt / max(D, 0.1), 1.0))
    p = L["poza"]
    pw, ph = int(p.width * s), int(p.height * s)
    pz = p.resize((pw, ph), Image.BILINEAR) if s != 1.0 else p
    px = (x0 + x1) / 2 - pw / 2
    # poza stă sus, imediat sub titlu (nu centrată), ca să nu rămână gol între titlu și produs
    sus = max(y0, L.get("titlu_jos", y0) + 36) if sc.get("tip") != "cta" else y0
    py = min(sus, y1 - p.height) - (ph - p.height) / 2 + 40 * (1 - k_int)
    pune(fr, pz, px, py, a=k_int)
    deseneaza_cercuri(fr, sc.get("cercuri"), px, py, pw, ph, ease((lt - 0.35) / 0.55))
    if L.get("eticheta") is not None:
        a = ease((lt - 0.45) / 0.2); sc_e = 0.7 + 0.3 * ease_out_back((lt - 0.45) / 0.35)
        e = L["eticheta"]
        if sc_e != 1.0:
            e = e.resize((max(1, int(e.width * sc_e)), max(1, int(e.height * sc_e))), Image.BILINEAR)
        pune(fr, e, CX - e.width / 2, y0 - e.height / 2 + 6, a=a)
    # titlul: la hook e complet din primul cadru; altfel apare cuvânt cu cuvânt
    for k, (im, x, y) in enumerate(L["titlu"]):
        if hook:
            pune(fr, im, x, y)
        else:
            t0 = 0.08 + k * 0.06
            pune(fr, im, x, y + 22 * (1 - ease((lt - t0) / 0.25)), a=ease((lt - t0) / 0.2))
    if sc.get("tip") == "cta":
        if L.get("fapte") is not None:
            f = L["fapte"]; pune(fr, f, CX - f.width / 2, 1262, a=ease((lt - 0.3) / 0.3))
        b = L["buton"]; k = ease_out_back((lt - 0.45) / 0.45)
        if k > 0:
            bb = b.resize((max(1, int(b.width * (0.6 + 0.4 * k))), max(1, int(b.height * (0.6 + 0.4 * k)))), Image.BILINEAR)
            pune(fr, bb, CX - bb.width / 2, 1340 + (b.height - bb.height) / 2, a=min(1.0, ease((lt - 0.45) / 0.2)))
        if L.get("logo") is not None:
            lg = L["logo"]; pune(fr, lg, CX - lg.width / 2, 1500, a=ease((lt - 0.8) / 0.4))
    k_prog = (i_sc + min(lt / max(D, 0.1), 1.0)) / n_sc
    deseneaza_chrome(fr, k_prog, idx, n, L["inchis"])
    return fr


# ---------- sunete scurte, generate din cod (fără licențe) ----------
def sunet_tranzitie(sr=44100, dur=0.28):
    n = int(sr * dur); t = np.arange(n) / sr
    z = np.random.default_rng(3).standard_normal(n)
    z = np.convolve(z, np.ones(12) / 12, mode="same")
    anv = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return (0.5 * z * anv).astype(np.float32)


def sunet_clic(sr=44100, dur=0.12):
    n = int(sr * dur); t = np.arange(n) / sr
    return (0.6 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 60) + 0.4 * np.sin(2 * np.pi * 900 * t) * np.exp(-t * 40)).astype(np.float32)


def randeaza(spec, brand, iesire, cache, ordine_voce=None):
    iesire, cache = Path(iesire), Path(cache)
    iesire.mkdir(parents=True, exist_ok=True); cache.mkdir(parents=True, exist_ok=True)
    nume = spec["id"]; sr = voce.SR
    aspect = {**brand.get("aspect", {}), **spec.get("aspect", {})}
    if spec.get("voce_setari"):
        brand = {**brand, "voce": {**brand.get("voce", {}), **spec["voce_setari"]}}
    if spec.get("voce_id"):
        brand = {**brand, "voce": {**brand.get("voce", {}), "voce_id_clip": spec["voce_id"]}}

    # 1) vocea pe scene -> cronologie (vocea începe imediat: hook-ul se aude din prima secundă)
    scene, audio, t, furn = [], [np.zeros(int(sr * 0.08), np.int16)], 0.08, set()
    toate = spec["scene"]
    for i, sc in enumerate(toate):
        inainte = " ".join(x["voce"] for x in toate[:i]); dupa = " ".join(x["voce"] for x in toate[i + 1:])
        v, f = voce.genereaza(sc["voce"], brand, cache, ordine_voce, inainte, dupa); furn.add(f)
        d = len(v) / sr
        pauza = sc.get("pauza", 0.12 if sc.get("tip") != "cta" else 0.25)
        dur = max(d + pauza, sc.get("durata_min", 1.6 if sc.get("tip") != "cta" else 3.2))
        if i == 0:
            dur += 0.08
        scene.append(dict(sc, start=t if i else 0.0, end=t + dur, v_start=t, v_end=t + d, _brand=brand.get("id", "atentales")))
        audio += [v, np.zeros(int(sr * (dur - d)), np.int16)]
        t += dur
    durata = t + 0.3
    vox = np.concatenate(audio); vox = np.pad(vox, (0, max(0, int(sr * durata) - len(vox))))

    # 2) straturi
    straturi = [construieste(sc, cache) for sc in scene]
    n_sc = len(scene)
    subt = []
    from povestio.render4 import fraze
    for i, sc in enumerate(scene):
        if sc.get("tip") in ("cta", "hook") and not sc.get("subtitlu"):
            continue   # la hook titlul de pe ecran e chiar fraza spusă; nu o dublăm
        fz = fraze(sc.get("subtitlu", sc["voce"]), max_cuv=5)
        tot = sum(len(x) for x in fz); t0 = sc["v_start"]
        for x in fz:
            d = (sc["v_end"] - sc["v_start"]) * len(x) / tot
            subt.append((t0, t0 + d, strat_subtitlu(x, straturi[i]["inchis"]), x)); t0 += d

    def cadru_scena(i, lt):
        sc = scene[i]
        return deseneaza(straturi[i], sc, lt, sc["end"] - sc["start"], i + 1, n_sc, i, n_sc)

    def cadru(t):
        i = next((k for k, s in enumerate(scene) if t < s["end"]), n_sc - 1)
        sc = scene[i]; lt = t - sc["start"]
        fr = cadru_scena(i, lt)
        if i > 0 and lt < TRANZ:
            # tăietură rapidă: scena nouă intră din dreapta, cea veche iese spre stânga
            e = ease(lt / TRANZ)
            vechi = cadru_scena(i - 1, scene[i - 1]["end"] - scene[i - 1]["start"])
            baza = Image.new("RGBA", (W, H))
            off = int(W * e)
            baza.alpha_composite(vechi.crop((off, 0, W, H)), (0, 0))
            baza.alpha_composite(fr.crop((0, 0, off, H)) if off > 0 else fr.crop((0, 0, 1, H)), (W - max(off, 1), 0))
            fr = baza
        for k_s, (a, b, st, _) in enumerate(subt):
            urm = subt[k_s + 1][0] if k_s + 1 < len(subt) else 1e9
            if a <= t < min(b + 0.1, urm):   # o singură subtitrare odată (fără suprapuneri)
                pune(fr, st, CX - st.width / 2, SUB_Y, a=min(ease((t - a) / 0.1), 1.0))
        return fr

    ff = ffmpeg_exe()
    tmp_v = cache / f"{nume}_v5.tmp.mp4"
    proc = subprocess.Popen([ff, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                             "-pix_fmt", "yuv420p", str(tmp_v)], stdin=subprocess.PIPE)
    nf = int(round(durata * FPS)); coperta = None
    for k in range(nf):
        fr = cadru(k / FPS).convert("RGB")
        if coperta is None and k / FPS >= 0.6:
            coperta = fr.copy()
        proc.stdin.write(fr.tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg a eșuat la video")

    # 3) sunet: vocea + fundal muzical discret + tranziții și clic la buton
    mus = muzica.genereaza(durata, 44100).astype(np.float32)
    vol_m = brand.get("volum_muzica", 0.22) if furn - {"fara"} else 0.8
    efecte = np.zeros(mus.shape[0], np.float32)
    def adauga(sunet, t0, vol):
        i0 = int(44100 * t0); seg = efecte[i0:i0 + len(sunet)]; seg += sunet[:len(seg)] * vol
    for sc in scene[1:]:
        adauga(sunet_tranzitie(), max(sc["start"] - 0.08, 0), 0.35)
    adauga(sunet_clic(), 0.02, 0.5)
    cta = scene[-1]
    if cta.get("tip") == "cta":
        adauga(sunet_clic(), cta["start"] + 0.5, 0.55)
    k_ef = 1.0 / max(vol_m, 0.05)
    mus = mus + (efecte[:, None] if mus.ndim == 2 else efecte) * k_ef
    mus_wav = cache / f"{nume}_muzica.wav"; muzica.scrie_wav(mus_wav, mus, 44100)
    voc_wav = cache / f"{nume}_voce.wav"
    with wave.open(str(voc_wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(vox.tobytes())
    filtru_voce = (",highpass=f=90,acompressor=threshold=-22dB:ratio=4:attack=4:release=90:makeup=3,"
                   "equalizer=f=3000:t=q:w=1.2:g=3,volume=1.15") if aspect.get("voce_impact", True) else ""
    mp4 = iesire / f"{nume}.mp4"; tmpf = iesire / f"{nume}.tmp.mp4"
    r = subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(tmp_v), "-i", str(voc_wav), "-i", str(mus_wav),
                        "-filter_complex", f"[1:a]aresample=44100{filtru_voce}[v];[2:a]volume={vol_m}[m];[v][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                        "-shortest", "-movflags", "+faststart", str(tmpf)])
    if r.returncode != 0:
        raise RuntimeError("ffmpeg a eșuat la sunet")
    os.replace(tmpf, mp4); tmp_v.unlink(missing_ok=True)
    jpg = iesire / f"{nume}.jpg"; (coperta or cadru(0.6).convert("RGB")).save(jpg, quality=90)

    def ts(x):
        ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    srt = iesire / f"{nume}.srt"
    srt.write_text("\n".join(f"{i}\n{ts(a)} --> {ts(b + 0.1)}\n{x}\n" for i, (a, b, _, x) in enumerate(subt, 1)),
                   encoding="utf-8")
    return {"mp4": mp4, "jpg": jpg, "srt": srt, "durata": round(durata, 1), "voce": sorted(furn), "tema": "v5_produs_intai"}
