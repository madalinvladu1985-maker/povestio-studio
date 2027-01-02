"""Specurile pentru 03.01.2027 (ATOMKIT) pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20270103_ak.py → istoria/*.json"""
import json
from pathlib import Path
RAD = Path(__file__).resolve().parent.parent
AI = "Conținut realizat cu ajutorul AI."
P = lambda *t, **k: dict(tip="personaj", voce=t[0], **k)
I = lambda v, *im, **k: dict(tip="imagine", voce=v, imagini=list(im), **k)
def f(n, a, b=None, **k): return dict(f=n, cam=a, **({"cam2": b} if b else {}), **k)
def T(t, la=None, **k): return dict(t=t, la=la, **k)
def E(t, c, la=None, **k): return dict(t=t, eticheta=c, la=la, **k)
BOOM = lambda la=None: dict(e="boom", la=la)
def spec(id, dir, pers, voce, sc, handle, scurt, fapte, surse, ig, fb, th, yt, pin, tik, tags, cta, atom=False, v=1):
    u = f"https://atentales.ro/products/{handle}"; L = lambda r: f"{u}?utm_source={r}&utm_medium=short&utm_campaign=povestio&utm_content={id}"; d = id.split("_")
    pl = {"tiktok": {"text": f"{tik}\n{AI}\n{tags}"}, "instagram": {"text": f"{ig}\n{cta}\n{AI}\n{tags}"}, "facebook": {"text": f"{fb}\n{cta[:-1]}: {L('facebook')}\n{AI}\n{tags}"},
          "threads": {"text": f"{th}\n{AI}"}, "youtube": {"titlu": yt[0], "descriere": f"{yt[1]} {cta[:-1]}: {L('youtube')}\n{AI}"}, "pinterest": {"text": f"{pin} {cta} {AI}", "link": L("pinterest")}, "first_comment": ""}
    s = dict(id=id, v=v, dir=dir, personaj=pers, voce_nume=voce[0], voce_id=voce[1], titlu_scurt=scurt, programare=dict(data=f"{d[1][:4]}-{d[1][4:6]}-{d[1][6:]}", ora=f"{d[2][:2]}:{d[2][2:]}"),
             campanie="atomkit_brand" if atom else "istoria", scene=sc, platforme=pl, produs=dict(handle=handle, url=u, fapte_din_fisa=fapte), surse_istorice=surse)
    (RAD / "istoria").mkdir(exist_ok=True); (RAD / "istoria" / f"{id}.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
D = "verificari/demo/ist_20270103b"
DESC = "{atentales.ro|Atent Ales punct ro}."
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"


# 1. ATOMKIT 08:04 — lipiciul slab al lui Spencer Silver (3M, 1968) + semnele de carte ale lui Art Fry → Post-it
spec("AK_20270103_0804_IST17_LipiciulRatat", D, "bec", ("Bogdan Gamaleț", "NKQBjfoAhInP7Bjx6P7l"), [
 P("Bilețelele galbene au pornit *de la un eșec!*", fond="galben", marime=[.84, 1.0], titluri=[T("UN EȘEC?!", "eșec", px=170)], efecte=[BOOM("eșec")]),
 P("*Pe bune!*", fond="rosu", marime=[1.05, 1.3], rot=-5, efecte=[BOOM()]),
 I("{1968.|O mie nouă sute șaizeci și opt.} Un chimist vrea lipici tare. *Nu ține!*", f("img_ps_19682", [.5, .45, 1], [.5, .38, .82]), titluri=[T("1968", px=210)], efecte=[BOOM("ține")]),
 I("*Stă pe raft!*", f("img_ps_raft1", [.68, .55, .6], [.66, .5, .55]), titluri=[E("PE RAFT", "negru", "raft", y=1270)], efecte=[BOOM("raft")]),
 I("Colegul cântă în cor. *Semnele îi zboară!*", f("img_ps_cor2", [.5, .45, 1], [.5, .35, .8]), titluri=[E("ZBOARĂ!", "rosu", "zboară", y=1270)], efecte=[BOOM("zboară")]),
 I("Hârtie galbenă. *Doar asta aveau!* Uită-te!", f("img_ps_galben1", [.6, .45, .65], [.6, .4, .6]), titluri=[E("HÂRTIE GALBENĂ", "negru", "galbenă", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? *Cabluri peste tot!*", f("img_ps_azi2", [.5, .5, 1], [.5, .6, .78]), titluri=[T("CABLURI?!", "Cabluri", px=170)], efecte=[BOOM("Cabluri")]),
 dict(tip="card", voce="Pui telefonul. *Se încarcă!*", fond="albastru", cadre=[dict(f="poza_Q_4", box=[.02, .5, .98, .85])], titluri=[E("WIRELESS QI", "teal", "telefonul")], efecte=[dict(e="sus", la="încarcă")]),
 dict(tip="card", voce="Două prize Schuko. *Și trei {USB!|u-se-be!}*", fond="rosu", cadre=[dict(f="poza_Q_3", box=[.0, .55, 1.0, .85])], titluri=[E("2 SCHUKO", "rosu", "Schuko"), E("USB-C + 2 × USB-A", "teal", "trei")]),
 dict(tip="card", voce="Capacul glisează. *Și gata!*", fond="teal", cadre=[dict(f="poza_Q_2", box=[.05, .45, .98, .78])], titluri=[E("CAPAC GLISANT", "negru", "Capacul")], efecte=[dict(e="ding", la="gata")]),
 dict(tip="cta", voce=f"Alege priza cu capac glisant pe {DESC}", f="poza_Q_1", box=[.0, .34, 1.0, .64], sus="Alege priza cu capac glisant", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-capac", "Lipiciul ratat",
 ["2 prize Schuko, putere totală 2400 W", "1 × USB-C, 2 × USB-A", "încărcare wireless Qi pentru telefoanele compatibile", "capac glisant care protejează prizele de praf", "cablu 1,8 m, neagră"],
 ["lemelson.mit.edu/resources/art-fry-spencer-silver („In 1968, Silver developed a high-quality but \"low-tack\" adhesive”; ideea lui Fry: semnele de carte din cartea de imnuri; „in 1980, Post-it® Notes were introduced nationwide”)",
  "post-it.com/3M/en_US/post-it/contact-us/about-us/ (Silver: „we wanted to develop bigger, stronger, tougher adhesives… This was none of those”; Fry, repetițiile corului de miercuri; „Canary Yellow color was chosen by happenstance — a lab next door only had scrap yellow paper on hand”)",
  "npr.org/2014/07/26/335402996 (Silver „didn't know what to do with it”; semnele lui Fry cădeau din carte; hârtia galbenă era singura la îndemână). Anul ideii lui Fry nu e dat clar → nefolosit; „laboratorul lor / de alături” contradictoriu → clipul spune „doar asta aveau”."],
 "Bilețelele galbene lipicioase au pornit de la un lipici „ratat” 📒\nÎn 1968, un chimist de la 3M încerca un adeziv puternic. I-a ieșit unul slab, care se dezlipea ușor. Ani la rând nimeni n-a știut ce să facă cu el. Apoi un coleg, Art Fry, s-a săturat că îi cad semnele din cartea de la cor. Hârtia a ieșit galbenă pentru că doar asta aveau la îndemână.\nPriza ATOMKIT din clip se montează în blat: 2 prize Schuko, USB-C, 2 USB-A, încărcare wireless Qi și capac glisant.",
 "Știai că bilețelele galbene au pornit de la un eșec? 📒\n1. 1968: Spencer Silver, chimist la 3M, voia un lipici tare. A obținut unul slab.\n2. Lipiciul a stat pe raft, fără folos.\n3. Colegul lui, Art Fry, cânta în cor și semnele îi cădeau din carte. Le-a dat lipici. Hârtia era galbenă pentru că doar asta aveau.\nPentru biroul plin de cabluri: priza ATOMKIT din clip se încorporează în blat, cu 2 prize Schuko, USB-C, 2 USB-A, încărcare wireless Qi pentru telefoanele compatibile și capac glisant care protejează prizele de praf.\nVoi câte bilețele aveți acum pe birou?",
 "Lipiciul de pe bilețelele galbene a fost inventat în 1968 din greșeală: chimistul voia unul tare și i-a ieșit unul slab. Hârtia e galbenă pentru că doar asta aveau. Voi câte bilețele aveți pe birou? 📒",
 ("Bilețelele galbene au pornit de la un LIPICI RATAT (1968)", "În 1968, un chimist de la 3M voia un lipici puternic și a obținut unul slab. Un coleg l-a pus pe semnele de carte de la cor, iar hârtia a ieșit galbenă pentru că doar asta aveau. Priza ATOMKIT din clip se montează în blat: 2 prize Schuko, USB-C, 2 USB-A, încărcare wireless Qi și capac glisant."),
 "Bilețelele galbene lipicioase au pornit de la un lipici slab (1968). Azi: priză în blat cu 2 Schuko, USB-C, 2 USB-A, wireless Qi și capac glisant.", "De ce crezi că bilețelele sunt galbene? 📒",
 TAGS, "Alege priza cu capac glisant pe atentales.ro.", True, v=3)

# 2. ATOMKIT 17:28 — John O'Sullivan căuta semnale de la găuri negre care explodează; matematica (Fourier) a folosit-o apoi la Wi-Fi (CSIRO, brevet 1992/1996)
spec("AK_20270103_1728_IST18_WifiDinGauriNegre", D, "priza", ("Cristi Romana", "sGcPNcpR5PikknzyXcy7"), [
 P("{Wi-Fi-ul|Uai-fai-ul} tău are legătură *cu găurile negre!*", fond="albastru", marime=[.84, 1.0], titluri=[T("GĂURI NEGRE?!", "negre", px=130)], efecte=[BOOM("negre")]),
 P("*Nu glumesc!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("Anii {'70.|șaptezeci.} Un inginer *ascultă cerul!*", f("img_wf_19701", [.5, .45, 1], [.5, .38, .82]), titluri=[T("ANII '70", px=180)], efecte=[BOOM("cerul")]),
 I("Caută găuri negre care explodează. *Nimic!*", f("img_wf_gaura1", [.5, .45, 1], [.45, .4, .8]), titluri=[E("NIMIC!", "rosu", "nimic", y=1270)], efecte=[BOOM("nimic")]),
 I("Apoi, *aceeași matematică prinde undele din casă!* Uită-te!", f("img_wf_ecou2", [.5, .45, 1], [.5, .35, .8]), titluri=[E("ACEEAȘI MATEMATICĂ", "negru", "matematică", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? *Telefonul pe zero!*", f("img_wf_azi2", [.5, .5, 1], [.5, .6, .78]), titluri=[T("0%?!", "zero", px=200)], efecte=[BOOM("zero")]),
 dict(tip="card", voce="*O priză Schuko!*", fond="mov", cadre=[dict(f="poza_N_2", box=[.0, .42, 1.0, .86])], titluri=[E("1 SCHUKO", "rosu", "Schuko")], efecte=[dict(e="sus", la="Schuko")]),
 dict(tip="card", voce="Două {USB-A.|u-se-be A.} *Și fără fir!*", fond="roz", cadre=[dict(f="poza_N_3", box=[.0, .3, 1.0, .9])], titluri=[E("2 × USB-A + WIRELESS", "teal", "Două")]),
 dict(tip="card", voce="Lângă pat. *Fără prelungitor!*", fond="galben", cadre=[dict(f="poza_N_4", box=[.0, .3, 1.0, .9])], titluri=[E("WIRELESS 15 W", "negru", "pat")], efecte=[dict(e="ding", la="prelungitor")]),
 dict(tip="cta", voce=f"Alege priza neagră cu wireless pe {DESC}", fond="mov", f="poza_N_0", box=[.02, .2, .98, .8], sus="Alege priza neagră cu wireless", jos="pe atentales.ro")],
 "priza-incorporabila-atomkit-incarcare-wireless-1-priza-schuko-2-usb-a-neagra", "Wi-Fi-ul din găurile negre",
 ["1 priză Schuko 16 A", "2 porturi USB-A 5 V / 2,1 A", "încărcare wireless până la 15 W pentru telefoane compatibile", "până la 3 dispozitive la încărcat deodată, plus un aparat în priză", "montaj în birou, noptieră sau blat de bucătărie; placă neagră mată 195 × 60 mm"],
 ["stories.scienceinpublic.com.au/2010/astronomy-computer/ („John O'Sullivan's search for exploding black holes led to fast, reliable Wi-Fi”; „didn't find the black holes”; cerere de brevet 1992, brevet SUA 1996)",
  "nma.gov.au/defining-moments/resources/wi-fi (O'Sullivan, inginer australian în radioastronomie, Olanda, anii 1970; „the Fourier Transform equation that O'Sullivan had worked on in the 1970s” folosită la undele radio de putere mică; echipa nouă în 1990; brevet 1992, SUA 1996)",
  "csiro.au/en/research/technology-space/it/Wireless-LAN (ecoul undelor care se lovesc de pereți distorsiona semnalul; „Fourier algorithms, the same mathematics used by astronomers… black holes”). Clipul spune „are legătură”, nu „a inventat Wi-Fi-ul”; anul exact din anii '70 și Hawking nefolosite."],
 "Wi-Fi-ul de acasă are legătură cu găurile negre 🌌\nÎn anii '70, inginerul australian John O'Sullivan căuta semnale de la găuri negre care explodează. Nu le-a găsit. Dar matematica folosită atunci l-a ajutat în anii '90, la CSIRO, să rezolve ecoul undelor radio care se lovesc de pereți. Așa s-a născut o parte din tehnologia Wi-Fi.\nPriza ATOMKIT neagră din clip se montează în mobilier: 1 priză Schuko, 2 USB-A și încărcare wireless până la 15 W pentru telefoanele compatibile.",
 "Ce legătură au găurile negre cu Wi-Fi-ul tău? 🌌\nÎn anii '70, un inginer australian, John O'Sullivan, asculta cerul după semnale de la găuri negre care explodează. N-a găsit nimic. În anii '90 a folosit aceeași matematică pentru undele radio care sar de pereți în casă, iar echipa lui a brevetat tehnologia.\nAi Wi-Fi, dar telefonul e pe zero? Priza ATOMKIT neagră din clip se încorporează în birou, noptieră sau blat: 1 priză Schuko, 2 USB-A și încărcare wireless până la 15 W pentru telefoanele compatibile.\nVoi unde vă încărcați telefonul seara?",
 "Un inginer australian căuta în anii '70 găuri negre care explodează. N-a găsit nimic, dar aceeași matematică l-a ajutat apoi la Wi-Fi. Voi ce faceți întâi când telefonul e pe zero? 🌌",
 ("Wi-Fi-ul are legătură cu GĂURILE NEGRE: povestea lui John O'Sullivan", "În anii '70, John O'Sullivan căuta semnale de la găuri negre care explodează. N-a găsit nimic, dar matematica folosită atunci l-a ajutat în anii '90 să rezolve ecoul undelor radio din casă, pentru Wi-Fi. Priza ATOMKIT neagră din clip se montează în mobilier: 1 priză Schuko, 2 USB-A și încărcare wireless până la 15 W."),
 "Wi-Fi-ul are legătură cu găurile negre (John O'Sullivan, CSIRO). Azi: priză în mobilier cu 1 Schuko, 2 USB-A și încărcare wireless până la 15 W.", "Ce crezi că au găurile negre cu Wi-Fi-ul? 🌌",
 TAGS.replace("#prizaincorporabila", "#prizawireless"), "Alege priza neagră cu wireless pe atentales.ro.", True)
