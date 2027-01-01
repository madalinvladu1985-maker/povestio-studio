# Construieste info JSON pentru Metricool createScheduledPost din spec + manifest.
# Folosire: python scripts/metricool_postare.py <id_clip> <v> [ora_HH:MM]   (v = numarul randarii, pus ca ?v=<v> pe URL-ul MP4)
# 30.11 seara (Mădălin): 4 clipuri/zi; TikTok DOAR la sloturile cu "tiktok": true (08:00 și 17:00), ca postare SEPARATĂ,
# cu textul ei scurt (platforme.tiktok.text). Postarea principală = Instagram, Facebook, YouTube, Threads (fără TikTok).
# Ieșire: prima linie = data ISO; apoi câte o linie JSON pentru fiecare postare de creat: principala, [tiktok], pinterest.
import json, sys
from pathlib import Path
cid = sys.argv[1]; v = sys.argv[2] if len(sys.argv) > 2 else "1"
d = cid.split("_")[1]; data = f"{d[:4]}-{d[4:6]}-{d[6:]}"
s = json.load(open(next(iter([*Path("clipuri").glob(f"*/{cid}.json"), *Path("istoria").glob(f"{cid}.json")])))); m = json.load(open(f"publicat/{cid}.json"))
ora = sys.argv[3] if len(sys.argv) > 3 else s["programare"]["ora"]
prog = json.load(open("brands/atentales/brand.json")).get("program", {})
cu_tiktok = ora in prog.get("tiktok", [ora])
if prog.get("variabil") and data >= prog.get("de_la", "9999"):
    # 12.12 (Mădălin): din 14.12 ore variabile (povestio/ore_zilnice.py); TikTok la ambele clipuri, la aceeași oră
    cu_tiktok = True
pl = s["platforme"]; dt = f"{data}T{ora}:00"
tags = [t.lstrip('#') for t in pl["instagram"]["text"].split() if t.startswith('#')]
url = m["video_url"] + f"?v={v}"
baza = {"autoPublish": True, "draft": False, "descendants": [], "hasNotReadNotes": False, "shortener": False,
        "smartLinkData": {"ids": []}, "media": [url], "mediaAltText": [],
        "publicationDate": {"dateTime": dt, "timezone": "Europe/Bucharest"}}
main = {**baza, "text": pl["instagram"]["text"], "firstCommentText": pl.get("first_comment", ""),
        "providers": [{"network": n} for n in ("instagram", "facebook", "youtube", "threads")],
        "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True},
        "facebookData": {"type": "REEL", "title": s["titlu_scurt"]},
        "youtubeData": {"title": pl["youtube"]["titlu"][:100], "type": "short", "privacy": "public", "tags": tags,
                        "category": "HOWTO_STYLE", "madeForKids": False, "isAiGeneratedContent": True},
        "threadsData": {}}
# 02.12 (Mădălin): TikTok are ora lui — clipul cadou de 19:00 iese pe TikTok la 17:00 (brand.json → program.ora_tiktok)
ora_tik = prog.get("ora_tiktok", {}).get(ora, ora)
tik = {**baza, "publicationDate": {"dateTime": f"{data}T{ora_tik}:00", "timezone": "Europe/Bucharest"}, "text": pl["tiktok"]["text"], "firstCommentText": "", "providers": [{"network": "tiktok"}],
       "tiktokData": {"title": s["titlu_scurt"][:90], "isAigc": True, "commercialContentOwnBrand": True,
                      "privacyOption": "PUBLIC_TO_EVERYONE"}}
pin = {**baza, "text": pl["pinterest"]["text"][:500], "firstCommentText": "", "providers": [{"network": "pinterest"}],
       "pinterestData": {"boardId": "267823577779759925", "pinTitle": s["titlu_scurt"][:100], "pinLink": pl["pinterest"]["link"],
                         "pinNewFormat": True, "isAiGenerated": True, "isAiGeneratedPerson": False}}
