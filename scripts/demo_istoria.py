"""Demo formatul „istoria lucrurilor” (17.12.2026): povestitorul-priză (personaj original), ritm alert, max. 25 s.
Folosire: python scripts/demo_istoria.py <iesire.mp4> [secunda ...]  (cu secunde = doar cadre de verificare)"""
import math, random, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

RAD = Path(__file__).resolve().parent.parent; D = RAD / "verificari/demo/istoria_prizei"
W, H, FPS, SR = 1080, 1920, 30, 44100
INK = (24, 20, 22); GALB = (255, 214, 10); ROSU = (230, 50, 40); CREM = (250, 244, 232); TEAL = (18, 150, 140)

def font(px, w="Black"):
    f = ImageFont.truetype(str(RAD / "fonts/Nunito-Variable.ttf"), px); f.set_variation_by_axes([1000 if w == "Black" else 800]); return f

# ---------- voce ----------
TXT = ["Băi! Priza ta are *O SUTĂ DE ANI!*", "Și tu *HABAR N-AI!*", "Germania, *anii '20.*", "Scoteai fierul din priză și *TE CURENTAI!*",
       "Apare Albert și pune *două cleme de metal.*", "*UITĂ-TE* la ele!", "După o sută de ani, *TU CE FACI?*", "Te târăști sub birou după *PRELUNGITOR!*",
       "Băi, priza *A EVOLUAT!*", "*APEȘI.* Urcă din blat!", "Trei prize. USB. *Încărcare fără fir.*", "Gata? *DISPARE!*", "Alege priza ascunsă pe *AtentAles.ro*"]
LENT = {1, 5, 7, 9, 11}
PAUZA = {0: .04, 1: .16, 3: .12, 5: .12, 7: .16, 8: .05, 11: .12}

def voce():
    out, t, seg = [], 0.05, []
    for i in range(13):
        w = wave.open(str(D / f"voce_{i + (13 if i in LENT else 0):02d}.wav")); sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
        k = np.where(abs(a) > .015)[0]; a = a[max(0, k[0] - 200):k[-1] + 500]
        # pauzele interioare > 0,10 s se scurtează la 0,10 s
        env = np.convolve(abs(a), np.ones(400) / 400, "same") < .006; keep = np.ones(len(a), bool); s = None
        for j, v in enumerate(np.append(env, False)):
            if v and s is None: s = j
            if not v and s is not None:
                if j - s > .10 * sr: keep[s + int(.10 * sr):j] = False
                s = None
        a = a[keep]
        a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        a = a / (np.sqrt(np.mean(a ** 2)) + 1e-9) * .2
        seg.append((t, t + len(a) / SR)); out.append((t, a)); t += len(a) / SR + PAUZA.get(i, .05)
    v = np.zeros(int((t + .35) * SR))
    for s, a in out: v[int(s * SR):int(s * SR) + len(a)] += a
    return v, seg

V, SEG = voce(); DUR = len(V) / SR
def st(i): return SEG[i][0]

def agresiv(v):
    """Voce mai groasă și mai răstită: ton coborât, compresie, saturație, prezență (ffmpeg)."""
    raw = (np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes(); k = .93
    f = (f"asetrate={int(SR*k)},aresample={SR},atempo={1/k:.5f},highpass=f=95,acompressor=threshold=0.08:ratio=6:attack=3:release=60:makeup=3,"
         "asoftclip=type=tanh:threshold=0.6,equalizer=f=180:t=q:w=1:g=3,equalizer=f=3000:t=q:w=1:g=5,lowpass=f=9500,aecho=0.9:0.5:38:0.12,alimiter=limit=0.9")
    o = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                       input=raw, capture_output=True, check=True).stdout
    o = np.frombuffer(o, np.int16) / 32768
    return np.pad(o, (0, max(0, len(v) - len(o))))[:len(v)]

