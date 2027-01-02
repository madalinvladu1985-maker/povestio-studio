"""Povestio - compară vocea randată (transcrierea Whisper) cu textul din spec, cuvânt cu cuvânt.

Cerința lui Mădălin (29.11): atenție la vocile de bărbat, care uneori pronunță greșit.
- voce masculină: ORICE cuvânt înlocuit sau lipsă = clipul nu se publică (se reformulează propoziția și se rerandează);
- voce feminină: cuvintele înlocuite cu încredere mică (p < 0,6) = nu se publică.
- cuvintele cu încredere sub 0,5, chiar dacă par corecte, sunt raportate ca „de ascultat”.
Ieșire: verificari/<id>/comparatie.json
Folosire: python -m povestio.compara_voce <id>
"""
from __future__ import annotations

import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

RAD = Path(__file__).resolve().parent.parent
# cuvinte pe care Whisper le scrie altfel decât textul, fără să fie greșeli de pronunție
IGNORA = {"atentales", "atentalez", "atent", "attent", "ales", "attentales", "atentaales",   # 11.12: „AtentAles” transcris „atentaales” (ortografie)
          "www", "ro", "punct", "usb", "a", "c", "kit", "atom", "atomkit"}


def _norm(w: str) -> str:
    w = unicodedata.normalize("NFKD", w.lower())
    w = "".join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", w)


NUMERE = {"0": "zero", "1": "unu", "2": "doi", "3": "trei", "4": "patru", "5": "cinci", "6": "sase", "7": "sapte",
          "8": "opt", "9": "noua", "10": "zece", "12": "doisprezece", "14": "paisprezece", "15": "cincisprezece", "16": "saisprezece",
          "18": "optsprezece", "20": "douazeci", "24": "douazecisipatru", "30": "treizeci", "36": "treizecisisase", "40": "patruzeci", "45": "patruzecisicinci", "60": "saizeci", "61": "saizecisiunu",
          "48": "patruzecisiopt", "70": "saptezeci", "80": "optzeci", "100": "suta"}


# numere rostite în mai multe cuvinte (textul e scris în litere; Whisper pune cifre)
MULTI = {"2500": ["doi", "mii", "cinci", "sute"], "2400": ["doi", "mii", "patru", "sute"], "125": ["o", "suta", "douazeci", "si", "cinci"],
         "120": ["o", "suta", "douazeci"], "225": ["doi", "sute", "douazeci", "si", "cinci"], "106": ["o", "suta", "sase"],
         "235": ["doi", "sute", "treizeci", "si", "cinci"], "75": ["saptezeci", "si", "cinci"], "1500": ["o", "mie", "cinci", "sute"], "600": ["sase", "sute"],
         "1910": ["o", "mie", "noua", "sute", "zece"], "1908": ["o", "mie", "noua", "sute", "opt"]}   # 01.01.2027: anul rostit în litere, Whisper scrie „1910”
UNIT = {"cm": ["de", "centimetri"], "w": ["de", "wati"], "mm": ["de", "milimetri"], "v": ["de", "volti"], "a": ["de", "amperi"], "g": ["de", "grame"]}   # 07.12: „2A”, „16A”, „600 g” (transcriere)


# forme scrise diferit pentru același număr (Whisper scrie „2” pentru „două”)
ECHIV = {"doua": "doi", "una": "unu", "o": "o", "douasprezece": "doisprezece",
         "l": "il",   # „nu-l” transcris „nu l-…”
         "shuko": "schuko", "suko": "schuko", "schucko": "schuko",   # Whisper scrie „shuko” pentru „Schuko”
         "meet": "mit",
         "gamma": "gama",   # „gama ATOMKIT” — Whisper scrie „gamma” (ortografie, nu pronunție)
         "ti": "iti",   # „îți” rostit legat („birou-ți”), aceeași formă
         "birouului": "biroului",
         "espresor": "espressor",
         "ci": "qi", "chi": "qi", "cii": "qi",
         "suco": "schuko",
         "xa": "za",   # 07.12: „One ZA” transcris „One Xa” (v1 cu același text: „ZA”) — transcriere
         "vati": "wati",
         "x": "pe",
         "iei": "ei",   # 13.12: „iei” și „ei” se rostesc la fel [jej] (ortografie)   # 13.12: „235 pe 75” — Whisper scrie „x” (ortografie)
         "aier": "aer", "aierul": "aerul",
         "castii": "casti",
         "usbe": "usb"}   # 02.01.2027: „u-se-be” transcris „usbe” (ortografie)   # 01.01.2027: „căști” transcris „căștii” de 3 ori (ortografie)   # 11.12: „aer” rostit cu glidă [a.jer], Whisper scrie „aier” (ortografie)   # 07.12: „wați” se rostește „vați” (ortografie)   # 07.12: „Schuko” transcris „șuco”   # 07.12: „Qi” se rostește „ci” (/tʃi/) — Whisper scrie forma românească (ortografie)   # 06.12: ortografie   # 06.12: Whisper dublează „u” (ortografie)


