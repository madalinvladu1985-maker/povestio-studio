"""Versiunea scurtă DOAR pentru TikTok (Mădălin, 11.12: „da” — test 7 zile, pe Atent Ales și pe ATOMKIT).
De ce: pe TikTok timpul mediu privit e 1–3 s din 25–31 s și aproape nimeni nu vede clipul până la capăt,
așa că TikTok nu-l duce mai departe de grupul de test (ATOMKIT ~700, Atent Ales ~80).
Formatul _TT: 12–18 s · primul cadru = un cadru Pexels în MIȘCARE (cu titlul hook-ului din prima secundă) ·
3 scene cu pozele de pe site (aceleași poze verificate ca în clipul de bază) · CTA doar scris, FĂRĂ voce ·
textul TikTok = o întrebare scurtă, fără „Alege…”. Instagram/Facebook/YouTube/Threads/Pinterest păstrează clipul de bază.
Uz: python scripts/tiktok_scurt.py <id_clip_baza> [...]   → scripts/clipuri_compacte/<id>_TT.py + clipuri/<data>/<id>_TT.json
Programare: postarea TikTok existentă a clipului de bază primește (updateScheduledPost) media = MP4-ul _TT (?v=) și textul _TT.
"""
import json, os, subprocess, sys
from pathlib import Path
REPO = Path(__file__).resolve().parent.parent

# baza → (cadru Pexels pentru hook, scene, CTA). Scene: (url_poză, ecran, voce, subtitlu|None, eticheta|None)
TT = {}
TT["AK_20261211_0830_AKB18_PrizaAlbaBirouAlb"] = dict(
 hook=dict(pexels=6804656, x=0.5, start=2, ecran="Câte cabluri\n*ai sub birou?*", voce="Câte cabluri ai sub birou?", eticheta="BIROU"),
 sc=[(0, "O priză albă,\n*în blat*", "Uite o priză albă, încastrată direct în blat.", None, "ALBĂ"),
     (2, "Telefonul,\n*wireless*", "Telefonul compatibil se încarcă pe zona Qi.", None, "Qi"),
     (3, "2 Schuko\n*+ 3 USB*", "Sub capac: două prize Schuko și trei porturi USB.", "Sub capac: 2 prize Schuko și 3 porturi USB.", "SUB CAPAC")],
 cta_sus="Priză încastrabilă albă", tiktok="Câte cabluri ai tu sub birou? 🔌", hook_tip="numara_cu_mine")
TT["AA_20261211_0900_ATK13_WirelessCompacta"] = dict(
 hook=dict(pexels=10567193, x=0.45, start=0.5, ecran="Încărcătorul,\n*după tine?*", voce="Încă tragi cablul încărcătorului după tine?", eticheta="ACASĂ"),
 # 11.12: pozele de pe site s-au schimbat (rem10-v3-*); doar OK[W1] = 1, 3, 4, 5 (0, 2, 6 = „15W”/„5 V / 2,1 A”, 7 = cote — nu sunt în fișă)
 sc=[("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/rem10-v3-priza-noptiera-telefon.webp?v=1796583176", "Wireless,\n*în mobilier*", "Uite o priză care intră în mobilier. Cu încărcare wireless.", None, "WIRELESS"),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/rem10-v3-priza-vedere-sus-studio.webp?v=1796583176", "1 Schuko\n*+ 2 USB-A*", "Plus o priză Schuko și două porturi USB-A.", "Plus o priză Schuko și 2 porturi USB-A.", None),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/rem10-v3-priza-bucatarie.webp?v=1796583176", "Noptieră, birou\n*sau blat*", "Pe noptieră, pe birou sau în blatul din bucătărie.", None, None)],
 cta_sus="Priză încorporabilă cu wireless", poza=1, tiktok="Unde stă încărcătorul tău acum? 🔌", hook_tip="ce_nu_vezi")