def sunet():
    v = agresiv(V); n = len(v); m = np.zeros(n); rg = np.random.default_rng(4)
    def pune(s, a, g):
        i = int(s * SR); a = a[:max(0, n - i)]; m[i:i + len(a)] += a * g
    tt = lambda d: np.arange(int(d * SR)) / SR
    kick = np.sin(2 * np.pi * (45 * tt(.25) + 60 * (1 - np.exp(-tt(.25) * 30)) / 30)) * np.exp(-tt(.25) * 14)
    hat = rg.normal(size=int(.04 * SR)) * np.exp(-tt(.04) * 90)
    clap = rg.normal(size=int(.12 * SR)) * np.exp(-tt(.12) * 35)
    b = 60 / 132; note = [40, 40, 43, 40, 46, 45, 43, 38]; k = 0; s = 0
    while s < DUR:                       # bază ritmică originală, jucăușă
        pune(s, kick, .34); pune(s + b / 2, hat, .05)
        if k % 2: pune(s, clap, .07)
        f = 440 * 2 ** ((note[k % 8] - 69) / 12); x = tt(b * .8); pune(s, np.tanh(3 * np.sin(2 * np.pi * f * x)) * np.exp(-x * 6), .12)
        g = f * 4; x = tt(.12); pune(s + b / 2, np.sign(np.sin(2 * np.pi * g * x)) * np.exp(-x * 28), .025)
        s += b; k += 1
    env = np.convolve(abs(v), np.ones(4000) / 4000, "same"); m *= 1 - .55 * np.clip(env / .12, 0, 1)
    x = tt(.28); whoosh = rg.normal(size=len(x)) * np.sin(np.pi * x / .28) ** 2
    whoosh = np.convolve(whoosh, np.ones(12) / 12, "same")
    for i in (2, 4, 5, 6, 7, 8, 9, 10, 11, 12): pune(st(i) - .14, whoosh, .35)
    boom = np.sin(2 * np.pi * 52 * tt(.5)) * np.exp(-tt(.5) * 8)
    for q in (st(0), T_SUTA, st(1), st(8) + .5, st(11) + .6): pune(q, boom, .55)
    x = tt(.75); bz = np.sign(np.sin(2 * np.pi * 100 * x)) * (rg.random(len(x)) > .35) * np.exp(-x * 2); pune(T_BZZ, bz, .16)
    x = tt(.16); pune(T_URCA, np.sin(2 * np.pi * (300 * x + 2600 * x * x)) * np.exp(-x * 8), .3)
    x = tt(.9); pune(st(12), (np.sin(2 * np.pi * 1318 * x) + .6 * np.sin(2 * np.pi * 1976 * x)) * np.exp(-x * 6), .12)
    mix = np.tanh((v * 1.0 + m) * 1.05); mix[-int(.15 * SR):] *= np.linspace(1, 0, int(.15 * SR))
    return (mix * .92 * 32767).astype(np.int16)

T_SUTA = st(0) + .5 * (SEG[0][1] - st(0)); T_BZZ = st(3) + .62 * (SEG[3][1] - st(3)); T_URCA = st(9) + .42 * (SEG[9][1] - st(9))
ENV = np.convolve(abs(V), np.ones(1500) / 1500, "same"); ENV /= np.percentile(ENV, 97)
def gura(t): return float(np.clip(ENV[min(len(ENV) - 1, int(t * SR))], 0, 1))