def _cuvinte(text: str):
    text = re.sub(r"(?i)atent\s+ales", "atentales", text)
    # Whisper scrie „nici un” / „nici o” pentru „niciun” / „nicio” — ortografie, nu pronunție
    text = re.sub(r"(?i)\bniciun\b", "nici un", text)
    text = re.sub(r"(?i)\bnicio\b", "nici o", text)
    text = re.sub(r"(?i)\bniciuna\b", "nici una", text)   # 13.12: „Niciuna” transcris „Nici una” (ortografie)
    # „nu-l” / „nu îl” se aud la fel; Whisper scrie „nu îl”
    text = re.sub(r"(?i)\bnu[\s-]+(?:î|i)?l\b", "nu îl", text)
    out = []
    for w in re.split(r"[\s\-.]+", text):
        n = _norm(w)
        if n in MULTI:   # 01.01.2027: „1910” din transcriere = „o mie nouă sute zece” rostit
            out.extend(MULTI[n])
        elif n:
            out.append(ECHIV.get(NUMERE.get(n, n), NUMERE.get(n, n)))
    return out


def _transcriere(cale: Path):
    out = []
    for l in cale.read_text(encoding="utf-8").splitlines():
        if not l.startswith("    "):
            continue
        # 13.12: Whisper desparte „230” și „,5” în cuvinte diferite → le lipește înapoi („230,5”), cu încrederea minimă
        for _ in range(2):
            l = re.sub(r"(\d*0(?:,\d)?)\(([\d.]+),p=([\d.]+)\) ,(\d)\([\d.]+,p=([\d.]+)\)",
                       lambda g: f"{g.group(1)},{g.group(4)}({g.group(2)},p={min(float(g.group(3)), float(g.group(5)))})", l)
        for m in re.finditer(r"(\S+)\(([\d.]+),p=([\d.]+)\)", l):
            for bucata in re.split(r"[\-.]+", m.group(1)):
                n = _norm(bucata)
                if bucata.strip() == "%":   # „3 %” cu procentul separat
                    out.extend([("la", float(m.group(2)), float(m.group(3)), "%"), ("suta", float(m.group(2)), float(m.group(3)), "%")])
                    continue
                if n in ("niciun", "nicio"):   # textul e normalizat la „nici un” / „nici o”
                    out.extend([("nici", float(m.group(2)), float(m.group(3)), bucata), (n[4:], float(m.group(2)), float(m.group(3)), bucata)])
                    continue
                # 13.12: „două sute treizeci și cinci pe șaptezeci și cinci” → Whisper „230,5 x 70,5”; „douăzeci și șase și jumătate” → „20,6,5”
                # (zecile + „,” + unitățile, opțional „,5” = „și jumătate”) — transcriere, nu pronunție
                mz = re.fullmatch(r"(\d*0),(\d)(,5)?", bucata.strip(",;:!?"))
                if mz and mz.group(2) != "0":
                    tot = int(mz.group(1)) + int(mz.group(2)); z, u = str(tot - tot % 10), str(tot % 10)
                    nr = MULTI.get(str(tot)) or ([NUMERE[z], "si", NUMERE[u]] if tot < 100 and z in NUMERE and u in NUMERE else None)
                    if nr:
                        out.extend((w_, float(m.group(2)), float(m.group(3)), str(tot)) for w_ in nr + (["si", "jumatate"] if mz.group(3) else []))
                        continue
                mw = re.fullmatch(r"(\d+)(w|mm|v|a|g|cm)?", n)
                if mw and (mw.group(1) in MULTI or (mw.group(2) and mw.group(1) in NUMERE)):
                    # Whisper scrie cifre + unitate („2500W”, „120 mm”) pentru numere rostite în cuvinte — transcriere, nu pronunție
                    t, p_ = float(m.group(2)), float(m.group(3))
                    nr = MULTI.get(mw.group(1)) or [NUMERE[mw.group(1)]]
                    u = UNIT.get(mw.group(2) or "", [])
                    if u and 1 <= int(mw.group(1)) % 100 <= 19:   # în română: „cincisprezece wați”, dar „douăzeci DE wați”
                        u = u[1:]
                    out.extend((w_, t, p_, bucata) for w_ in nr + u)
                    continue
                if n in UNIT and (n not in ("a", "g") or (out and re.fullmatch(r"\d+", _norm(out[-1][3])))):   # unitatea scrisă separat („120 mm”, „15 W”)
                    u = UNIT[n]
                    if out and re.fullmatch(r"\d+", _norm(out[-1][3])) and 1 <= int(_norm(out[-1][3])) % 100 <= 19:
                        u = u[1:]   # „cincisprezece wați”, fără „de”
                    out.extend((w_, float(m.group(2)), float(m.group(3)), bucata) for w_ in u)
                    continue
                mo = re.fullmatch(r"a([2-6])", n)
                if mo:   # 14.12: „a patra” (ordinal) transcris „A4” — transcriere, nu pronunție
                    t, p_ = float(m.group(2)), float(m.group(3))
                    ordv = {"2": "doi", "3": "treia", "4": "patra", "5": "cincea", "6": "sasea"}[mo.group(1)]
                    out.extend([("a", t, p_, bucata), (ordv, t, p_, bucata)])
                    continue
                if n:
                    cuv = ECHIV.get(NUMERE.get(n, n), NUMERE.get(n, n))
                    out.append((cuv, float(m.group(2)), float(m.group(3)), bucata))
                    if "%" in bucata:   # Whisper scrie „3%” pentru „trei la sută” — nu e greșeală de pronunție
                        out.extend([("la", float(m.group(2)), float(m.group(3)), "%"), ("suta", float(m.group(2)), float(m.group(3)), "%")])
    # 06.12: „un metru și optzeci” — Whisper scrie „1 ,80 m” (transcriere, nu pronunție)
    # 06.12: „un metru și jumătate” → „1 ,5 m” (la fel)
    for zec, cuv in (("80", "optzeci"), ("8", "optzeci"), ("5", "jumatate")):
        for i in range(len(out) - 2):
            if [_norm(x[3]) for x in out[i:i + 3]] in (["1", zec, "m"], ["1", zec, "metri"]):
                t, p_ = out[i][1], min(x[2] for x in out[i:i + 3])
                out[i:i + 3] = [(w_, t, p_, out[i + 1][3]) for w_ in ["un", "metru", "si", cuv]]
                break
    # 13.12: „doi metri și jumătate” → Whisper „2.5 m” (punctul desparte în „2”, „5”, „m”) — transcriere, nu pronunție
    for i in range(len(out) - 2):
        a = _norm(out[i][3])
        if a in NUMERE and a not in ("0", "1") and [_norm(x[3]) for x in out[i + 1:i + 3]] in (["5", "m"], ["5", "metri"]):
            t, p_ = out[i][1], min(x[2] for x in out[i:i + 3])
            out[i:i + 3] = [(w_, t, p_, out[i + 1][3]) for w_ in [NUMERE[a], "metri", "si", "jumatate"]]
            break
    return out