TT["AA_20261211_1400_PerieRotativaDeCe"] = dict(
 hook=dict(pexels=6813255, x=0.5, start=1, ecran="Ghicește\n*ce e în cutie*", voce="Ghicește ce se rotește singur în cutia asta.", eticheta="CADOU DE CRĂCIUN"),
 sc=[(0, "Peria rotativă\n*4 în 1*", "O perie rotativă cu aer cald.", None, None),
     (1, "Usuci și coafezi\n*deodată*", "Usuci și coafezi deodată. Se rotește în ambele direcții.", None, None),
     (2, "4 accesorii,\n*cutie de cadou*", "Are patru accesorii. Și vine în cutie de prezentare.", "Are 4 accesorii. Și vine în cutie de prezentare.", None)],
 cta_sus="Perie rotativă 4 în 1", tiktok="Ai ghicit ce era în cutie? 🎄", hook_tip="ghiceste")
TT["AK_20261211_1430_AKB19_CeScrieLaUsb"] = dict(
 hook=dict(pexels=3255274, x=0.5, start=1, ecran="Câte telefoane\n*la o ședință?*", voce="Câte telefoane se încarcă la o ședință?", eticheta="ȘEDINȚĂ"),
 sc=[(3, "Priza,\n*direct în masă*", "Uite o priză încastrată direct în masă.", None, None),
     (1, "2 USB-A\n*+ 1 USB-C*", "Are două porturi USB-A și unul USB-C.", "Are 2 porturi USB-A și unul USB-C.", "5 V / 2 A"),
     (2, "+ 2 Schuko,\n*2400 W*", "Plus două prize Schuko, pentru laptopuri.", "Plus 2 prize Schuko, pentru laptopuri.", None)],
 cta_sus="Priză de blat cu USB-C", tiktok="Câte telefoane se încarcă la ședințele voastre? 🔌", hook_tip="numara_cu_mine")
TT["AA_20261211_1900_PlacaPatruCoafuri"] = dict(
 hook=dict(pexels=5745613, x=0.5, start=1, ecran="Câte coafuri\n*într-un cadou?*", voce="Câte coafuri încap într-un singur cadou?", eticheta="CADOU DE CRĂCIUN"),
 sc=[(0, "Drept, bucle,\n*creponat, retro*", "Patru. Drept, bucle, creponat și valuri retro.", None, None),
     (2, "Treci de la una\n*la alta*", "Treci de la una la alta cu mecanismul de conversie.", None, None),
     (3, "12 trepte,\n*120–230 °C*", "Și alegi temperatura pe ecran, din douăsprezece trepte.", "Și alegi temperatura pe ecran, din 12 trepte.", None)],
 cta_sus="Placă și ondulator 4 în 1", tiktok="Tu ce coafură ai alege prima? 🎄", hook_tip="numara_cu_mine")

TT["AK_20261211_2030_AKB20_BlatulLiberDupaGatit"] = dict(
 hook=dict(pexels=3444432, x=0.55, start=1, ecran="Blatul e liber.\n*Unde sunt prizele?*", voce="Blatul e liber. Unde sunt prizele?", eticheta="BUCĂTĂRIE"),
 sc=[(1, "Coborâte\n*în blat*", "Stau coborâte în blat, până ai nevoie de ele.", None, "POP-UP"),
     (2, "Trei prize,\n*2500 W*", "O ridici și ai trei prize.", "O ridici și ai 3 prize.", None),
     (4, "Sus,\n*wireless 15 W*", "Iar sus, telefonul compatibil se încarcă wireless.", None, None)],
 cta_sus="Priză pop-up ATOMKIT One ZA", tiktok="Tu unde ai ascunde prizele din bucătărie? 🔌", hook_tip="ce_nu_vezi")


def baza(cid):
    return json.load(open(next(REPO.glob(f"clipuri/*/{cid}.json"))))


