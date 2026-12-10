"""Registrele de discurs (cererea lui Mădălin din 29.11): fiecare clip vorbește altfel
(cine vorbește, ritmul, persoana, textul de pe ecran, descrierea), dar structura rămâne aceeași:
hook ≤ 12 cuvinte cu miză + buclă deschisă, al doilea hook la mijloc, revenirea la hook, brand, CTA ≤ 8 cuvinte.

python studio.py registre <data> <tip_slot1> <tip_slot2> ...  -> propune câte un registru pe slot.
"""
from __future__ import annotations

import json
import random
from datetime import date, timedelta
from pathlib import Path

# pentru: "cadou", "prize" (tipurile de slot din studio.py buget); "oricare" = ambele
REGISTRE = {
    "specialist": {
        "nume": "Specialistul calm", "pentru": "oricare",
        "voce": "Fapte scurte, explicate cu o comparație din casă. „Primul.” / „Al doilea.” Ton sigur, fără grabă.",
        "hook": "Fantele astea de pe styler nu sunt de decor.",
        "ecran": "Titluri-concept de 2–3 cuvinte cu marcaj galben („Aer rece”, „Plăci late”).",
        "descriere": "Hook + listă numerotată 1–2–3 + CTA.",
        "comentariu": "„Tu care dintre ele o faci?”",
    },
    "prietena": {
        "nume": "Prietena care-ți dă un pont", "pentru": "cadou",
        "voce": "Caldă, pe ton de confidență, cu „ascultă”, „între noi”, „crede-mă”. Propoziții scurte, ca pe WhatsApp.",
        "hook": "Ascultă-mă înainte să-i iei iar o eșarfă.",
        "ecran": "Text de mesaj, cu litere mici: „ascultă-mă 👀”, „nu-i lua asta”.",
        "descriere": "2–3 rânduri, ca un mesaj vocal transcris, fără listă. Un emoji.",
        "comentariu": "„Etichetează prietena care are nevoie de pontul ăsta.”",
    },
    "poveste": {
        "nume": "Mini-poveste la persoana a treia", "pentru": "oricare",
        "voce": "Un personaj cu nume („Ioana”, „Domnul Radu”), la timpul prezent, din momentul cel mai tensionat. Fără „tu” în primele 2 scene; „tu” abia la revenirea la hook.",
        "hook": "Ioana a deschis cadoul și a zâmbit politicos. Atât.",
        "ecran": "Ore și locuri, ca într-un film: „24 decembrie, 21:40”, „Sala 2, ora 9”.",
        "descriere": "Povestea în 3 rânduri scurte + întrebarea „Tu ce ai fi făcut?”.",
        "comentariu": "„Cum se termină povestea la tine?”",
    },
    "intrebari": {
        "nume": "Testul / ghicitoarea", "pentru": "oricare",
        "voce": "Pui privitorul să ghicească: „Răspunde în gând.”, „A sau B?”. Dai răspunsul abia după întrebarea de la mijloc.",
        "hook": "Ghici ce lucru din biroul tău arată neprofesionist.",
        "ecran": "Variante A / B pe ecran, apoi „Răspuns:”.",
        "descriere": "Întrebarea cu A / B, răspunsul ascuns după CTA („răspunsul e în clip”).",
        "comentariu": "„A sau B? Scrie-ne în comentarii.”",
    },
    "mit": {
        "nume": "Demontarea mitului", "pentru": "oricare",
        "voce": "Contrast tăios: „Nu.”, „Fals.”, „De fapt…”. Propoziții de 3–6 cuvinte, ritm de tăietură.",
        "hook": "Un cadou scump nu e și un cadou bun.",
        "ecran": "Etichete „MIT” (coral) și „ADEVĂR” (teal), alternativ.",
        "descriere": "„Mit: …” / „Adevăr: …” pe rânduri separate + CTA.",
        "comentariu": "„Ce alt mit ai auzit despre asta?”",
    },
    "lista_rapida": {
        "nume": "Numărătoarea rapidă", "pentru": "oricare",
        "voce": "Energic, „3 semne că…”, numărul pe ecran, cuvinte foarte scurte, fără pauze lungi.",
        "hook": "Trei semne că sala ta de ședințe te face de râs.",
        "ecran": "Cifre mari 3 · 2 · 1 și un cuvânt-cheie sub fiecare.",
        "descriere": "Listă cu emoji-bullets (maximum 3) + CTA.",
        "comentariu": "„Câte din 3 bifezi?”",
    },
    "soapta": {
        "nume": "Ritualul liniștit", "pentru": "cadou",
        "voce": "Încet, senzorial, despre lumină, căldură, liniște. Propoziții scurte, cu pauze; fără exclamații.",
        "hook": "E seară. Casa doarme. Ea are, în sfârșit, zece minute.",
        "ecran": "Text mic, italic, centrat jos; puține cuvinte.",
        "descriere": "2 rânduri poetice + CTA, fără hashtag-uri în prima linie.",
        "comentariu": "„Care e momentul tău de liniște din zi?”",
    },
    "contrast": {
        "nume": "Înainte / după", "pentru": "oricare",
        "voce": "Două momente în oglindă, cu aceleași cuvinte la început: „Luni dimineață: …” / „Vineri dimineață: …”.",
        "hook": "Luni: patru cabluri pe masă. Vineri: niciunul.",
        "ecran": "„ÎNAINTE” / „DUPĂ” sau două zile ale săptămânii.",
        "descriere": "„Înainte: …” → „După: …” + CTA.",
        "comentariu": "„Tu ești încă la «înainte» sau la «după»?”",
    },
    "scrisoare": {
        "nume": "Scrisoarea către cel drag", "pentru": "cadou",
        "voce": "Vorbești direct cu persoana care primește darul („Mamă, știu că…”, „Soră, anul ăsta…”), apoi, la revenirea la hook, cu privitorul.",
        "hook": "Mamă, știu că tu nu-ți cumperi niciodată nimic.",
        "ecran": "Text ca scris de mână: „Dragă mamă,”.",
        "descriere": "Începe cu „Dragă …,” + 2 rânduri + „Trimite-i clipul.”",
        "comentariu": "„Cui i-ai trimite clipul ăsta?”",
    },
    "sef_practic": {
        "nume": "Administratorul pragmatic", "pentru": "prize",
        "voce": "Ton de ședință scurtă: „Pe scurt.”, „Concluzia.”, cifre din fișă, zero emoție de reclamă.",
        "hook": "Pe scurt: prelungitorul de pe masă te costă clienți.",
        "ecran": "Format de raport: „PROBLEMA”, „SOLUȚIA”, „CONCLUZIA”.",
        "descriere": "Problema / Soluția / Ce primești (doar fapte din fișă) + CTA.",
        "comentariu": "„Cine se ocupă la voi de sala de ședințe?”",
    },
    "umor": {
        "nume": "Observația amuzantă", "pentru": "oricare",
        "voce": "Situație recunoscută, exagerată ușor, umor fără să râzi de cineva; o singură poantă pe scenă.",
        "hook": "Cablul de sub masă are mai multe noduri decât bradul.",
        "ecran": "O replică scurtă, ca o glumă de colegi, cu un emoji.",
        "descriere": "O replică amuzantă + o propoziție utilă + CTA.",
        "comentariu": "„Recunoaște: și la tine e la fel? 😅”",
    },
    "reporter": {
        "nume": "Reporterul de la fața locului", "pentru": "prize",
        "voce": "Ca o știre scurtă: „Ultima oră din sala de ședințe.”, „Martorii spun…”, ton jucăuș, apoi soluția clar.",
        "hook": "Ultima oră: încă o ședință începe cu cablul pe jos.",
        "ecran": "Bandă de știri: „ULTIMA ORĂ”, „DIN BIROU”.",
        "descriere": "„Ultima oră:” + faptul + soluția + CTA.",
        "comentariu": "„Ce «știre» ai din biroul vostru?”",
    },
}

