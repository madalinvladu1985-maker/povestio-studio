"""Povestio - filtrul de siguranță: verifică scenariul și textele înainte de randare și publicare.
O eroare oprește clipul (nu se publică). Un avertisment se notează în manifest."""
import re

INTERZISE_GENERAL = [
    r"\bcump[aă]r[aă] acum\b", r"\bultimele buc[aă]ți\b", r"\bstoc limitat\b", r"\bgarantat\b",
    r"\bgaran[tț]ie\b", r"\b\d+[.,]?\d*\s?(lei|ron|€|eur)\b", r"\breducere\b", r"\bpromo[tț]ie\b",
    r"\b100\s?%", r"\bcel mai bun\b", r"\bnr\.?\s?1\b",
]
INTERZISE_MEDICAL = [
    r"\bvindec", r"\btrateaz", r"\btratament", r"\belimin[aă] durerea\b", r"\bdurere", r"\bboal",
    r"\bterapie\b", r"\bterapeutic", r"\bmedical", r"\bdiagnost", r"\bremediu\b", r"\bsciatic",
    r"\bhernie\b", r"\bartrit", r"\breumatism", r"\binflama",
]
LIMITE = {
    "tiktok": 2200,
    "instagram": 2200,
    "facebook": 2200,
    "youtube_titlu": 100,
    "youtube_descriere": 5000,
}


def _gaseste(tipare, text):
    return [t for t in tipare if re.search(t, text, flags=re.IGNORECASE)]


# Hashtaguri pe care TikTok le-a eliminat sau care sunt asociate frecvent cu conținut restricționat
# (masaj/spa/răsfăț sunt folosite pentru servicii pentru adulți și sunt filtrate). Se completează
# ori de câte ori o platformă elimină un hashtag (vezi docs/AGENT_ZILNIC.md).
HASHTAGURI_INTERZISE = {
    "rasfat", "rasfatat", "rasfataturi", "rasfatpersonal", "masaj", "masajrelaxant", "masaje", "massage",
    "spa", "spaacasa", "sexy", "hot", "body", "bodycare", "intim", "intime", "nud", "lenjerie",
    "slabire", "dieta", "detox", "fyp", "foryou", "foryoupage", "viral", "pentrutine", "xyzbca",
}
MAX_HASHTAGURI = 5


def verifica_hashtaguri(spec):
    erori = []
    for retea, d in spec.get("platforme", {}).items():
        if isinstance(d, str):
            d = {"text": d}
        txt = d.get("text", "") + " " + d.get("descriere", "")
        if re.search(r"#(\s|$)", txt):
            erori.append(f"{retea}: există un „#” gol în text.")
        tags = re.findall(r"#(\S+)", txt)
        for t in tags:
            curat = t.strip(".,!?;:").lower()
            if not re.fullmatch(r"[a-z0-9]+", curat):
                erori.append(f"{retea}: hashtagul #{t} are diacritice sau caractere speciale; folosește doar a-z și cifre.")
            elif curat in HASHTAGURI_INTERZISE:
                erori.append(f"{retea}: hashtagul #{curat} e pe lista neagră (eliminat/restricționat de platforme). Înlocuiește-l.")
        mx = 7 if spec.get("campanie") in ("atomkit", "atomkit_brand") else MAX_HASHTAGURI   # brief-ul ATOMKIT: 4–7 hashtaguri
        if len(tags) > mx:
            erori.append(f"{retea}: {len(tags)} hashtaguri; maximum {mx}.")
        for t in d.get("tags", []):
            if re.sub(r"\s", "", t.lower()) in HASHTAGURI_INTERZISE:
                erori.append(f"{retea}: eticheta „{t}” e pe lista neagră.")
    return erori


