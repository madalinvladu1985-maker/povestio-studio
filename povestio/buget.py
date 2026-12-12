"""Povestio - bugetul de credite de voce pe toata luna.

Ideea: creditele ElevenLabs ramase se impart la clipurile ramase pana la resetare,
cu 10% rezerva. Fiecare slot primeste o tinta de lungime ALEATORIE (dar fixa pentru acel
slot, deci reproductibila), ca durata clipurilor sa varieze pe toata luna, nu sa scada spre final.
Bugetul se recalculeaza zilnic din soldul real, deci se autocorecteaza.
"""
from __future__ import annotations

import json
import random
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

BRAND = __import__("os").environ.get("POVESTIO_BRAND", "atentales")
RAD = Path(__file__).resolve().parent.parent
PREFIX = json.loads((RAD / "brands" / BRAND / "brand.json").read_text()).get("prefix_id", "AA")
# Programul aprobat de Madalin pe 29.11: 10 clipuri/zi intre 07:00 si 20:30 (prizele la 08:30, 13:00, 18:30)
SLOTURI = ["07:00", "08:30", "10:00", "11:30", "13:00", "14:00", "15:30", "17:00", "18:30", "20:30"]
_RENUNTA_IN_ORDINE = ["14:00", "11:30", "15:30", "08:30", "10:00", "13:00", "18:30"]   # cand trebuie mai putine clipuri
SLOTURI_PE_NUMAR = {n: [s for s in SLOTURI if s not in _RENUNTA_IN_ORDINE[:len(SLOTURI) - n]] for n in range(3, len(SLOTURI) + 1)}
SLOTURI_PRIZE = ["08:30", "13:00", "18:30"]
MAX_CLIPURI = len(SLOTURI)
MIN_CLIPURI = 3                 # acordul lui Madalin (28.11): se poate cobori pana la 3 clipuri/zi ca sa ajunga creditele
# alt brand (ex. KLASTEP) isi poate defini propriul program in brand.json -> "program"
_PROG = json.loads((RAD / "brands" / BRAND / "brand.json").read_text()).get("program")
TIPURI_SLOT = {}
if _PROG:
    SLOTURI = list(_PROG["sloturi"])
    MAX_CLIPURI = len(SLOTURI)
    MIN_CLIPURI = int(_PROG.get("minim", 1))
    _ordine = list(_PROG.get("renunta_in_ordine", SLOTURI[::-1]))
    SLOTURI_PE_NUMAR = {n: [x for x in SLOTURI if x not in _ordine[:len(SLOTURI) - n]] for n in range(MIN_CLIPURI, len(SLOTURI) + 1)}
    SLOTURI_PRIZE = []
    TIPURI_SLOT = dict(_PROG.get("tipuri", {}))
CAR_CONFORT = 420               # sub media asta pe clip, mai bine mai putine clipuri (minimum 3) decat sa depasim bugetul


def _zi_incompleta(zi: date) -> bool:
    """Ieri s-au facut mai putine clipuri decat sloturi planificate -> semn ca s-a atins limita Claude."""
    d = RAD / "clipuri" / zi.isoformat()
    if not d.exists():
        return False
    plan = d / "numar_clipuri.txt"
    n_plan = int(plan.read_text().strip()) if plan.exists() else len(SLOTURI)
    if not any(d.glob(f"{PREFIX}_*.json")):
        return False          # brandul n-a avut clipuri în ziua aceea (ex. prima zi a unui brand nou)
    gata = sum(1 for f in d.glob(f"{PREFIX}_*.json") if (RAD / "publicat" / f.name).exists())
    return gata < n_plan
CREDIT_PE_CARACTER = 1.0        # eleven_multilingual_v2 (voci românești, din 30.11 seara)
CARACTERE_PE_SECUNDA = 16       # masurat pe vocea Corina (355 caractere ~ 22 s voce)
MIN_CAR, MAX_CAR = 470, 620     # aprobat 29.11: clipuri de 35-45 s (~29-38 s de voce + finalul de studio + logo)
MEDIE_OPTIMA_CAR = 560          # ~35 s de voce -> clip de ~40 s
REZERVA = 0.10


def _consum_luna(zi: date):
    """Credite consumate in luna calendaristica a zilei, din clipurile randate (spec + manifest)."""
    from povestio.voce import pentru_voce
    brand = json.loads((RAD / "brands" / BRAND / "brand.json").read_text())
    tot = 0
    for d in (RAD / "clipuri").glob(f"{zi.year:04d}-{zi.month:02d}-*"):
        for f in d.glob(f"{PREFIX}_*.json"):
            if not (RAD / "publicat" / f.name).exists():
                continue
            try:
                sc = json.loads(f.read_text()).get("scene", [])
            except Exception:
                continue
            tot += sum(len(pentru_voce(x.get("voce", ""), brand)) for x in sc) * CREDIT_PE_CARACTER
    # rerandari si teste: +15%
    return int(tot * 1.15)


