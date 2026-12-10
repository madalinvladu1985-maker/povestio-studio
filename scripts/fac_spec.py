"""Construiește un spec v4 dintr-un dict compact. Uz: python fac_spec.py clip.py"""
import json, sys, runpy, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = runpy.run_path(sys.argv[1])["CLIP"]
BRAND = C.get("brand", "atentales")
B = json.load(open(f"{REPO}/brands/{BRAND}/brand.json"))
DOM = B.get("domeniu", "AtentAles.ro")          # cum apare pe ecran
SITE = B.get("site", "https://atentales.ro")      # pentru linkuri
cat = json.load(open(f"{REPO}/catalog/{BRAND}.json"))
p = [x for x in cat["produse"] if x["handle"] == C["handle"]][0]
F = "https://www.figma.com/api/mcp/asset/{}.jpg"
cid = C["id"]; data = C["data"]; ora = C["ora"]
url_cat = f"{SITE}/collections/{C['categorie']}"
def utm(r): return f"{url_cat}?utm_source={r}&utm_medium=short&utm_campaign=povestio&utm_content={cid}"
V5 = C.get("motor") == 5   # „produsul întâi” (Mădălin, 03.12): poze de pe site, fără ilustrații, 15–25 s
if V5:
    C.setdefault("cta_ecran", C["cta"]["ecran"]); C.setdefault("cta_sus", ""); C.setdefault("cta_voce", C["cta"]["voce"])
scene = []
for s in (C["scene"] if not V5 else []):
    s = dict(s)
    if "il" in s:
        s["ilustratie_url"] = F.format(s.pop("il")); s["ilustratie_personaj"] = False
    s.setdefault("decor", "hartie")
    scene.append(s)
cta_s = {"tip": "cta", "decor": "hartie", "ecran": C["cta_ecran"], "marime_ecran": 80,
         "produs": {"x": 540, "baza": 1170, "latime": 420, "inaltime_max": 640, "start": 0.2},
         "cta": {"sus": C["cta_sus"], "domeniu": DOM}, "voce": C["cta_voce"], "durata_min": C.get("cta_durata_min", 4.2),
         # finalul „studio” (aprobat 29.11): eticheta mică, cele 3 fapte scurte din fișă, butonul acordat cu produsul
         "studio": {"eticheta": C.get("cta_eticheta", "Produsul din clip"),
                    "fapte": C.get("fapte_scurte", []),
                    "buton": C.get("cta_buton", f"Găsește-l pe {DOM}")}}
if C.get("subtitlu_cta"): cta_s["subtitlu"] = C["subtitlu_cta"]
if V5:
    for s in C["scene"]:
        s = dict(s); pp = p
        if s.get("handle"):  # campania ATOMKIT: clipurile despre gamă arată mai multe modele
            hh = s.pop("handle"); pp = [x for x in cat["produse"] if x["handle"] == hh][0]
        s["imagine"] = {"url": pp["imagini"][s.pop("poza", 0)]}
        scene.append(s)
    k = C["cta"]
    cta_s = {"tip": "cta", "fond": "deschis", "imagine": {"url": p["imagini"][k.get("poza", 0)]}, "ecran": k["ecran"],
             "voce": k["voce"], "studio": {"fapte": k.get("fapte", []), "buton": k.get("buton", f"Alege-l pe {DOM}")}}
    if k.get("subtitlu"): cta_s["subtitlu"] = k["subtitlu"]
scene.append(cta_s)
AI = "Conținut realizat cu ajutorul AI."
corp = C["text"]  # hook + sfaturi + CTA (fără AI, fără hashtaguri)
tags = C["hashtaguri"]
prod = {"handle": p["handle"], "url": p["url"], "imagine_url": p["imagini"][C.get("poza", 0)],
        "imagine_principala_url": p["imagini"][C.get("poza_cta", 0)], "fapte_din_fisa": C["fapte"]}