def verifica_voce(spec, brand):
    from povestio.voci import gen_categorie
    cat = (spec.get("varianta") or {}).get("categorie", "")
    g = gen_categorie(cat) if cat else None
    vc = brand.get("voce", {})
    fem = {v["id"] for v in vc.get("voci_feminine", [])}
    mas = {v["id"] for v in vc.get("voci_masculine", [])}
    vid = spec.get("voce_id")
    if not vid:
        return ["Lipsește `voce_id` (alege-l cu `python studio.py voci <data> <categorii...>`)."] if fem or mas else []
    if vid not in fem | mas:
        return [f"voce_id {vid} nu e în lista de voci testate din brand.json."]
    if g == "f" and vid not in fem:
        return [f"Categoria {cat} cere voce feminină."]
    if g == "m" and vid not in mas:
        return [f"Categoria {cat} (prize încorporabile) cere voce masculină."]
    return []


def verifica_v3(spec, brand):
    erori, avert = [], []
    sc = spec.get("scene", [])
    if len(sc) < 4:
        erori.append("Clipul v3 are nevoie de cel puțin 4 scene.")
    voce_tot = " ".join(s.get("voce", "") for s in sc)
    n = len(voce_tot.split())
    if n < 45 or n > 100:
        avert.append(f"Voiceover de {n} cuvinte (ținta v3: 55–90).")
    tinta = spec.get("tinta_caractere_voce")
    if tinta:
        from povestio.voce import pentru_voce
        car = sum(len(pentru_voce(s.get("voce", ""), brand)) for s in sc)
        if car > tinta * 1.15:
            erori.append(f"Vocea are {car} caractere, peste bugetul slotului ({tinta}, +15% toleranță). Scurtează textul.")
        elif car < tinta * 0.80:
            avert.append(f"Vocea are {car} caractere, mult sub ținta slotului ({tinta}).")
    if not sc or sc[-1].get("tip") != "cta":
        erori.append("Ultima scenă trebuie să fie CTA-ul.")
    elif len(sc[-1].get("voce", "").split()) > 8:
        erori.append("CTA-ul are mai mult de 8 cuvinte.")
    for i, s in enumerate(sc):
        if s.get("tip") == "video" and (not s.get("src") or "PLACEHOLDER" in s.get("src", "")):
            erori.append(f"Scena {i + 1}: lipsește clipul video (src).")
    p = spec.get("produs", {})
    if not p.get("decupaje") and not p.get("imagine_url"):
        erori.append("Lipsesc imaginile decupate ale produsului.")
    texte = [voce_tot] + [s.get("ecran", "") + " " + s.get("subtitlu", "") + " " + s.get("nota", "") + " " + s.get("bula", "") + " " + s.get("eticheta", "") + " " + " ".join([e if isinstance(e, str) else e.get("text", "") for e in s.get("etichete", [])] + s.get("pasi", [])) for s in sc]
    plat = spec.get("platforme", {})
    for k in ("tiktok", "instagram", "facebook"):
        if k in plat:
            texte.append(plat[k].get("text", ""))
            if len(plat[k].get("text", "")) > LIMITE[k]:
                erori.append(f"Textul pentru {k} depășește {LIMITE[k]} caractere.")
    yt = plat.get("youtube", {})
    if yt:
        texte += [yt.get("titlu", ""), yt.get("descriere", "")]
        if not yt.get("titlu") or len(yt.get("titlu", "")) > LIMITE["youtube_titlu"]:
            erori.append("Titlul YouTube lipsește sau depășește 100 de caractere.")
    erori += verifica_hashtaguri(spec)
    erori += verifica_voce(spec, brand)
    tot = "\n".join(texte)
    for t in _gaseste(INTERZISE_GENERAL, tot):
        erori.append(f"Formulare interzisă (vânzare agresivă/promisiune): {t}")
    if brand.get("fara_afirmatii_medicale", True):
        for t in _gaseste(INTERZISE_MEDICAL, tot):
            erori.append(f"Formulare cu caracter medical: {t}")
    return erori, avert


def _fraze_voce(text):
    import re as _re
    return [f.strip() for f in _re.split(r"(?<=[.!?…])\s+", text) if f.strip()]


def _cuvinte(text):
    import re as _re
    return _re.findall(r"[\wăâîșțĂÂÎȘȚ-]+", text.lower())