ORE_ZI = ["07:00", "08:30", "10:00", "11:30", "13:00", "14:00", "15:30", "17:00", "18:30", "20:30"]


def _folosite(zi: date, brand: str = "atentales") -> dict:
    """{ora: registru} pentru clipurile din clipuri/<zi>/."""
    out = {}
    d = Path(__file__).resolve().parent.parent / "clipuri" / zi.isoformat()
    for f in d.glob("*.json"):
        try:
            s = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if s.get("brand", "atentales") != brand:
            continue
        r = (s.get("varianta") or {}).get("registru")
        if r:
            out[(s.get("programare") or {}).get("ora", f.stem)] = r
    return out


def potrivit(registru: str, tip: str) -> bool:
    p = REGISTRE[registru]["pentru"]
    return p == "oricare" or p == tip or tip not in ("cadou", "prize")


def propune(zi: str | date, tipuri: list[str], ore: list[str] | None = None, brand: str = "atentales"):
    """Câte un registru pe slot: diferit în aceeași zi, nu același ca ieri la aceeași oră,
    păstrând ce e deja folosit azi."""
    zi = date.fromisoformat(zi) if isinstance(zi, str) else zi
    ore = ore or ORE_ZI[:len(tipuri)]
    r = random.Random(f"registre-{brand}-{zi.isoformat()}")
    azi = _folosite(zi, brand)
    ieri = _folosite(zi - timedelta(days=1), brand)
    luate = set(azi.values())
    out = []
    for ora, tip in zip(ore, tipuri):
        if ora in azi:
            out.append({"ora": ora, "tip": tip, "registru": azi[ora], "deja_folosit": True}); continue
        cand = [k for k in REGISTRE if potrivit(k, tip) and k not in luate and ieri.get(ora) != k]
        if not cand:
            cand = [k for k in REGISTRE if potrivit(k, tip) and ieri.get(ora) != k] or list(REGISTRE)
        k = r.choice(sorted(cand))
        luate.add(k)
        out.append({"ora": ora, "tip": tip, "registru": k, **REGISTRE[k]})
    return out