def _sold():
    """Soldul real scris de workflow (publicat/elevenlabs.json); altfel valorile din brand."""
    f = RAD / "publicat" / "elevenlabs.json"
    if f.exists():
        d = json.loads(f.read_text())
        ramase = d["character_limit"] - d["character_count"]
        reset = datetime.fromtimestamp(d["next_character_count_reset_unix"], timezone.utc).date()
        return ramase, reset, "elevenlabs"
    b = json.loads((RAD / "brands" / BRAND / "brand.json").read_text())
    azi = date.today()
    sm = b["voce"].get("sold_manual")
    if sm:  # soldul spus de Madalin (ex. 29.11: 77.000 de credite) minus ce s-a randat de atunci
        d0 = date.fromisoformat(sm["data"])
        orizont = d0 + timedelta(days=int(sm.get("orizont_zile", 30)))
        return int(sm["credite"]) - _consum_de_la(d0), orizont, f"sold spus de Mădălin pe {sm['data']}, minus consumul de atunci"
    return b["voce"].get("buget_credite_luna", 30000) - _consum_luna(azi), None, "estimare din clipurile randate"


def _consum_de_la(d0: date):
    """Credite consumate de la data d0 (inclusiv), din clipurile randate dupa acea data."""
    from povestio.voce import pentru_voce
    brand = json.loads((RAD / "brands" / BRAND / "brand.json").read_text())
    tot = 0
    for d in (RAD / "clipuri").glob("20*-*-*"):
        for f in d.glob(f"{PREFIX}_*.json"):
            m = RAD / "publicat" / f.name
            if not m.exists():
                continue
            try:
                act = json.loads(m.read_text()).get("actualizat", "")[:10]
                if act and date.fromisoformat(act) < d0:
                    continue
                spec = json.loads(f.read_text())
                sc = spec.get("scene", [])
                k = 1.0 if "multilingual" in json.dumps(spec.get("voce_setari", {})) else CREDIT_PE_CARACTER
            except Exception:
                continue
            tot += sum(len(pentru_voce(x.get("voce", ""), brand)) for x in sc) * k
    return int(tot * 1.15)


def tinte_zi(zi: date | str):
    zi = date.fromisoformat(zi) if isinstance(zi, str) else zi
    ramase, reset, sursa = _sold()
    if reset is None or reset <= zi:
        # fara data de resetare: considera sfarsitul lunii
        urm = date(zi.year + (zi.month == 12), zi.month % 12 + 1, 1)
        reset = urm
    zile = max(1, (reset - zi).days)
    # cate clipuri pe zi: 5, apoi 4, apoi minimum 3, ca fiecare clip sa aiba o lungime confortabila
    n = MAX_CLIPURI
    while n > MIN_CLIPURI and ramase * (1 - REZERVA) / (zile * n) / CREDIT_PE_CARACTER < CAR_CONFORT:
        n -= 1
    motiv = "credite suficiente" if n == MAX_CLIPURI else "economie de credite ElevenLabs"
    from datetime import timedelta
    if n > MIN_CLIPURI and _zi_incompleta(zi - timedelta(days=1)):
        n -= 1; motiv = "ieri n-au ieșit toate clipurile (limita Claude) - o zi mai ușoară"
    sloturi = SLOTURI_PE_NUMAR[n]
    # 12.12 (Mădălin): din 14.12 orele sunt variabile (dimineața 08:00–08:59, seara 17:00–17:59, alta în fiecare zi)
    ora_reala = {}
    if (_PROG or {}).get("variabil"):
        from povestio.ore_zilnice import ore as _ore
        o = _ore(zi, PREFIX)
        if o:
            ora_reala = o
    clipuri_ramase = zile * n
    medie = ramase * (1 - REZERVA) / clipuri_ramase          # credite / clip
    r_zi = random.Random(f"zi-{zi.isoformat()}")
    f_zi = r_zi.uniform(0.85, 1.15)                          # unele zile mai lungi, altele mai scurte
    out = []
    for s in sloturi:
        r = random.Random(f"slot-{zi.isoformat()}-{s}")
        f = r.uniform(0.90, 1.10)
        baza = min(medie / CREDIT_PE_CARACTER, MEDIE_OPTIMA_CAR)
        car = int(max(MIN_CAR, min(MAX_CAR, baza * f_zi * f)))
        out.append({"ora": ora_reala.get(s, s), "slot": s, "tip": TIPURI_SLOT.get(s, "prize" if s in SLOTURI_PRIZE else "cadou"), "tiktok": s in (_PROG or {}).get("tiktok", SLOTURI), "caractere_voce": car, "credite": round(car * CREDIT_PE_CARACTER),
                    "secunde_voce_aprox": round(car / CARACTERE_PE_SECUNDA)})
    return {"zi": zi.isoformat(), "numar_clipuri": n, "motiv_numar": motiv, "sursa_sold": sursa, "credite_ramase": ramase, "resetare": reset.isoformat(),
            "clipuri_ramase": clipuri_ramase, "medie_credite_pe_clip": round(medie), "sloturi": out,
            "total_zi_credite": sum(x["credite"] for x in out)}