if s.get("campanie") == "atomkit":
    # Campania ATOMKIT (05.12): TikTok, Instagram, Facebook, YouTube la fiecare slot; fără Threads și Pinterest
    main["providers"] = [{"network": n} for n in ("instagram", "facebook", "youtube")]
    main.pop("threadsData", None); cu_tiktok = True; tik["publicationDate"] = baza["publicationDate"]
if s.get("campanie") == "atomkit_brand":
    # Brandul ATOMKIT din Metricool (blogId 8595258, Mădălin 05.12). Rețelele = cele conectate ACUM pe brand
    # (getBrandSettings → networksData), date ca argument: --retele=tiktok,instagram,facebook,youtube,threads[,pinterest]
    # Pinterest cere și --pin-board=<id> (boardul ATOMKIT). Toate la aceeași oră. TikTok = postare separată cu textul lui.
    ret = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--retele=")), "tiktok").split(",")
    board = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--pin-board=")), "")
    tik["publicationDate"] = baza["publicationDate"]; pin["publicationDate"] = baza["publicationDate"]
    print(dt + "+02:00   (brand ATOMKIT, blogId 8595258, rețele: " + ",".join(ret) + ")")
    if "tiktok" in ret: print(json.dumps(tik, ensure_ascii=False))
    princ = [n for n in ("instagram", "facebook", "youtube", "threads") if n in ret]
    if princ:
        main["providers"] = [{"network": n} for n in princ]
        for n, k in (("instagram", "instagramData"), ("facebook", "facebookData"), ("youtube", "youtubeData"), ("threads", "threadsData")):
            if n not in princ: main.pop(k, None)
        main["firstCommentText"] = ""
        # 07.12: Facebook conectat pe ATOMKIT → linkul colecției după CTA (ca la Atent Ales)
        L = "https://atentales.ro/collections/casa-bucatarie-prize"
        if L not in main["text"]: main["text"] = main["text"].replace("pe atentales.ro.\n", f"pe atentales.ro. {L}\n", 1)
        print(json.dumps(main, ensure_ascii=False))
    if "pinterest" in ret:
        if not board: print("# Pinterest conectat, dar fără --pin-board=<id>: află boardul ATOMKIT și reia", file=sys.stderr)
        else:
            pin["pinterestData"]["boardId"] = board; print(json.dumps(pin, ensure_ascii=False))
    necunoscute = [n for n in ret if n not in ("tiktok", "instagram", "facebook", "youtube", "threads", "pinterest")]
    if necunoscute: print("# Rețele conectate fără șablon (fă postarea după schema createScheduledPost): " + ",".join(necunoscute), file=sys.stderr)
    raise SystemExit
assert len(main["text"]) <= 2200
# 02.01.2027: Threads acceptă max. 500 de caractere → la textele principale mai lungi, Threads căzuse cu
# „Media container not created” (29.12–01.01). Threads iese din postarea principală și devine postare separată,
# la aceeași oră, cu textul scurt platforme.threads.text și eticheta AI.
th = None
if any(p["network"] == "threads" for p in main["providers"]):
    main["providers"] = [p for p in main["providers"] if p["network"] != "threads"]; main.pop("threadsData", None)
    tt = pl.get("threads", {}).get("text") or pl["instagram"]["text"]
    th = {**baza, "text": tt[:500], "firstCommentText": "", "providers": [{"network": "threads"}], "threadsData": {"isAiGenerated": True}}
print(dt + "+02:00" + (f"   (TikTok: {data}T{ora_tik}:00+02:00)" if cu_tiktok else ""))
for p in [main] + ([tik] if cu_tiktok else []) + ([] if s.get("campanie") == "atomkit" else [pin]) + ([th] if th else []):
    print(json.dumps(p, ensure_ascii=False))
raise SystemExit
assert len(main["text"]) <= 500
print(dt + "+02:00" + (f"   (TikTok: {data}T{ora_tik}:00+02:00)" if cu_tiktok else ""))
for p in [main] + ([tik] if cu_tiktok else []) + [pin]:
    print(json.dumps(p, ensure_ascii=False))