def verifica_registru(spec):
    """Din 30.11: `varianta.registru` obligatoriu (din 01.12), cunoscut, unic în ziua lui pentru brand."""
    erori, avert = [], []
    data = (spec.get("programare") or {}).get("data", "")
    if spec.get("versiune_motor") != 4 or not data or data < "2026-11-30" or spec.get("id", "").find("DEMO") >= 0:
        return erori, avert
    if spec.get("format_tiktok"):  # 11.12: versiunea scurtă TikTok (_TT) ia registrul clipului de bază
        return erori, avert
    reg = (spec.get("varianta") or {}).get("registru")
    if not reg:
        (erori if data >= "2026-12-01" else avert).append(
            "Lipsește `registru` (felul în care vorbește clipul). Vezi `python studio.py registre <data> …`.")
        return erori, avert
    if reg not in REGISTRE:
        erori.append(f"Registrul „{reg}” nu există. Variante: {', '.join(REGISTRE)}.")
        return erori, avert
    brand = spec.get("brand", "atentales")
    zi = date.fromisoformat(data)
    ora = (spec.get("programare") or {}).get("ora")
    d = Path(__file__).resolve().parent.parent / "clipuri" / data
    for f in d.glob("*.json"):
        try:
            s = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if s.get("id") == spec.get("id") or s.get("brand", "atentales") != brand or s.get("format_tiktok"):
            continue
        if (s.get("varianta") or {}).get("registru") == reg:
            erori.append(f"Registrul „{reg}” e deja folosit azi de {s.get('id')}. Alege altul.")
    if _folosite(zi - timedelta(days=1), brand).get(ora) == reg:
        avert.append(f"Registrul „{reg}” a fost folosit ieri tot la {ora}.")
    return erori, avert