def _spec(id_: str):
    for f in sorted((RAD / "clipuri").glob(f"*/{id_}.json")):
        return json.loads(f.read_text())
    return None


def compara(id_: str):
    sp = _spec(id_)
    tr_cale = RAD / "verificari" / id_ / "transcriere.txt"
    if not sp or not tr_cale.exists():
        return None
    br = json.loads((RAD / "brands" / sp.get("brand", "atentales") / "brand.json").read_text())
    masculine = {v["id"] for v in br["voce"]["voci_masculine"]}
    # numele brandului și rostirile lui (ex. „Cla step punct ro”) nu sunt greșeli de pronunție
    for t in [br.get("nume", ""), br.get("domeniu", ""), br.get("domeniu_public", "")] + list(br.get("pronuntii", {}).values()):
        IGNORA.update(_cuvinte(t))
    IGNORA.update(_cuvinte(re.sub(r"[.\s]+", "", br.get("domeniu", ""))))
    masc = sp.get("voce_id") in masculine
    asteptat = _cuvinte(" ".join(sc.get("voce", "") for sc in sp.get("scene", [])))
    auzit = _transcriere(tr_cale)
    a_cuv = [x[0] for x in auzit]
    probleme, de_ascultat = [], []
    sm = difflib.SequenceMatcher(a=asteptat, b=a_cuv, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for j in range(j1, j2):
                if auzit[j][2] < 0.5 and auzit[j][0] not in IGNORA:
                    de_ascultat.append({"cuvant": auzit[j][3], "secunda": auzit[j][1], "p": auzit[j][2]})
            continue
        scris = [w for w in asteptat[i1:i2] if w not in IGNORA]
        spus = [auzit[j] for j in range(j1, j2) if auzit[j][0] not in IGNORA]
        if not scris and not spus:
            continue
        p_min = min([x[2] for x in spus], default=0.0)
        lipsa_reala = not spus and any(len(w) >= 3 for w in scris)
        grav = masc or (spus and p_min < 0.6) or lipsa_reala
        # 02.12: la clipurile-listă („Trei. … Doi. … Unu.”) Whisper inventează numerotarea segmentelor („2.” cu p≈0)
        # — o cifră în plus, fără nimic scris în loc și cu încredere aproape zero, e doar transcriere
        if not scris and spus and all(re.fullmatch(r"\d+\.?", x[3]) and x[2] < 0.1 for x in spus):
            grav = False
        # 02.12 seara: tot la clipurile-listă, Whisper pune „3.” lipit de cuvântul următor (34,34 s → „Trimite” la 34,46 s):
        # o cifră în plus care „durează” sub 0,25 s n-a fost rostită (ar fi „trei” / „doi”) → doar transcriere
        if (not scris and spus and j2 < len(auzit) and all(re.fullmatch(r"\d+\.?", x[3]) for x in spus)
                and auzit[j2][1] - spus[0][1] < 0.25):
            grav = False
        # 06.12: „încap” transcris „în cap” — aceleași sunete, alt fel de scriere
        if scris and spus and "".join(scris) == "".join(x[0] for x in spus):
            grav = False
        # 06.12: la finalul fișierului (după logo, în liniște) Whisper inventează „Vă mulțumim pentru vizionare.” — nimic rostit
        if not scris and spus and {x[0] for x in spus} <= {"va", "multumim", "multumesc", "frumos", "pentru", "vizionare"}:  # 13.12: și „Vă mulțumesc frumos pentru vizionare!”
            grav = False
        probleme.append({"scris": " ".join(asteptat[i1:i2]), "auzit": " ".join(x[3] for x in spus),
                         "secunda": spus[0][1] if spus else (auzit[j1 - 1][1] if j1 else 0), "p_min": round(p_min, 2),
                         "blocheaza": grav})
    rez = {"id": id_, "voce_id": sp.get("voce_id"), "voce_masculina": masc,
           "potrivire": round(sm.ratio(), 3), "probleme": probleme, "de_ascultat": de_ascultat,
           "verdict": "respins" if any(p["blocheaza"] for p in probleme) else ("de_ascultat" if de_ascultat else "ok")}
    (RAD / "verificari" / id_ / "comparatie.json").write_text(json.dumps(rez, ensure_ascii=False, indent=1), encoding="utf-8")
    return rez


if __name__ == "__main__":
    for x in sys.argv[1:]:
        print(json.dumps(compara(x), ensure_ascii=False, indent=1))