def verifica_text_voce(spec):
    """Forma textului vorbit (aprobată de Mădălin pe 29.11, după clipul @masina.explicata).
    Se aplică clipurilor v4 programate din 30.11 încolo."""
    erori, avert = [], []
    sc = spec.get("scene", [])
    data = (spec.get("programare") or {}).get("data", "")
    if spec.get("versiune_motor") != 4 or not data or data < "2026-11-30" or len(sc) < 3:
        return erori, avert
    hook = sc[0].get("voce", "")
    fr = _fraze_voce(hook)
    if fr and len(fr[0].split()) > 12:
        erori.append(f"Hook-ul are {len(fr[0].split())} cuvinte în prima propoziție (maximum 12).")
    import re as _re
    for i, s in enumerate(sc):
        v = s.get("voce", "")
        if _re.search(r"\b(pasul|sfatul|regula|greșeala|mitul|secretul|detaliul) (unu|doi|trei|1|2|3)\b", v, _re.I):
            erori.append(f"Scena {i + 1}: vocea numără („Pasul unu”…). Numerotarea rămâne doar pe ecran; vocea spune „Primul.”, „Al doilea.”.")
        for f in _fraze_voce(v):
            if len(f.split()) > 18:
                avert.append(f"Scena {i + 1}: propoziție de {len(f.split())} cuvinte; împarte-o (ideal 4–10).")
    mijloc = sc[1:-2] if sc[-1].get("tip") == "cta" else sc[1:-1]
    if not any("?" in s.get("voce", "") for s in mijloc):
        avert.append("Nu există al doilea hook la mijloc (o întrebare scurtă care redeschide curiozitatea).")
    final = sc[-2].get("voce", "") if sc[-1].get("tip") == "cta" and len(sc) >= 2 else ""
    ch, cf = _cuvinte(hook), _cuvinte(final)
    tri_h = {tuple(ch[i:i + 3]) for i in range(len(ch) - 2)}
    if final and not any(tuple(cf[i:i + 3]) in tri_h for i in range(len(cf) - 2)):
        avert.append("Ultima scenă dinaintea CTA-ului nu revine la hook (reia cel puțin 3 cuvinte din hook).")
    return erori, avert


def _baza_tt(cid):
    return cid[:-3] if cid.endswith("_TT") else cid


def verifica_unicitate(spec, prag=0.55):
    """Discursul nu are voie să semene cu alt clip deja scris (din orice brand din repo):
    - hook-ul (prima propoziție) identic cu al altui clip = eroare;
    - textul vorbit întreg asemănător peste `prag` (secvențe de cuvinte) = eroare;
    - 5 cuvinte la rând identice cu alt clip = avertisment (în afară de CTA și propoziția de brand)."""
    import difflib, json as _json
    from pathlib import Path as _P
    erori, avert = [], []
    data = (spec.get("programare") or {}).get("data", "")
    if spec.get("versiune_motor") != 4 or not data or data < "2026-11-30":
        return erori, avert
    sc = [s for s in spec.get("scene", []) if s.get("tip") != "cta"]
    eu = _cuvinte(" ".join(s.get("voce", "") for s in sc))
    if not eu:
        return erori, avert
    hook = _cuvinte((_fraze_voce(sc[0].get("voce", "")) or [""])[0])
    g5 = {tuple(eu[i:i + 5]) for i in range(len(eu) - 4)}
    rad = _P(__file__).resolve().parent.parent / "clipuri"
    for f in rad.glob("20*/*.json"):
        try:
            alt = _json.loads(f.read_text())
        except Exception:
            continue
        if alt.get("id") == spec.get("id") or alt.get("versiune_motor") not in (4, 5):
            continue
        if _baza_tt(alt.get("id", "")) == _baza_tt(spec.get("id", "")):
            continue  # versiunea scurtă TikTok (_TT) și clipul ei de bază spun voit aceleași fapte
        asc = [s for s in alt.get("scene", []) if s.get("tip") != "cta"]
        el = _cuvinte(" ".join(s.get("voce", "") for s in asc))
        if not el:
            continue
        if hook and hook == _cuvinte((_fraze_voce(asc[0].get("voce", "")) or [""])[0]):
            erori.append(f"Hook-ul e identic cu cel din {alt.get('id')}. Scrie alt hook.")
        r = difflib.SequenceMatcher(a=eu, b=el, autojunk=False).ratio()
        if r > prag:
            erori.append(f"Textul vorbit seamănă {r:.0%} cu {alt.get('id')}. Rescrie-l (alt unghi, alte exemple).")
        comune = g5 & {tuple(el[i:i + 5]) for i in range(len(el) - 4)}
        if len(comune) >= 3:
            avert.append(f"{len(comune)} secvențe de 5 cuvinte identice cu {alt.get('id')}.")
    return erori, avert


