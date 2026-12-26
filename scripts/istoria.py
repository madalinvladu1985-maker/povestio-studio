"""Formatul „istoria lucrurilor obișnuite” (aprobat de Mădălin pe 17.12.2026). Motor general, un spec JSON pe clip: istoria/<id>.json
  python scripts/istoria.py voce <spec>                 → verificari/istoria/<id>/voce.npz + voce.json (ElevenLabs, marcaj pe caracter)
  python scripts/istoria.py render <spec> <iesire.mp4>  → mp4 + jpg + srt
  python scripts/istoria.py cadre <spec> <iesire.jpg> [n]  → planșă de verificare; fără voce folosește timpi estimați
Textul scenei: *accent* (galben, majuscule pe ecran), {pe ecran|rostit}. Scene: personaj | imagine | card | cta."""
import base64, hashlib, json, math, os, random, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

RAD = Path(__file__).resolve().parent.parent
W, H, FPS, SR = 1080, 1920, 30, 44100
INK, GALB, ROSU, CREM, TEAL, ALB = (24, 20, 22), (255, 214, 10), (230, 50, 40), (250, 244, 232), (18, 150, 140), (255, 255, 255)
FOND = {"rosu": ((226, 60, 40), (245, 92, 48)), "galben": ((255, 196, 0), (255, 222, 60)), "teal": ((20, 120, 130), (28, 150, 158)),
        "mov": ((104, 58, 160), (130, 78, 190)), "roz": ((226, 70, 120), (244, 104, 148)), "albastru": ((28, 84, 170), (44, 110, 204))}
CUL = {"rosu": ROSU, "teal": TEAL, "negru": INK, "mov": (104, 58, 160), "roz": (206, 50, 104), "albastru": (28, 84, 170)}

# ---------- text → cuvinte ----------
def cuvinte(scene):
    """[(scena, pe_ecran, rostit, accent)]"""
    out = []
    for i, s in enumerate(scene):
        ac = False
        for x in re.findall(r"\*?\{[^}]*\}[^\s]*|\S+", s["voce"]):
            a0 = ac or x.startswith("*"); ac = a0 and not (x.endswith("*") and len(x) > 1)
            x = x.replace("*", "")
            m = re.match(r"\{([^|]*)\|([^}]*)\}(.*)", x)
            e, r = (m[1] + m[3], m[2] + m[3]) if m else (x, x)
            out.append((i, e.upper() if a0 and "." not in e.rstrip(".!?,") else e, r, a0))
    return out

def rostit(cuv): return " ".join(c[2] for c in cuv)

def dir_voce(sp): return RAD / "verificari/istoria" / sp["id"]
def amprenta(sp):
    return hashlib.sha1(json.dumps([rostit(cuvinte(sp["scene"])), sp["voce_id"], sp.get("voce_setari"), sp.get("v", 1)]).encode()).hexdigest()[:12]