for k in ("imagine_zona", "imagine_punct"):
    if k in C: prod[k] = C[k]
def T(retea): return C.get("texte", {}).get(retea, corp)
spec = {
 "id": cid, "brand": BRAND, "versiune_motor": 5 if V5 else 4,
 "unghi_marketing": C["unghi"], "stare_emotionala": C["stare_txt"],
 "produs": prod,
 "cta": {"sus": C["cta_sus"], "categorie": C["categorie_titlu"], "domeniu": DOM, "url_categorie": url_cat},
 "programare": {"data": data, "ora": ora},
 "tinta_caractere_voce": C["tinta"], "voce_id": C["voce_id"],
 "aspect": ({} if V5 else {**{"fundal_ai": {"model": "figma"}, "pasi_y": 1120}}) | C.get("aspect", {}),
 "scene": scene,
 "sursa_personaje": "poze de pe site" if V5 else "ilustratii AI (Figma, gemini-3.1-flash-lite-image)",
 "personaj_descriere": C.get("personaj", ""),
 "varianta": {"hook_tip": C["hook_tip"], "text": "v6_produs_intai" if V5 else C.get("stil_text", "v5_bucla" if C["data"] >= "2026-11-30" else "v4"),
              "deschidere": "produs_primul_cadru" if V5 else "personaj_situatie", "mix_scene": "poze_site" if V5 else "ilustratii_miscatoare",
              "categorie": C["categorie"], "stil": "produs_intai" if V5 else "poveste_ilustrata", "stare": C["stare"],
              "avatar": C.get("avatar", ""), "unghi": C.get("unghi", ""), "registru": C.get("registru", "")},
 "platforme": {
  # 30.11 (Mădălin): text diferit pe fiecare rețea, în stilul care prinde acolo (C["texte"][retea]); altfel textul comun
  "tiktok": {"text": f"{T('tiktok')}\n{AI}\n{tags}"},
  "instagram": {"text": f"{T('instagram')}\n{AI}\n{tags}"},
  "facebook": {"text": f"{T('facebook')} {utm('facebook')}\n{AI}\n{tags}"},
  "threads": {"text": f"{T('threads')}\n{AI}"},
  "youtube": {"titlu": C["titlu_yt"], "descriere": f"{T('youtube')} {utm('youtube')}\n{AI}"},
  "pinterest": {"text": f"{C['text_pin']} {AI}", "link": utm("pinterest")},
  "first_comment": C["comentariu"]},
 "titlu_scurt": C["titlu"],
}
if C.get("campanie"): spec["campanie"] = C["campanie"]
# 11.12 (Mădălin, test 7 zile): versiunea scurtă doar pentru TikTok (id …_TT): 12–18 s, mișcare în prima secundă,
# CTA doar scris (fără voce). Înlocuiește media postării TikTok a clipului de bază (`versiune_de`).
if C.get("format_tiktok"):
    spec["format_tiktok"] = True; spec["versiune_de"] = C["versiune_de"]
    spec["platforme"] = {"tiktok": spec["platforme"]["tiktok"], "first_comment": ""}
if C.get("cadre_refolosite_motiv"): spec["cadre_refolosite_motiv"] = C["cadre_refolosite_motiv"]
# 30.11 (Mădălin): vocile masculine pe modelul Multilingual — pronunță româna corect (Flash: „Shedința”, „Attent ALS”)
_v = B.get("voce", {})
if C["voce_id"] in {x["id"] for x in _v.get("voci_masculine", [])} and _v.get("elevenlabs_model_masculin"):
    spec["voce_setari"] = {"elevenlabs_model": _v["elevenlabs_model_masculin"]}
if C.get("voce_setari"): spec["voce_setari"] = C["voce_setari"]
out = f"{REPO}/clipuri/{'demo' if '_DEMO_' in cid else data}/{cid}.json"
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out, "voce:", sum(len(s["voce"]) for s in scene), "tiktok:", len(spec["platforme"]["tiktok"]["text"]))