def verifica_cadre_noi(spec):
    """Cererea lui Mădălin (30.11): cadre Pexels noi la fiecare clip.
    - același cadru de două ori în același clip = eroare;
    - un cadru deja folosit în alt clip (alt slot) = eroare, în afară de cazul în care spec-ul are
      `cadre_refolosite_motiv` (ce ai căutat și de ce n-ai găsit altceva) — atunci doar avertisment.
    Se aplică oricărui clip nou (încă nerandat) din 30.11 încolo."""
    import json as _json
    from pathlib import Path as _P
    erori, avert = [], []
    prog = spec.get("programare") or {}
    data = prog.get("data", "")
    rad_repo = _P(__file__).resolve().parent.parent
    if not data or data < "2026-11-30" or (rad_repo / "publicat" / f"{spec.get('id')}.json").exists():
        return erori, avert  # clipurile deja randate înainte de regulă nu se reverifică
    ale_mele = []
    for s in spec.get("scene", []):
        v = s.get("video")
        if isinstance(v, dict) and v.get("pexels"):
            ale_mele.append(int(v["pexels"]))
    for pid in sorted({p for p in ale_mele if ale_mele.count(p) > 1}):
        erori.append(f"Cadrul Pexels {pid} apare de mai multe ori în clip. Caută alt cadru.")
    folosite = {}
    rad = _P(__file__).resolve().parent.parent / "clipuri"
    for f in rad.glob("20*/*.json"):
        try:
            alt = _json.loads(f.read_text())
        except Exception:
            continue
        ap = alt.get("programare") or {}
        if alt.get("id") == spec.get("id") or (ap.get("data"), ap.get("ora")) == (data, prog.get("ora")):
            continue  # același clip sau altă versiune a aceluiași slot
        for s in alt.get("scene", []):
            v = s.get("video")
            if isinstance(v, dict) and v.get("pexels"):
                folosite.setdefault(int(v["pexels"]), alt.get("id"))
    motiv = (spec.get("cadre_refolosite_motiv") or "").strip()
    for pid in sorted(set(ale_mele)):
        if pid in folosite:
            msg = f"Cadrul Pexels {pid} a mai fost folosit în {folosite[pid]}."
            if motiv:
                avert.append(msg + f" Refolosit: {motiv}")
            else:
                erori.append(msg + " Caută un cadru nou (sau scrie `cadre_refolosite_motiv` dacă n-ai găsit nimic potrivit).")
    return erori, avert


def verifica_v5(spec, brand):
    """Formatul „produsul întâi” (Mădălin, 03.12): 15–25 s, produsul pe poza de pe site din primul cadru,
    hook scurt, fiecare scenă o poză întreagă, CTA ≤ 8 cuvinte."""
    erori, avert = verifica_v3(spec, brand)
    avert = [a for a in avert if not a.startswith("Voiceover de")]
    sc = spec.get("scene", [])
    if not 3 <= len(sc) <= (8 if spec.get('campanie') in ('atomkit', 'atomkit_brand') else 6):
        erori.append(f"Clipul v5 are {len(sc)} scene (3–{8 if spec.get('campanie') in ('atomkit', 'atomkit_brand') else 6}, cu CTA-ul).")
    if sc and sc[0].get("tip") != "hook":
        erori.append("Prima scenă trebuie să fie hook-ul (produsul pe ecran din primul cadru).")
    for i, s in enumerate(sc):
        if not (s.get("imagine") or {}).get("url"):
            erori.append(f"Scena {i + 1}: lipsește poza produsului (imagine.url).")
    hook = (_fraze_voce(sc[0].get("voce", "")) or [""])[0] if sc else ""
    if len(hook.split()) > (14 if spec.get("campanie") in ("atomkit", "atomkit_brand") else 10):
        erori.append(f"Hook-ul are {len(hook.split())} cuvinte în prima propoziție (maximum 10 în formatul v5).")
    from povestio.voce import pentru_voce
    car = sum(len(pentru_voce(s.get("voce", ""), brand)) for s in sc)
    limita = 600 if spec.get("campanie") in ("atomkit", "atomkit_brand") else 420   # campania ATOMKIT: 25–30 s (Mădălin, 05.12)
    if car > limita:
        erori.append(f"Vocea are {car} caractere; maximum {limita} pentru acest format.")
    for i, s in enumerate(sc):
        for f in _fraze_voce(s.get("voce", "")):
            if len(f.split()) > 14:
                avert.append(f"Scena {i + 1}: propoziție de {len(f.split())} cuvinte; în v5 ideal sub 10.")
    e2, a2 = verifica_unicitate(dict(spec, versiune_motor=4))
    return erori + e2, avert + a2