def fa_voce(sp):
    import requests
    d = dir_voce(sp); d.mkdir(parents=True, exist_ok=True); j = d / "voce.json"
    if j.exists() and json.loads(j.read_text())["amprenta"] == amprenta(sp): print("voce existentă"); return
    t = rostit(cuvinte(sp["scene"])); vs = {"stability": .3, "similarity_boost": .8, "style": .55, "use_speaker_boost": True, "speed": 1.12, **sp.get("voce_setari", {})}
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{sp['voce_id']}/with-timestamps", params={"output_format": "pcm_24000"},
                      headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}, json={"text": t, "model_id": "eleven_multilingual_v2", "voice_settings": vs}, timeout=120)
    if r.status_code != 200: sys.exit(f"ElevenLabs {r.status_code}: {r.text[:300]}")
    x = r.json(); al = x["alignment"]; assert "".join(al["characters"]) == t, "alinierea nu corespunde textului"
    with wave.open(str(d / "voce.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(base64.b64decode(x["audio_base64"]))
    j.write_text(json.dumps({"amprenta": amprenta(sp), "text": t, "start": al["character_start_times_seconds"], "end": al["character_end_times_seconds"]}, ensure_ascii=False))
    print("voce nouă", len(t), "caractere")

class Clip:
    def __init__(s, sp, estimat=False):
        s.sp = sp; s.D = RAD / sp["dir"]; s.cuv = cuvinte(sp["scene"]); t = rostit(s.cuv); d = dir_voce(sp); j = d / "voce.json"
        areal = j.exists() and json.loads(j.read_text())["amprenta"] == amprenta(sp)
        if not areal and not estimat: sys.exit("Lipsește vocea pentru " + sp["id"])
        if areal:
            v = json.loads(j.read_text()); w = wave.open(str(d / "voce.wav")); sr = w.getframerate()
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; st, en = np.array(v["start"]), np.array(v["end"])
            # liniștile mai lungi de 0,16 s se scurtează; timpii cuvintelor se mută odată cu ele
            env = np.convolve(abs(a), np.ones(480) / 480, "same") < .008; keep = np.ones(len(a), bool); q = None; mx = int(.16 * sr)
            for k, x in enumerate(np.append(env, False)):
                if x and q is None: q = k
                if not x and q is not None:
                    if k - q > mx: keep[q + mx // 2:k - mx // 2] = False
                    q = None
            cum = np.append(0, np.cumsum(keep)) / sr; f = lambda z: cum[np.clip((z * sr).astype(int), 0, len(a))]
            st, en, a = f(st), f(en), a[keep]; dur = len(a) / sr
            tempo = min(1.25, max(1, dur / (sp.get("durata_max", 25) - .75)))     # nu depășește 25 s
            o = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "s16le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"atempo={tempo:.4f}", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-"],
                               input=(a * 32767).astype(np.int16).tobytes(), capture_output=True, check=True).stdout
            a = np.frombuffer(o, np.int16) / 32768; st, en = st / tempo, en / tempo; s.tempo = tempo
        else:
            n = 14.6; st = np.arange(len(t)) / n; en = st + 1 / n; a = np.zeros(int(len(t) / n * SR)); x = np.arange(len(a)) / SR
            a = .25 * np.sin(2 * np.pi * 150 * x) * (np.sin(x * 13) > -.3); s.tempo = 1
        a = a / (np.sqrt(np.mean(a[abs(a) > .01] ** 2)) + 1e-9) * .2
        s.OFF = .05; s.V = np.concatenate([np.zeros(int(s.OFF * SR)), a, np.zeros(int(.5 * SR))]); s.DUR = len(s.V) / SR
        s.T = []; k = 0
        for c in s.cuv:
            n = len(c[2]); s.T.append((float(st[k]) + s.OFF, float(en[k + n - 1]) + s.OFF)); k += n + 1
        ns = len(sp["scene"]); s.S = [next(s.T[k][0] for k, c in enumerate(s.cuv) if c[0] == i) for i in range(ns)] + [s.DUR]; s.S[0] = 0
        s.ENV = np.convolve(abs(s.V), np.ones(1500) / 1500, "same"); s.ENV /= np.percentile(s.ENV, 97)
        s.sub = []; gr = []
        for k, c in enumerate(s.cuv):                  # 1–3 cuvinte odată, pe timpii reali
            if gr and (s.cuv[gr[-1]][0] != c[0] or s.cuv[gr[-1]][3] != c[3] or len(" ".join(s.cuv[q][1] for q in gr + [k])) > 15): s._grup(gr); gr = []
            gr.append(k)
        s._grup(gr); s._raze = {}; s._im = {}; s._pc = {}
    def _grup(s, g): s.sub.append((s.T[g[0]][0], s.T[g[-1]][1], " ".join(s.cuv[k][1] for k in g), s.cuv[g[0]][3], s.cuv[g[0]][0]))
    def moment(s, i, la):
        """Momentul cuvântului (fragment din textul rostit) în scena i; None = începutul scenei."""
        if not la: return s.S[i]
        for k, c in enumerate(s.cuv):
            if c[0] == i and la.lower() in (c[2] + " " + c[1]).lower(): return s.T[k][0]
        raise SystemExit(f"{s.sp['id']}: „{la}” nu e în scena {i}")

    # ---------- sunet ----------
    def sunet(s):
        raw = (np.clip(s.V, -1, 1) * 32767).astype(np.int16).tobytes()
        f = ("highpass=f=85,acompressor=threshold=0.1:ratio=4:attack=4:release=70:makeup=2.2,equalizer=f=190:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3.5,alimiter=limit=0.9")
        o = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], input=raw, capture_output=True, check=True).stdout, np.int16) / 32768
        n = len(s.V); v = np.pad(o, (0, max(0, n - len(o))))[:n]; m = np.zeros(n); z = int(hashlib.md5(s.sp["id"].encode()).hexdigest()[:6], 16); rg = np.random.default_rng(z)
        def pune(t, a, g):
            i = max(0, int(t * SR)); a = a[:max(0, n - i)]; m[i:i + len(a)] += a * g
        tt = lambda d: np.arange(int(d * SR)) / SR
        kick = np.sin(2 * np.pi * (45 * tt(.25) + 2 * (1 - np.exp(-tt(.25) * 30)))) * np.exp(-tt(.25) * 14)
        hat = rg.normal(size=int(.04 * SR)) * np.exp(-tt(.04) * 90); clap = rg.normal(size=int(.12 * SR)) * np.exp(-tt(.12) * 35)
        b = 60 / (124 + z % 5 * 4); baza = 38 + z % 5; note = [[0, 0, 3, 0, 6, 5, 3, -2], [0, 3, 5, 3, 0, -2, 0, 7], [0, 0, 5, 5, 3, 3, -2, -2]][z % 3]; k = 0; t = 0
        while t < s.DUR:                              # bază ritmică originală, alta la fiecare clip
            pune(t, kick, .34); pune(t + b / 2, hat, .05)
            if k % 2: pune(t, clap, .07)
            fr = 440 * 2 ** ((baza + note[k % 8] - 69) / 12); x = tt(b * .8); pune(t, np.tanh(3 * np.sin(2 * np.pi * fr * x)) * np.exp(-x * 6), .12)
            x = tt(.12); pune(t + b / 2, np.sign(np.sin(2 * np.pi * fr * 4 * x)) * np.exp(-x * 28), .025); t += b; k += 1
        env = np.convolve(abs(v), np.ones(4000) / 4000, "same"); m *= 1 - .55 * np.clip(env / .12, 0, 1)
        x = tt(.28); wh = np.convolve(rg.normal(size=len(x)) * np.sin(np.pi * x / .28) ** 2, np.ones(12) / 12, "same")
        boom = np.sin(2 * np.pi * 52 * tt(.5)) * np.exp(-tt(.5) * 8); pune(0, boom, .55); N = len(s.sp["scene"])
        for i, sc in enumerate(s.sp["scene"]):
            if i: pune(s.S[i] - .14, wh, .35)
            for e in sc.get("efecte", []):
                q = s.moment(i, e.get("la")); x = tt(.75)
                if e["e"] == "boom": pune(q, boom, .6)
                if e["e"] == "bzz": pune(q, np.sign(np.sin(2 * np.pi * 100 * x)) * (rg.random(len(x)) > .35) * np.exp(-x * 2), .16)
                if e["e"] == "sus": x = tt(.16); pune(q, np.sin(2 * np.pi * (300 * x + 2600 * x * x)) * np.exp(-x * 8), .3)
                if e["e"] == "ding": x = tt(.9); pune(q, (np.sin(2 * np.pi * 1318 * x) + .6 * np.sin(2 * np.pi * 1976 * x)) * np.exp(-x * 6), .12)
        x = tt(.9); pune(s.S[N - 1], (np.sin(2 * np.pi * 1318 * x) + .6 * np.sin(2 * np.pi * 1976 * x)) * np.exp(-x * 6), .12)
        mix = np.tanh((v + m) * 1.05); k = int(.15 * SR); mix[-k:] *= np.linspace(1, 0, k); return (mix * .92 * 32767).astype(np.int16)

    # ---------- personaje ----------
    def personaj(s, fel, g, clipit=False):
        g = round(g * 6) / 6; key = (fel, g, clipit)
        if key in s._pc: return s._pc[key]
        S = 2; im = Image.new("RGBA", (1000 * S, 1100 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = lambda *a: [x * S for x in a]
        rr = lambda b, r, f, w=12: d.rounded_rectangle(P(*b), r * S, fill=f, outline=INK if w else None, width=w * S)
        el = lambda b, f, w=12: d.ellipse(P(*b), fill=f, outline=INK if w else None, width=w * S)
        def linie(pts, c, w):
            d.line([(x * S, y * S) for x, y in pts], fill=c, width=w * S, joint="curve")
            for x, y in (pts[0], pts[-1]): d.ellipse(P(x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=c)
        arc = lambda a, b, c: [((1-u)**2*a[0]+2*u*(1-u)*b[0]+u*u*c[0], (1-u)**2*a[1]+2*u*(1-u)*b[1]+u*u*c[1]) for u in np.linspace(0, 1, 24)]
        for pts in (arc((220, 720), (40, 800), (70, 560)), arc((780, 720), (960, 860), (900, 930))): linie(pts, INK, 44); linie(pts, (70, 66, 72), 26)
        rr((14, 430, 140, 560), 50, ALB, 9); rr((845, 900, 960, 1010), 46, ALB, 9)
        for x in (46, 78, 108): d.line(P(x, 440, x, 490), fill=INK, width=6 * S)
        fx, fy, fs = 500, 560, 1.0                    # centrul și scara feței
        if fel == "priza":
            rr((150, 170, 850, 1010), 110, (214, 206, 194), 14); rr((150, 150, 850, 980), 110, CREM, 14); el((215, 235, 785, 895), (206, 197, 184)); el((240, 270, 760, 880), (228, 220, 208), 0)
            for y in (215, 862): rr((445, y, 555, y + 62), 12, (196, 202, 210), 9)
        elif fel == "usb":                            # mufă USB-A: carcasă metalică sus, corp colorat
            rr((270, 60, 730, 420), 26, (200, 206, 214), 14); rr((330, 130, 440, 230), 12, INK, 0); rr((560, 130, 670, 230), 12, INK, 0)
            d.rectangle(P(300, 84, 700, 100), fill=(240, 244, 248)); rr((180, 330, 820, 1030), 90, (30, 92, 186), 14); rr((225, 372, 775, 990), 70, (58, 130, 226), 0); fy = 640
        elif fel == "uscator":                        # uscător de păr văzut din față, cu mâner
            rr((400, 760, 600, 1090), 50, (150, 34, 84), 14); el((165, 90, 835, 860), (170, 40, 96), 14); el((215, 140, 785, 810), (240, 108, 160), 12)
            for a in range(0, 360, 30): x, y = 500 + 310 * math.cos(math.radians(a)), 475 + 360 * math.sin(math.radians(a)); el((x - 11, y - 11, x + 11, y + 11), INK, 0)
            fy, fs = 490, .88
        elif fel == "telefon":                        # telefonul-cărămidă din anii '80: antenă, ecran mic, taste
            rr((600, 0, 670, 300), 30, (60, 60, 66), 12); rr((240, 190, 760, 1080), 70, (96, 98, 108), 14); rr((285, 235, 715, 1040), 50, (122, 126, 138), 0)
            rr((320, 270, 680, 380), 18, (40, 60, 44), 10)
            for r in range(3):
                for k in range(3): rr((330 + k * 120, 790 + r * 82, 430 + k * 120, 850 + r * 82), 14, (210, 214, 222), 8)
            fy, fs = 585, .72
        elif fel == "placa":                          # placa de păr roz, cu plăcile aurii sus și afișaj
            rr((440, 900, 560, 1090), 40, (60, 50, 56), 12); rr((260, 40, 740, 960), 200, (242, 166, 186), 14); rr((310, 80, 690, 400), 120, (226, 190, 120), 12)
            rr((400, 800, 600, 880), 16, INK, 0); rr((440, 820, 560, 860), 8, (90, 230, 150), 0); fy, fs = 590, .7
        elif fel == "bec":
            el((170, 40, 830, 800), (255, 226, 92), 14); el((215, 85, 785, 750), (255, 240, 158), 0); rr((360, 775, 640, 1010), 34, (176, 182, 192), 14)
            for y in (835, 890, 945): d.line(P(366, y, 634, y - 16), fill=INK, width=9 * S)
            rr((430, 1005, 570, 1060), 24, INK, 0); fy, fs = 450, .95
        q = lambda x, y: (fx + (x - 500) * fs, fy + (y - 560) * fs); E = lambda a, b, c, e: (*q(a, b), *q(c, e))
        for x in (390, 610):
            if clipit: linie([q(x - 70, 500), q(x, 520), q(x + 70, 500)], INK, 14)
            else: el(E(x - 82, 415, x + 82, 595), ALB, 10); el(E(x - 30, 480, x + 30, 548), INK, 0); el(E(x - 4, 490, x + 18, 512), ALB, 0)
        for pl in (((285, 350), (300, 318), (492, 428), (478, 470)), ((715, 350), (700, 318), (508, 428), (522, 470))):
            d.polygon([(z * S) for a, b in pl for z in q(a, b - 14 * g)], fill=INK)
        h = 26 + 150 * g; y0, w = 655, 150 + 25 * g; rr(E(500 - w, y0, 500 + w, y0 + h), min(60, h / 2) * fs, (110, 16, 22), 11)
        if g > .25: rr(E(500 - w + 22, y0 + 8, 500 + w - 22, y0 + 42), 10, ALB, 0); el(E(430, y0 + h * .62, 570, y0 + h - 8), (228, 84, 84), 0)
        im = im.resize((1000, 1100), Image.LANCZOS); s._pc[key] = im; return im
    def vorbitor(s, fr, t, cx, cy, sc, rot=0):
        g = float(np.clip(s.ENV[min(len(s.ENV) - 1, int(t * SR))], 0, 1))
        pune_rot(fr, s.personaj(s.sp["personaj"], g, (t % 2.3) < .08), cx + 5 * math.sin(t * 31) * g, cy - 22 * g, sc * (1 + .03 * g), rot + 3 * math.sin(t * 9))

    # ---------- cadre ----------
    def raze(s, f, t):
        if f not in s._raze:
            n = 2300; im = Image.new("RGB", (n, n), FOND[f][0]); d = ImageDraw.Draw(im)
            for k in range(12): d.pieslice((-900, -900, n + 900, n + 900), k * 30, k * 30 + 15, fill=FOND[f][1])
            s._raze[f] = im
        im = s._raze[f].rotate(t * 22, Image.NEAREST); o = 1150; return im.crop((o - 540, o - 960, o + 540, o + 960))
    def img(s, n, gri=False):
        if (n, gri) not in s._im:
            im = Image.open(s.D / f"{n}.jpg").convert("RGB")
            if n == "img_fier2":      # acoperă priza americană și textul stâlcit din ilustrația generată
                d = ImageDraw.Draw(im); d.rectangle((62, 412, 112, 530), fill=(150, 152, 162)); d.polygon([(352, 606), (432, 600), (426, 634), (350, 660)], fill=(62, 140, 134))
                d.ellipse((56, 420, 112, 496), fill=(225, 222, 214), outline=INK, width=4)
                for x in (74, 94): d.ellipse((x - 4, 454, x + 4, 464), fill=INK)
            if n == "img_albert1":    # priza americană din mână → priza cu două găuri și cleme
                S = 3; q = Image.new("RGBA", (170 * S, 170 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(q); el = lambda a, b, c, e, f, w=4: d.ellipse([z * S for z in (a, b, c, e)], fill=f, outline=INK, width=w * S)
                el(2, 2, 168, 168, (236, 230, 220)); el(18, 18, 152, 152, (208, 200, 188)); [el(x - 9, 76, x + 9, 94, INK) for x in (62, 108)]
                for y in (8, 144): d.rounded_rectangle([z * S for z in (70, y, 100, y + 18)], 4 * S, fill=(176, 184, 194), outline=INK, width=3 * S)
                q = q.resize((170, 170), Image.LANCZOS); im.paste(q, (187 - 85, 391 - 85), q)
            if n == "img_tesla_public1":  # capete generate aiurea pe fundal
                d = ImageDraw.Draw(im); c = im.getpixel((240, 520)); d.rectangle((158, 486, 228, 545), fill=c); d.rectangle((120, 525, 162, 563), fill=c)
            if gri: g = np.asarray(im.convert("L")).astype(float)[..., None]; im = Image.fromarray(np.clip(g * np.array([1.05, .92, .70]) + 8, 0, 255).astype(np.uint8))
            s._im[(n, gri)] = im
        return s._im[(n, gri)]
    def deseneaza(s, t):
        N = len(s.sp["scene"]); i = max(k for k in range(N) if k == 0 or t >= s.S[k] - .04); u = t - s.S[i]; dur = s.S[i + 1] - s.S[i]; sc = s.sp["scene"][i]; tip = sc["tip"]
        if tip == "personaj":
            fr = s.raze(sc.get("fond", "rosu"), t); tit = sc.get("titluri"); z0, z1 = sc.get("marime", [.86, 1.1])
            s.vorbitor(fr, t, 495, 1010 if tit else 960, z0 + (z1 - z0) * ease(u / .5), sc.get("rot", 0))
        elif tip == "imagine":
            l = [x for x in sc["imagini"]]; k = min(len(l) - 1, int(u / dur * len(l))); x = l[k]; du = dur / len(l); p = min(1, max(0, (u - k * du) / du))
            a, b = x["cam"], x.get("cam2", x["cam"]); q = ease(p) if x.get("rapid") else p
            fr = cadru(s.img(x["f"], x.get("gri", False)), *[a[j] + (b[j] - a[j]) * q for j in range(3)])
        elif tip == "card":                           # decupaj din poza produsului, pe fundal cu raze
            fr = s.raze(sc.get("fond", "roz"), t); k = min(len(sc["cadre"]) - 1, int(u / dur * len(sc["cadre"]))); x = sc["cadre"][k]; uu = u - k * dur / len(sc["cadre"])
            s.card(fr, x["f"], x["box"], 495, sc.get("y", 860), 830, 800, pop(uu / .25), 2.5 * math.sin(t * 2))
        else:
            fr = s.raze(sc.get("fond", "galben"), t); s.card(fr, sc["f"], sc["box"], 495, 800, 720, 600, pop(u / .3), 1.5)
            text(fr, sc["sus"], 495, 385, 120, ALB, pop(u / .2), -2, 760); s.vorbitor(fr, t, 800, 1745, .46, 8)
            text(fr, sc["jos"], 495, 1235, 110, ALB, pop((u - .2) / .25) * (1 + .03 * math.sin(t * 9)), 0, 660, ROSU)
        for e in sc.get("efecte", []):
            q = t - s.moment(i, e.get("la"))
            if e["e"] == "bzz" and q >= 0:
                if int(t * 15) % 3 == 0 and q < .9: fr = ImageEnhance.Brightness(fr).enhance(1.45)
                for a in e.get("fulgere", []): fulger(fr, t, *a, 2)
            if 0 <= q < .35 and e["e"] in ("bzz", "boom"): fr = zgaltaie(fr, t, q)
        for k, x in enumerate(sc.get("titluri", [])):   # titluri mari, pe cuvântul lor
            q = t - s.moment(i, x.get("la"))
            if q < 0: continue
            if x.get("eticheta"): text(fr, x["t"], 495 + 500 * (1 - ease(q / .2)), x.get("y", 395 + k * 130), x.get("px", 78), ALB, 1, 0, 640, CUL[x["eticheta"]])
            else: text(fr, x["t"], 495, x.get("y", 445), x.get("px", 180), GALB, 1.5 - .5 * ease(q / .18), -5, 660)
        if i != N - 1:
            g = [x for x in s.sub if x[0] - .03 <= t and x[4] == i]
            if g: a = g[-1]; text(fr, a[2], 495, 1480, 104, GALB if a[3] else ALB, .82 + .18 * pop((t - a[0] + .03) / .12), 0, 720)
        if 0 <= t < .35: fr = zgaltaie(fr, t, t)
        if 0 <= u < .07 and i > 1: fr = Image.blend(fr, Image.new("RGB", (W, H), ALB), .6)
        d = ImageDraw.Draw(fr, "RGBA"); f = font(26, 800); d.rounded_rectangle((716, 284, 950, 324), 18, fill=(0, 0, 0, 120)); d.text((833, 303), "Realizat cu AI", font=f, fill=ALB, anchor="mm"); return fr
    def card(s, fr, f, box, cx, cy, lat, inalt, sc, rot):
        k = (f, tuple(box), lat)
        if k not in s._im:
            im = s.img(f); c = im.crop([int(a * b) for a, b in zip(box, (im.width, im.height) * 2)]); z = min(lat / c.width, inalt / c.height); c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS)
            q = Image.new("RGBA", (c.width + 40, c.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(q).rounded_rectangle((0, 0, q.width - 1, q.height - 1), 46, fill=INK)
            m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width, c.height), 34, fill=255); q.paste(c, (20, 20), m); s._im[k] = q
        if sc > .02: pune_rot(fr, s._im[k], cx, cy, sc, rot)

# ---------- utilitare ----------
_f = {}
def font(px, w=1000):
    if (px, w) not in _f: f = ImageFont.truetype(str(RAD / "fonts/Nunito-Variable.ttf"), px); f.set_variation_by_axes([w]); _f[(px, w)] = f
    return _f[(px, w)]
def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def pop(u): u = min(1, max(0, u)); return 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2
def pune_rot(fr, im, cx, cy, sc, rot=0):
    im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    fr.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
def zgaltaie(fr, t, q): z = 24 * (1 - q / .35); return fr.transform((W, H), Image.AFFINE, (.96, 0, 22 + z * math.sin(t * 90), 0, .96, 38 + z * math.cos(t * 77)), Image.BILINEAR)
def cadru(im, cx, cy, lat):
    w = im.width * lat; h = w * H / W
    if h > im.height: h = im.height; w = h * W / H
    x = min(max(cx * im.width - w / 2, 0), im.width - w); y = min(max(cy * im.height - h / 2, 0), im.height - h); return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))
def text(fr, s, cx, y, px, c=ALB, sc=1.0, rot=0, lat=730, fond=None):
    f = font(px)
    while f.getlength(s) > lat: px -= 3; f = font(px)
    b = f.getbbox(s, stroke_width=px // 8); p = 26; im = Image.new("RGBA", (int(b[2] - b[0] + 2 * p), int(b[3] - b[1] + 2 * p)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if fond: d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 26, fill=fond, outline=INK, width=8)
    d.text((p - b[0], p - b[1]), s, font=f, fill=c, stroke_width=0 if fond else px // 8, stroke_fill=INK)
    if sc > .02: pune_rot(fr, im, cx, y, sc, rot)
def fulger(fr, t, x0, y0, x1, y1, n=3):
    d = ImageDraw.Draw(fr); r = random.Random(int(t * 15))
    for _ in range(n):
        pts = [(x0 + (x1 - x0) * u + r.uniform(-70, 70) * (0 < u < 1), y0 + (y1 - y0) * u + r.uniform(-70, 70) * (0 < u < 1)) for u in np.linspace(0, 1, 7)]
        for c, w in ((INK, 30), (GALB, 18), (ALB, 6)): d.line(pts, fill=c, width=w, joint="curve")
def srt_t(x): return f"{int(x // 3600):02d}:{int(x // 60 % 60):02d}:{int(x % 60):02d},{int(x % 1 * 1000):03d}"

if __name__ == "__main__":
    cmd, sp = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    if cmd == "voce": fa_voce(sp); sys.exit()
    c = Clip(sp, cmd == "cadre"); print(sp["id"], "durata", round(c.DUR, 2), "tempo", round(c.tempo, 3), "caractere", len(rostit(c.cuv)), [round(x, 2) for x in c.S])
    out = Path(sys.argv[3])
    if cmd == "cadre":
        n = int(sys.argv[4]) if len(sys.argv) > 4 else 18; ts = [(k + .7) * c.DUR / n for k in range(n)]; pl = Image.new("RGB", (6 * 275, -(-n // 6) * 490), "white")
        for k, t in enumerate(ts): pl.paste(c.deseneaza(t).resize((270, 480)), (k % 6 * 275, k // 6 * 490))
        pl.save(out, quality=88); sys.exit()
    if c.DUR > 25.05: sys.exit(f"Prea lung: {c.DUR:.2f} s")
    wav = out.with_suffix(".wav")
    with wave.open(str(wav), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(c.sunet().tobytes())
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-c:v", "libx264", "-crf", "20", "-preset", "medium",
        "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", str(out)], stdin=subprocess.PIPE)
    for k in range(int(c.DUR * FPS)): p.stdin.write(c.deseneaza(k / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; wav.unlink()
    c.deseneaza(sp.get("coperta", 1.5)).save(out.with_suffix(".jpg"), quality=90)
    out.with_suffix(".srt").write_text("".join(f"{k}\n{srt_t(a)} --> {srt_t(b)}\n{x}\n\n" for k, (a, b, x, _, _) in enumerate(c.sub, 1)), encoding="utf-8")
    out.with_suffix(".info.json").write_text(json.dumps({"durata_s": round(c.DUR, 2), "tempo": round(c.tempo, 3)}))
