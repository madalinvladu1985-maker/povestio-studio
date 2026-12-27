"""Specurile pentru 30.12 (ATOMKIT) pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261230_ak.py → istoria/*.json"""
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
def spec(id, dir, pers, voce, sc, handle, scurt, fapte, surse, ig, fb, th, yt, pin, tik, tags, cta, atom=False):
    u = f"https://atentales.ro/products/{handle}"; L = lambda r: f"{u}?utm_source={r}&utm_medium=short&utm_campaign=povestio&utm_content={id}"; d = id.split("_")
    pl = {"tiktok": {"text": f"{tik}\n{AI}\n{tags}"}, "instagram": {"text": f"{ig}\n{cta}\n{AI}\n{tags}"}, "facebook": {"text": f"{fb}\n{cta[:-1]}: {L('facebook')}\n{AI}\n{tags}"},
          "threads": {"text": f"{th}\n{AI}"}, "youtube": {"titlu": yt[0], "descriere": f"{yt[1]} {cta[:-1]}: {L('youtube')}\n{AI}"}, "pinterest": {"text": f"{pin} {cta} {AI}", "link": L("pinterest")}, "first_comment": ""}
    s = dict(id=id, v=1, dir=dir, personaj=pers, voce_nume=voce[0], voce_id=voce[1], titlu_scurt=scurt, programare=dict(data=f"{d[1][:4]}-{d[1][4:6]}-{d[1][6:]}", ora=f"{d[2][:2]}:{d[2][2:]}"),
             campanie="atomkit_brand" if atom else "istoria", scene=sc, platforme=pl, produs=dict(handle=handle, url=u, fapte_din_fisa=fapte), surse_istorice=surse)
    (RAD / "istoria").mkdir(exist_ok=True); (RAD / "istoria" / f"{id}.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
D = "verificari/demo/ist_20261230b"
DESC = "{atentales.ro|Atent Ales punct ro}."
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"

# 1. ATOMKIT 08:10 — mașina de spălat vase a lui Josephine Cochrane (brevet 1886): porțelanul ciobit
spec("AK_20261230_0810_IST09_FarfuriileCiobite", D, "priza", ("Bogdan Gamaleț", "NKQBjfoAhInP7Bjx6P7l"), [
 P("Mașina de spălat vase a apărut din cauza unor *farfurii ciobite!*", fond="galben", marime=[.84, 1.0], titluri=[T("CIOBITE?!", "ciobite", px=160)], efecte=[BOOM("ciobite")]),
 P("*Pe bune!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("Porțelanul ei se ciobea *la spălat!*", f("img_dw_ciob2", [.5, .45, 1], [.5, .38, .82]), titluri=[E("CIOBIT!", "rosu", "ciobea", y=1270)], efecte=[BOOM("spălat")]),
 I("Așa că a făcut coșuri *din sârmă!*", f("img_dw_sarma1", [.5, .45, 1], [.45, .4, .8]), titluri=[T("SÂRMĂ!", "sârmă", px=170)], efecte=[BOOM("sârmă")]),
 I("Plus apă fierbinte, *cu jet!* Uită-te!", f("img_dw_jet2", [.5, .45, 1], [.5, .3, .8]), titluri=[T("1886", "Plus", px=200), E("JET!", "teal", "jet", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Cafetieră, mixer, prăjitor. *O priză!*", f("img_dw_azi1", [.5, .5, 1], [.5, .6, .78]), titluri=[T("UNA?!", "priză")], efecte=[BOOM("priză")]),
 dict(tip="card", voce="Priza asta stă *în blat!*", fond="albastru", cadre=[dict(f="poza_O_3", box=[.12, .5, .9, .82])], titluri=[E("ÎNCORPORATĂ", "negru", "blat")], efecte=[dict(e="sus", la="blat")]),
 dict(tip="card", voce="Două prize și trei {USB-uri!|u-se-be-uri!}", fond="rosu", cadre=[dict(f="poza_O_1", box=[.02, .28, .98, .72])], titluri=[E("2 SCHUKO", "rosu", "Două"), E("USB-C + 2 × USB-A", "teal", "trei")]),
 dict(tip="card", voce="Un buton. *Și tai curentul!*", fond="teal", cadre=[dict(f="poza_O_2", box=[.12, .62, .9, .97])], titluri=[E("BUTON ON/OFF", "negru", "buton")], efecte=[dict(e="ding", la="curentul")]),
 dict(tip="cta", voce=f"Alege priza de blat cu buton pe {DESC}", f="poza_O_0", box=[.0, .1, 1.0, .9], sus="Alege priza de blat cu buton", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-2-prize-schuko-2-usb-a-1-usb-c-buton-on-off-neagra", "Farfuriile ciobite",
 ["2 prize Schuko, până la 2400 W", "2 × USB-A 5 V / 2 A, 1 × USB-C", "buton ON/OFF pentru întreruperea alimentării", "doză de încastrare inclusă, cablu 1,8 m, ștecher european", "neagră"],
 ["lemelson.mit.edu/resources/josephine-cochrane („set out to create the dishwasher after realizing her fine china would often chip when being scrubbed in the sink”; „In 1886, she patented her design”; apa cu săpun „would squirt up over the dishes”; Chicago 1893)",
  "en.wikipedia.org/wiki/Josephine_Cochrane („some of the heirloom dishes were chipped while being washed”; brevet 355,139 din 28.12.1886; „built wire compartments, each specially designed to fit either plates, cups, or saucers”; „the first to use water pressure instead of scrubbers”)"],
 "Mașina de spălat vase a pornit de la niște farfurii ciobite 🍽️\nJosephine Cochrane avea porțelan de familie care se ciobea la spălat. Așa că a construit coșuri din sârmă pe măsura farfuriilor, ceștilor și farfurioarelor, cu apă fierbinte cu săpun care țâșnea peste ele. A primit brevetul în 1886.\nAzi bucătăria are altă problemă: cafetieră, mixer, prăjitor și o singură priză pe perete. Priza ATOMKIT din clip se montează în blat: 2 prize Schuko, 2 USB-A, un USB-C și buton ON/OFF care întrerupe alimentarea.",
 "De unde a pornit mașina de spălat vase? Dintr-un porțelan ciobit 🍽️\n1. Josephine Cochrane avea farfurii de familie care se ciobeau la spălat.\n2. A construit coșuri din sârmă, fiecare pe măsura farfuriilor, ceștilor sau farfurioarelor.\n3. În loc de perii, a folosit apă cu săpun care țâșnea peste vase. Brevetul a venit în 1886.\nPentru bucătăria ta: priza ATOMKIT din clip se montează în blat, are 2 prize Schuko, 2 USB-A, un USB-C și un buton ON/OFF pentru întreruperea alimentării.\nTu câte aparate ai pe blat?",
 "Mașina de spălat vase a fost inventată de o femeie căreia i se ciobea porțelanul la spălat. Voi spălați vasele de mână sau la mașină? 🍽️",
 ("Mașina de spălat vase a apărut din cauza unor FARFURII CIOBITE", "Josephine Cochrane avea porțelan de familie care se ciobea la spălat, așa că a construit coșuri din sârmă pe măsura vaselor și a folosit apă cu săpun sub presiune. Brevetul: 1886. Priza încorporabilă în blat ATOMKIT din clip are 2 prize Schuko, 2 USB-A, un USB-C și buton ON/OFF."),
 "Mașina de spălat vase a pornit de la porțelanul ciobit, 1886. Azi: priză în blat cu 2 Schuko, 2 USB-A, USB-C și buton ON/OFF.", "Mașina de spălat vase, inventată din cauza unor farfurii ciobite. Știai? 🍽️",
 TAGS, "Alege priza de blat cu buton pe atentales.ro.", True)

# 2. ATOMKIT 17:22 — prima cameră web (Cambridge, 1991) filma o cafetieră
spec("AK_20261230_1722_IST10_CafetieraDePeWeb", D, "bec", ("Cristi Romana", "sGcPNcpR5PikknzyXcy7"), [
 P("Prima cameră web din lume filma *o cafetieră!*", fond="albastru", marime=[.82, .98], titluri=[T("O CAFETIERĂ?!", "cafetieră", px=130)], efecte=[BOOM("cafetieră")]),
 P("*Chiar așa!*", fond="rosu", marime=[1, 1.2], rot=-5, efecte=[BOOM()]),
 I("Cambridge. Programatorii mergeau *după cafea…*", f("img_cof_scara2", [.5, .45, 1], [.5, .35, .8]), titluri=[T("1991", "Cambridge", px=200), E("CAMBRIDGE", "rosu", "Cambridge", y=1270)], efecte=[BOOM("cafea")]),
 I("Și găseau cafetiera *goală!*", f("img_cof_gol2", [.5, .45, 1], [.5, .4, .82]), titluri=[T("GOALĂ!", "goală", px=170)], efecte=[BOOM("goală")]),
 I("Așa că au pus pe ea *o cameră!*", f("img_cof_cam2", [.5, .5, 1], [.4, .4, .8]), titluri=[E("ALB-NEGRU", "negru", "cameră", y=1270)], efecte=[BOOM("cameră")]),
 P("Apoi o vedea oricine, *pe internet!* Uită-te!", fond="teal", marime=[1, 1.15], rot=4, titluri=[T("PE INTERNET!", "internet", px=130)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Cafeaua și telefonul *se ceartă pe priză!*", f("img_cof_azi2", [.5, .5, 1], [.5, .55, .78]), titluri=[T("CEARTĂ!", "ceartă")], efecte=[BOOM("ceartă")]),
 dict(tip="card", voce="Aici ai trei prize, *în blat!*", fond="galben", cadre=[dict(f="poza_C_2", box=[.1, .32, 1.0, .85])], titluri=[E("3 PRIZE", "rosu", "trei")], efecte=[dict(e="sus", la="blat")]),
 dict(tip="card", voce="Telefonul, pe {USB-C.|u-se-be C.} *Rapid!*", fond="albastru", cadre=[dict(f="poza_C_3", box=[.15, .3, 1.0, .95])], titluri=[E("USB-C 18 W + 2 × USB-A", "teal", "Telefonul")], efecte=[dict(e="ding", la="Rapid")]),
 dict(tip="card", voce="Închizi capacul. *Gata!*", fond="mov", cadre=[dict(f="poza_C_7", box=[.2, .45, .9, .82])], titluri=[E("CAPAC DE PROTECȚIE", "negru", "capacul")], efecte=[BOOM("Gata")]),
 dict(tip="cta", voce=f"Alege priza de blat cu {{USB|u-se-be}} pe {DESC}", f="poza_C_1", box=[.0, .25, 1.0, .75], sus="Alege priza de blat cu USB", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-3-prize-usb-a-si-usb-c-18-w-capac-de-protectie-neagra", "Cafetiera de pe internet",
 ["3 prize", "2 × USB-A, 1 × USB-C, încărcare rapidă 18 W", "capac de protecție, protecție pentru copii", "montaj discret, încastrat în blat"],
 ["en.wikipedia.org/wiki/Trojan_Room_coffee_pot (webcam creat în 1991, la Universitatea Cambridge; ca să evite „the disappointment of finding the coffee machine empty after making the trip to the room”; „128×128 px greyscale camera”; pe web prin HTTP din noiembrie 1993; oprit pe 22 august 2001)",
  "cl.cam.ac.uk/coffee/qsf/timeline.html („Late 1991” camera; „November 1993” conectată la web; oprită pe 22 Aug 2001)"],
 "Prima cameră web din lume nu filma oameni. Filma o cafetieră ☕\nÎn 1991, la Universitatea Cambridge, programatorii se săturaseră să meargă până la cafetieră și s-o găsească goală. Așa că au îndreptat spre ea o cameră alb-negru și vedeau imaginea direct pe calculator. Din 1993, oricine o putea vedea pe internet.\nAzi, dimineața, cafetiera și încărcătorul de telefon se ceartă pe aceeași priză. Priza ATOMKIT din clip stă în blat: 3 prize, 2 USB-A și un USB-C cu încărcare rapidă de 18 W, sub un capac de protecție.",
 "Ghicește ce a filmat prima cameră web din lume ☕\nO cafetieră. În 1991, la Cambridge, niște programatori au pus o cameră alb-negru pe cafetiera din bucătăria lor, ca să nu mai meargă până acolo degeaba. Din 1993, imaginea putea fi văzută de oricine, pe internet.\nPentru blatul tău de dimineață: priza ATOMKIT din clip are 3 prize, 2 USB-A și un USB-C cu încărcare rapidă de 18 W, sub un capac de protecție.\nTu ce ai fi filmat primul?",
 "Prima cameră web din lume filma o cafetieră goală, la Cambridge, în 1991. Voi ce ați fi filmat? ☕",
 ("Prima cameră web din lume filma o CAFETIERĂ", "În 1991, la Universitatea Cambridge, programatorii au pus o cameră alb-negru pe cafetieră, ca să nu mai meargă degeaba până la ea; din 1993, imaginea a ajuns pe internet. Priza încorporabilă în blat ATOMKIT din clip are 3 prize, 2 USB-A și un USB-C cu încărcare rapidă de 18 W, sub un capac de protecție."),
 "Prima cameră web filma o cafetieră, 1991. Azi: priză în blat cu 3 prize, 2 USB-A și USB-C 18 W, capac de protecție.", "Ce crezi că a filmat prima cameră web din lume? ☕",
 TAGS, "Alege priza de blat cu USB pe atentales.ro.", True)