def compact(cid):
    b = baza(cid); t = TT[cid]
    poze = [s["imagine"]["url"] for s in b["scene"] if s.get("tip") != "cta" and s.get("imagine", {}).get("url")]
    h = t["hook"]
    scene = [{"tip": "hook", "video": {"pexels": h["pexels"], "x": h["x"], "start": h["start"]},
              "camera": {"de": [0.5, 0.5, 1.0], "la": [0.5, 0.52, 1.08]},
              "eticheta": h["eticheta"], "culoare_eticheta": "coral", "ecran": h["ecran"], "marime_ecran": 92,
              "titlu_instant": True, "voce": h["voce"], "pauza": 0.1}]
    for i, (k, ecran, voce, sub, et) in enumerate(t["sc"]):
        s = {"tip": "explica", "imagine": {"url": k if isinstance(k, str) else poze[k], "intreaga": True}, "ecran": ecran, "marime_ecran": 92,
             "voce": voce, "pauza": 0.1, "culoare_eticheta": ["teal", "albastru", "coral"][i % 3]}
        if sub: s["subtitlu"] = sub
        if et: s["eticheta"] = et
        scene.append(s)
    cta = b["scene"][-1]
    fapte = (cta.get("studio") or {}).get("fapte") or b["produs"].get("fapte_din_fisa", [])[:3]
    tags = " ".join([w for w in b["platforme"]["tiktok"]["text"].split() if w.startswith("#")][:5])
    ecran_cta = cta.get("ecran", "")
    if "ATOMKIT" not in ecran_cta and "AtentAles" not in ecran_cta:  # CTA-ul scris al clipului de bază („Alege … pe AtentAles.ro.”)
        ecran_cta = b["scene"][-1].get("voce", ecran_cta).replace(" pe AtentAles.ro.", "\npe *AtentAles.ro*")
    v = b.get("varianta", {})
    return {
     "id": cid + "_TT", "data": b["programare"]["data"], "ora": b["programare"]["ora"],
     "format_tiktok": True, "versiune_de": cid,
     "handle": b["produs"]["handle"], "poza": t.get("poza", 0), "poza_cta": t.get("poza", 0), "categorie": v.get("categorie", "casa-bucatarie-prize"),
     "categorie_titlu": b["cta"].get("categorie", ""),
     "unghi": f"TikTok scurt (test 11–17.12) pentru {cid}", "avatar": v.get("avatar", ""),
     "stare_txt": "curiozitate", "stare": "curiozitate", "registru": v.get("registru", ""), "hook_tip": t["hook_tip"],
     "tinta": 190, "voce_id": b["voce_id"], "voce_setari": b.get("voce_setari", {"elevenlabs_model": "eleven_multilingual_v2"}),
     "aspect": {"titlu_cutie": True, "pasi_y": 1120},
     "fapte": b["produs"].get("fapte_din_fisa", []), "scene": scene,
     "cta_sus": t["cta_sus"], "cta_ecran": ecran_cta, "cta_voce": "", "subtitlu_cta": "", "cta_durata_min": 2.6,
     "cta_eticheta": "Produsul din clip", "fapte_scurte": fapte[:3],
     "cta_buton": "atentales.ro" if cid.startswith("AK_") or "_ATK" in cid else "Pe AtentAles.ro",
     "text": t["tiktok"], "texte": {"tiktok": t["tiktok"]}, "hashtaguri": tags,
     "text_pin": t["tiktok"], "titlu": b.get("titlu_scurt", "")[:90], "titlu_yt": b.get("titlu_scurt", "")[:90],
     "cadre_refolosite_motiv": "Versiunea scurtă TikTok (test 11–17.12): cadru Pexels verificat, în mișcare, ales pentru hook; nu există încă alt cadru verificat pe aceeași temă.",
     "comentariu": ""}


if __name__ == "__main__":
    for cid in sys.argv[1:] or sorted(TT):
        d = compact(cid)
        f = REPO / "scripts" / "clipuri_compacte" / f"{d['id']}.py"
        f.write_text(f"# TikTok scurt pentru {cid} (generat de scripts/tiktok_scurt.py)\nCLIP = {d!r}\n")
        subprocess.run([sys.executable, str(REPO / "scripts" / "fac_spec.py"), str(f)], check=True)