# ---------- personajul: o priză nervoasă ----------
_pc = {}
def personaj(g, clipit=False, deget=True, fata=True):
    g = round(g * 6) / 6; key = (g, clipit, deget, fata)
    if key in _pc: return _pc[key]
    S = 2; im = Image.new("RGBA", (1000 * S, 1100 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def P(*a): return [x * S for x in a]
    def linie(pts, c, w):
        d.line([(x * S, y * S) for x, y in pts], fill=c, width=w * S, joint="curve")
        for x, y in (pts[0], pts[-1]): d.ellipse(P(x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=c)
    def arc(p0, p1, p2): return [((1-u)**2*p0[0]+2*u*(1-u)*p1[0]+u*u*p2[0], (1-u)**2*p0[1]+2*u*(1-u)*p1[1]+u*u*p2[1]) for u in np.linspace(0, 1, 24)]
    if deget:                                     # brațe = cabluri
        for pts in (arc((200, 720), (40, 800), (70, 560)), arc((800, 720), (960, 860), (900, 930))):
            linie(pts, INK, 44); linie(pts, (70, 66, 72), 26)
        d.rounded_rectangle(P(14, 430, 140, 560), 50 * S, fill=(255, 255, 255), outline=INK, width=9 * S)  # pumn
        for x in (46, 78, 108): d.line(P(x, 440, x, 490), fill=INK, width=6 * S)
        d.rounded_rectangle(P(845, 900, 960, 1010), 46 * S, fill=(255, 255, 255), outline=INK, width=9 * S)
    d.rounded_rectangle(P(150, 170, 850, 1010), 110 * S, fill=(214, 206, 194), outline=INK, width=14 * S)
    d.rounded_rectangle(P(150, 150, 850, 980), 110 * S, fill=CREM, outline=INK, width=14 * S)
    d.ellipse(P(215, 235, 785, 895), fill=(206, 197, 184), outline=INK, width=12 * S)
    d.ellipse(P(240, 270, 760, 880), fill=(228, 220, 208))
    for y in (215, 862):                          # clemele de metal
        d.rounded_rectangle(P(445, y, 555, y + 62), 12 * S, fill=(196, 202, 210), outline=INK, width=9 * S)
        d.rectangle(P(465, y + 14, 535, y + 24), fill=(240, 244, 248))
    if fata:
        for x in (390, 610):
            if clipit: linie([(x - 70, 500), (x, 520), (x + 70, 500)], INK, 14)
            else:
                d.ellipse(P(x - 82, 415, x + 82, 595), fill=(255, 255, 255), outline=INK, width=10 * S)
                d.ellipse(P(x - 30, 480, x + 30, 548), fill=INK); d.ellipse(P(x - 4, 490, x + 18, 512), fill=(255, 255, 255))
        dy = -14 * g
        d.polygon([(a * S, (b + dy) * S) for a, b in ((285, 350), (300, 318), (492, 428), (478, 470))], fill=INK)
        d.polygon([(a * S, (b + dy) * S) for a, b in ((715, 350), (700, 318), (508, 428), (522, 470))], fill=INK)
        h = 26 + 170 * g; y0, w = 655, 150 + 25 * g
        d.rounded_rectangle(P(500 - w, y0, 500 + w, y0 + h), min(60, h / 2) * S, fill=(110, 16, 22), outline=INK, width=11 * S)
        if g > .25:
            d.rounded_rectangle(P(500 - w + 22, y0 + 8, 500 + w - 22, y0 + 8 + 34), 10 * S, fill=(255, 255, 255))
            d.ellipse(P(430, y0 + h * .62, 570, y0 + h * 1.0 - 8), fill=(228, 84, 84))
    else:
        for x in (385, 615): d.ellipse(P(x - 36, 520, x + 36, 592), fill=INK)
    im = im.resize((1000, 1100), Image.LANCZOS); _pc[key] = im; return im

def pune_rot(fr, im, cx, cy, sc, rot=0):
    w, h = im.size; im = im.resize((max(1, int(w * sc)), max(1, int(h * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    fr.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)

# ---------- fundaluri ----------
_raze = {}
def raze(c1, c2, t):
    if (c1, c2) not in _raze:
        n = 2300; im = Image.new("RGB", (n, n), c1); d = ImageDraw.Draw(im)
        for k in range(12): d.pieslice((-900, -900, n + 900, n + 900), k * 30, k * 30 + 15, fill=c2)
        _raze[(c1, c2)] = im
    im = _raze[(c1, c2)].rotate(t * 22, Image.NEAREST); o = 2300 // 2
    return im.crop((o - 540, o - 960, o + 540, o + 960))

_im = {}
def img(n, gri=False):
    if (n, gri) not in _im:
        im = Image.open(D / n).convert("RGB")
        if n == "img_fier2.jpg":      # acoperă priza americană și textul stâlcit din ilustrația generată
            d = ImageDraw.Draw(im); d.rectangle((62, 412, 112, 530), fill=(150, 152, 162)); d.polygon([(352, 606), (432, 600), (426, 634), (350, 660)], fill=(62, 140, 134))
            d.ellipse((56, 420, 112, 496), fill=(225, 222, 214), outline=INK, width=4)
            for x in (74, 94): d.ellipse((x - 4, 454, x + 4, 464), fill=INK)
        if gri:
            g = np.asarray(im.convert("L")).astype(float)[..., None]; im = Image.fromarray(np.clip(g * np.array([1.05, .92, .70]) + 8, 0, 255).astype(np.uint8))
        _im[(n, gri)] = im
    return _im[(n, gri)]

def cadru(im, cx, cy, lat):
    """Decupaj 9:16 centrat pe (cx, cy) = fracții, lățimea 'lat' = fracție din lățimea pozei."""
    w = im.width * lat; h = w * H / W
    if h > im.height: h = im.height; w = h * W / H
    x = min(max(cx * im.width - w / 2, 0), im.width - w); y = min(max(cy * im.height - h / 2, 0), im.height - h)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))

def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def pop(u):
    u = min(1, max(0, u)); return 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2

def text(fr, s, cx, y, px, c=(255, 255, 255), sc=1.0, rot=0, lat=730, fond=None):
    f = font(px)
    while f.getlength(s) > lat: px -= 3; f = font(px)
    b = f.getbbox(s, stroke_width=px // 8); p = 26
    im = Image.new("RGBA", (b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if fond: d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 26, fill=fond, outline=INK, width=8)
    d.text((p - b[0], p - b[1]), s, font=f, fill=c, stroke_width=0 if fond else px // 8, stroke_fill=INK)
    if sc > .02: pune_rot(fr, im, cx, y, sc, rot)

def fulger(fr, t, x0, y0, x1, y1, n=3):
    d = ImageDraw.Draw(fr); r = random.Random(int(t * 15))
    for _ in range(n):
        pts = [(x0 + (x1 - x0) * u + r.uniform(-70, 70) * (0 < u < 1), y0 + (y1 - y0) * u + r.uniform(-70, 70) * (0 < u < 1)) for u in np.linspace(0, 1, 7)]
        d.line(pts, fill=INK, width=30, joint="curve"); d.line(pts, fill=GALB, width=18, joint="curve"); d.line(pts, fill=(255, 255, 255), width=6, joint="curve")

def explozie(fr, cx, cy, r, t, c=GALB):
    rr = random.Random(int(t * 12)); d = ImageDraw.Draw(fr); p = []
    for k in range(26):
        a = k * math.pi / 13; q = r * (1 if k % 2 else .6) * rr.uniform(.88, 1.1); p.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    d.polygon(p, fill=c); d.line(p + [p[0], p[1]], fill=INK, width=10, joint="curve")

_sub = []
for i, s in enumerate(TXT):                      # subtitrare: 1–3 cuvinte odată, sincronizate pe propoziție
    ac, w = False, []
    for x in s.split():
        a0 = ac or x.startswith("*"); ac = a0 and not x.endswith("*"); w.append((x.replace("*", ""), a0))
    gr, cur = [], []
    for x in w:
        if cur and (len(" ".join(q[0] for q in cur + [x])) > 15 or cur[-1][1] != x[1]): gr.append(cur); cur = []
        cur.append(x)
    gr.append(cur); tot = sum(len(" ".join(q[0] for q in g)) + 1 for g in gr); a, b = SEG[i]; acc = 0
    for g in gr:
        tx = " ".join(q[0] for q in g); t0 = a + (b - a) * acc / tot; acc += len(tx) + 1
        _sub.append((t0, tx, g[0][1]))

def vorbitor(fr, t, cx, cy, sc, rot=0):
    g = gura(t); pune_rot(fr, personaj(g, clipit=(t % 2.3) < .08), cx + 5 * math.sin(t * 31) * g, cy - 22 * g, sc * (1 + .03 * g), rot + 3 * math.sin(t * 9))

def deseneaza(t):
    i = max(k for k in range(13) if k == 0 or t >= st(k) - .04); u = t - st(i); dur = SEG[i][1] - st(i)
    if i == 0:
        fr = raze((226, 60, 40), (245, 92, 48), t)
        if t < T_SUTA: vorbitor(fr, t, 495, 1000, .86 + .25 * ease(u / .5))
        else:
            z = t - T_SUTA; vorbitor(fr, t, 495, 1090, .88, -4); text(fr, "100 DE ANI", 515, 440, 190, GALB, 2.2 - 1.2 * ease(z / .18), -5, 780)
    elif i == 1:
        fr = raze((255, 196, 0), (255, 222, 60), t); vorbitor(fr, t, 495, 960, 1.28 + .1 * ease(u / .4), 5)
    elif i == 2:
        fr = cadru(img("img_fier2.jpg", True), .5, .45, 1 - .12 * u / dur); text(fr, "GERMANIA, 1926", 500, 400, 120, INK, pop(u / .22), -4, 720, (245, 226, 180))
    elif i == 3:
        z = t - T_BZZ; fr = cadru(img("img_fier2.jpg"), .5 - .1 * ease(u), .42, .88 - (.22 * ease(z / .2) if z > 0 else 0))
        if z > 0:
            if int(t * 15) % 3 == 0: fr = ImageEnhance.Brightness(fr).enhance(1.5)
            explozie(fr, 190, 830, 230, t); fulger(fr, t, 190, 830, 760, 620); fulger(fr, t, 190, 830, 640, 1250, 2)
            text(fr, "BZZZT!", 500, 430, 210, GALB, pop(z / .18) * (1 + .05 * math.sin(t * 60)), -7, 760)
        else: explozie(fr, 190, 830, 120, t, (255, 255, 255))
    elif i == 4:
        l = 1 - .1 * u / dur; fr = cadru(img("img_albert1.jpg"), .5, .4, l)
        # discul din mână se acoperă cu priza noastră desenată (două găuri + cleme)
        im = img("img_albert1.jpg"); w = im.width * l; h = w * H / W
        if h > im.height: h = im.height; w = h * W / H
        x0 = min(max(.5 * im.width - w / 2, 0), im.width - w); y0 = min(max(.4 * im.height - h / 2, 0), im.height - h); k = W / w
        pr = personaj(0, False, False, False).crop((205, 225, 795, 905)); m = Image.new("L", pr.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 589, 679), fill=255)
        pr = Image.composite(pr, Image.new("RGBA", pr.size, (0, 0, 0, 0)), m).resize((590, 590))
        pune_rot(fr, pr, (.243 * im.width - x0) * k, (.291 * im.height - y0) * k, .40 * k / 1.43 + .05 * pop(u / .3) if u > .3 else .40 * k / 1.43)
        text(fr, "ALBERT BÜTTNER", 500, 1270, 86, (255, 255, 255), pop((u - .15) / .2), -3, 700, ROSU)
    elif i == 5:
        fr = raze((20, 120, 130), (28, 150, 158), t); pune_rot(fr, personaj(0, False, False, False), 495, 900, 1.0 + .12 * ease(u / .3))
        d = ImageDraw.Draw(fr); r = 92 + 10 * math.sin(t * 20)
        for y in (578, 1262):
            d.ellipse((495 - r * 1.25, y - r, 495 + r * 1.25, y + r), outline=ROSU, width=18)
        text(fr, "ALEA!", 500, 375, 170, GALB, pop(u / .18), -6)
    elif i == 6:
        fr = raze((226, 60, 40), (245, 92, 48), t); vorbitor(fr, t, 495, 960, .95 + .45 * ease(u / dur), -5)
    elif i == 7:
        if u < dur * .5: fr = cadru(img("img_birou1.jpg"), .55, .62, .95 - .2 * u)
        else: fr = cadru(img("img_birou2.jpg"), .5, .4, .95 - .25 * (u - dur * .5))
        if u > dur * .5: text(fr, "SERIOS?!", 500, 420, 170, GALB, pop((u - dur * .5) / .18), -6)
    elif i == 8:
        fr = raze((18, 130, 124), (24, 160, 150), t); vorbitor(fr, t, 495, 980, .9 + .2 * ease(u / .3), 4)
    elif i == 9:
        z = ease((t - T_URCA + .12) / .3); fr = cadru(img("poza_1.jpg"), .25 + .31 * z, .76 - .26 * z, .40 + .06 * z)
        if t < T_URCA: text(fr, "APASĂ", 500, 420, 170, GALB, pop(u / .18), -5)
    elif i == 10:
        fr = cadru(img("poza_2.jpg"), .52, .62, .46 - .03 * u)
        for k, (s, c) in enumerate((("3 PRIZE", ROSU), ("USB-A + USB-C", TEAL), ("WIRELESS 15 W", INK))):
            q = u - dur * (0, .3, .55)[k]
            if q > 0: text(fr, s, 495 + 500 * (1 - ease(q / .2)), 345 + k * 135, 78, (255, 255, 255), 1, 0, 600, c)
    elif i == 11:
        z = ease((u - .45 * dur) / .25); fr = cadru(img("poza_1.jpg"), .56 - .30 * z, .50 + .30 * z, .46 - .08 * z)
        if u > .5 * dur: text(fr, "PUF!", 500, 430, 190, GALB, pop((u - .5 * dur) / .18), -6)
    else:
        fr = raze((255, 196, 0), (255, 222, 60), t); d = ImageDraw.Draw(fr); a = pop(u / .3)
        c = img("poza_1.jpg").crop((330, 230, 1250, 1060)); s = 700 / c.width; c = c.resize((700, int(c.height * s)))
        card = Image.new("RGBA", (740, c.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(card).rounded_rectangle((0, 0, 739, c.height + 39), 46, fill=INK)
        m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width, c.height), 34, fill=255); card.paste(c, (20, 20), m)
        text(fr, "Alege priza ascunsă", 515, 370, 120, (255, 255, 255), pop(u / .2), -2, 760)
        pune_rot(fr, card, 495, 790, a, 1.5)
        vorbitor(fr, t, 845, 1745, .46, 8)
        text(fr, "pe AtentAles.ro", 495, 1245, 110, (255, 255, 255), pop((u - .2) / .25) * (1 + .03 * math.sin(t * 9)), 0, 620, ROSU)
    if i != 12:
        q = [x for x in _sub if x[0] <= t]
        if q:
            t0, s, ac = q[-1]; text(fr, s, 495, 1480, 104, GALB if ac else (255, 255, 255), .82 + .18 * pop((t - t0) / .12), 0, 720)
    for q in (T_SUTA, st(1), T_BZZ, st(8)):      # zguduitură
        if 0 <= t - q < .35:
            z = 24 * (1 - (t - q) / .35); fr = fr.transform((W, H), Image.AFFINE, (.96, 0, 22 + z * math.sin(t * 90), 0, .96, 38 + z * math.cos(t * 77)), Image.BILINEAR); break
    if 0 <= u < .07 and i > 1: fr = Image.blend(fr, Image.new("RGB", (W, H), (255, 255, 255)), .6)
    d = ImageDraw.Draw(fr, "RGBA"); f = font(26, "x"); d.rounded_rectangle((716, 284, 950, 324), 18, fill=(0, 0, 0, 120)); d.text((833, 303), "Realizat cu AI", font=f, fill=(255, 255, 255), anchor="mm")
    return fr

if __name__ == "__main__":
    out = sys.argv[1]; print("durata", round(DUR, 2), [round(a, 2) for a, _ in SEG])
    if len(sys.argv) > 2:
        c = Image.new("RGB", (275 * len(sys.argv[2:]), 480))
        for k, s in enumerate(sys.argv[2:]): c.paste(deseneaza(float(s)).resize((270, 480)), (275 * k, 0))
        c.save(out); sys.exit()
    wav = out + ".wav"; a = sunet()
    with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
        "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)): p.stdin.write(deseneaza(k / FPS).tobytes())
    p.stdin.close(); p.wait(); Path(wav).unlink()