def verifica(spec, brand):
    if spec.get("versiune_motor") == 5:
        return verifica_v5(spec, brand)
    if spec.get("versiune_motor") in (3, 4):
        e, a = verifica_v3(spec, brand)
        e2, a2 = verifica_text_voce(spec)
        e3, a3 = verifica_unicitate(spec)
        from povestio.registre import verifica_registru
        e4, a4 = verifica_registru(spec)
        e5, a5 = verifica_cadre_noi(spec)
        return e + e2 + e3 + e4 + e5, a + a2 + a3 + a4 + a5
    erori, avert = [], []
    replici = spec.get("replici", [])
    if not replici:
        erori.append("Clipul nu are replici.")
    voce = " ".join(r["text"] for r in replici)
    cuvinte = len(voce.split())
    if cuvinte < 35 or cuvinte > 75:
        avert.append(f"Voiceover de {cuvinte} cuvinte (ținta: 45–65).")
    finale = [r for r in replici if r.get("scena") == "final"]
    if len(finale) != 1:
        erori.append("Trebuie exact o replică finală (CTA).")
    elif len(finale[0]["text"].split()) > 8:
        erori.append("CTA-ul are mai mult de 8 cuvinte.")
    if not any(r.get("scena") == "produs" for r in replici):
        erori.append("Lipsește replica despre produs.")
    if sum(1 for r in replici if r.get("scena", "atmosfera") == "atmosfera") < 2:
        avert.append("Atmosfera are mai puțin de 2 replici.")

    toate = [voce]
    plat = spec.get("platforme", {})
    for k in ("tiktok", "instagram", "facebook"):
        if k in plat:
            toate.append(plat[k].get("text", ""))
            if len(plat[k].get("text", "")) > LIMITE[k]:
                erori.append(f"Textul pentru {k} depășește {LIMITE[k]} caractere.")
    yt = plat.get("youtube", {})
    if yt:
        toate += [yt.get("titlu", ""), yt.get("descriere", "")]
        if not yt.get("titlu"):
            erori.append("Lipsește titlul YouTube.")
        if len(yt.get("titlu", "")) > LIMITE["youtube_titlu"]:
            erori.append("Titlul YouTube depășește 100 de caractere.")
    text_total = "\n".join(toate)

    for t in _gaseste(INTERZISE_GENERAL, text_total):
        erori.append(f"Formulare interzisă (vânzare agresivă/promisiune): {t}")
    if brand.get("fara_afirmatii_medicale", True):
        for t in _gaseste(INTERZISE_MEDICAL, text_total):
            erori.append(f"Formulare cu caracter medical: {t}")
    for t in brand.get("cuvinte_interzise", []):
        if re.search(t, text_total, flags=re.IGNORECASE):
            erori.append(f"Cuvânt interzis de brand: {t}")

    p = spec.get("produs", {})
    if not p.get("handle") or not (p.get("imagini") or p.get("imagini_url")):
        erori.append("Lipsește produsul (handle/imagini).")
    return erori, avert
