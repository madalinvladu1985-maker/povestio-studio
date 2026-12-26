"""Specurile pentru 28.12 (ATOMKIT) pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261228_ak.py → istoria/*.json"""
import json, re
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
D = "verificari/demo/ist_20261228b"
DESC = "{atentales.ro|Atent Ales punct ro}."
TAGS1 = "#stiaica #curiozitati #incarcarewireless #prizaincorporabila #atomkit"
TAGS2 = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"

# 1. ATOMKIT 08:03 — „Qi” = cuvântul chinezesc pentru energia care curge
spec("AK_20261228_0803_IST05_NumeChinezesc", D, "telefon", ("Liviu Mihai", "Q1khAM9K4Mi6p5TK0ueC"), [
 P("Încărcarea wireless are nume *chinezesc!*", fond="galben", marime=[.84, 1.0], titluri=[T("CHINEZESC?!", "chinezesc", px=150)], efecte=[BOOM("chinezesc")]),
 P("*Pe bune!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("Se scrie {Qi.|Q, I.} În chineză: *energia care curge!*", f("img_qi_energie1", [.5, .45, 1], [.5, .35, .82]), titluri=[T("QI", "scrie", px=230), E("= ENERGIA CARE CURGE", "rosu", "energia", y=1270)], efecte=[BOOM("energia")]),
 I("Inginerii l-au ales pentru încărcarea *fără fir!*", f("img_qi_ingineri2", [.5, .45, 1], [.5, .38, .82]), titluri=[T("FĂRĂ FIR!", "fără", px=150)], efecte=[BOOM("fără")]),
 P("Și se citește *ci!* Uită-te!", fond="teal", marime=[1, 1.15], rot=-4, titluri=[T("„CI”!", "citește", px=190)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Cauți cablul *prin toată casa!*", f("img_qi_azi1", [.5, .5, 1], [.45, .55, .75]), titluri=[T("IAR?!", "cablul")], efecte=[BOOM("toată")]),
 I("Priza asta stă *în birou!*", f("poza_W_3", [.5, .55, .56], [.5, .58, .44], rapid=True), titluri=[E("ÎNCASTRATĂ", "negru", "birou")], efecte=[dict(e="sus", la="birou")]),
 I("Două prize. Trei {USB-uri.|u-se-be-uri.}", f("poza_W_5", [.5, .55, .58], [.6, .58, .46]), titluri=[E("2 SCHUKO", "rosu", "Două"), E("2 × USB-A + 1 × USB-C", "teal", "Trei")]),
 I("Pui telefonul. *Se încarcă!*", f("poza_W_0", [.5, .5, .56], [.35, .4, .44]), titluri=[E("WIRELESS QI", "negru", "încarcă")], efecte=[dict(e="ding", la="încarcă")]),
 dict(tip="cta", voce=f"Alege priza cu wireless {{Qi|ci}} pe {DESC}", f="poza_W_1", box=[.05, .3, .97, .75], sus="Alege priza cu wireless Qi", jos="pe atentales.ro")],
 "priza-incastrabila-atomkit-incarcare-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-alba", "Wireless cu nume chinezesc", ["2 prize Schuko", "2 × USB-A, 1 × USB-C", "încărcare wireless standard Qi, accesibilă și cu capacul închis", "capac rabatabil, montaj încastrat, cablu 1,8 m", "albă"],
 ["en.wikipedia.org/wiki/Qi_(standard) (numele vine din cuvântul chinezesc qi, „flux de energie”; standard al Wireless Power Consortium)", "mouser.com/applications/wireless-charging („Qi (pronounced \"Chee\") is the global wireless charging standard developed and licensed by the Wireless Power Consortium”); engadget.com 2009-08-18 („Wireless power standard almost here, named Qi”)"],
 "Când pui telefonul pe un încărcător wireless, folosești un cuvânt chinezesc ⚡\nStandardul se numește Qi și se citește „ci”: în chineză, qi înseamnă energia care curge. Numele l-au ales inginerii care au pus la punct încărcarea fără fir.\nCapitolul de azi stă în birou: priza încastrabilă ATOMKIT, albă, cu 2 prize Schuko, 2 USB-A, un USB-C și încărcare wireless Qi, accesibilă și cu capacul închis.",
 "Știai cum se citește Qi, standardul de încărcare wireless? ⚡\n„Ci”. E un cuvânt chinezesc care înseamnă energia care curge.\nÎn priza ATOMKIT din clip îl găsești lângă 2 prize Schuko, 2 porturi USB-A și un USB-C, sub un capac rabatabil. Zona wireless rămâne accesibilă și cu capacul închis.\nTu cum îl citeai până acum?",
 "Qi, de la încărcarea wireless, se citește „ci” și înseamnă în chineză energia care curge. Voi cum îl citeați? ⚡",
 ("Încărcarea wireless are nume CHINEZESC? Ce înseamnă Qi", "Qi, standardul de încărcare wireless, se citește „ci” și vine din cuvântul chinezesc pentru energia care curge. Priza încastrabilă ATOMKIT din clip are 2 prize Schuko, 2 USB-A, un USB-C și încărcare wireless Qi, accesibilă și cu capacul închis."),
 "Qi se citește „ci” și înseamnă energia care curge. Priză încastrabilă albă cu wireless Qi, 2 prize Schuko, 2 USB-A și USB-C.", "Tu cum citeai „Qi”? ⚡", TAGS1, "Alege priza cu wireless Qi pe atentales.ro.", True)

# 2. ATOMKIT 17:05 — primul prăjitor electric prăjea doar o parte
spec("AK_20261228_1705_IST06_PrajitorulPeOParte", D, "priza", ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"), [
 P("Primul prăjitor de pâine prăjea *doar o parte!*", fond="albastru", marime=[.82, .98], titluri=[T("O PARTE?!", "parte", px=160)], efecte=[BOOM("parte")]),
 P("*Serios!*", fond="rosu", marime=[1, 1.2], rot=-5, efecte=[BOOM()]),
 I("Întorceai felia *cu mâna!*", f("img_toast_flip1", [.5, .45, 1], [.5, .38, .82], gri=True), titluri=[T("CU MÂNA!", "felia", px=150)], efecte=[BOOM("mâna")]),
 I("Te luai cu vorba? *Cărbune!*", f("img_toast_burn1", [.5, .45, 1], [.55, .35, .8], gri=True), titluri=[T("CĂRBUNE!", "Cărbune", px=160)], efecte=[BOOM("Cărbune")]),
 I("Un mecanic s-a săturat. Uită-te: *sare singur!*", f("img_toast_strite1", [.5, .45, 1], [.5, .3, .8]), titluri=[T("HOP!", "sare", px=200)], efecte=[dict(e="sus", la="sare")]),
 I("Și tu? Prăjitor, fierbător. *O priză!*", f("img_toast_azi1", [.5, .5, 1], [.45, .55, .75]), titluri=[T("UNA?!", "priză")], efecte=[BOOM("priză")]),
 I("Priza asta stă *în blat!*", f("poza_C_2", [.5, .5, .56], [.5, .5, .44], rapid=True), efecte=[dict(e="sus", la="blat")]),
 I("Trei prize. Plus {USB-A|u-se-be A} și {USB-C.|u-se-be C.}", f("poza_C_1", [.5, .5, .58], [.62, .55, .46]), titluri=[E("3 PRIZE", "rosu", "Trei"), E("USB-A + USB-C 18 W", "teal", "Plus")]),
 I("Capacul jos. *Blat liber!*", f("poza_C_7", [.5, .5, .56], [.5, .55, .46]), titluri=[T("GATA!", "liber")], efecte=[BOOM("liber")]),
 dict(tip="cta", voce=f"Alege priza pentru toate aparatele pe {DESC}", f="poza_C_0", box=[.02, .15, .98, .9], sus="Alege priza pentru toate aparatele", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-3-prize-usb-a-si-usb-c-18-w-capac-de-protectie-neagra", "Prăjitorul pe o singură parte", ["3 prize", "2 × USB-A, 1 × USB-C, încărcare rapidă 18 W", "capac de protecție", "montaj încastrat în blat"],
 ["en.wikipedia.org/wiki/Toaster (General Electric D-12, primul prăjitor electric de succes comercial, prăjea o singură față; pâinea se întorcea manual; Charles Strite, prăjitorul pop-up cu temporizator, brevet 1921)", "hagley.org/librarynews/history-making-toast; artsandculture.google.com (General Electric Model D-12 Electric Toaster)"],
 "Primul prăjitor electric de pâine vândut cu succes prăjea doar o parte a feliei 🍞\nStăteai lângă el și o întorceai cu mâna. Dacă te luai cu vorba, ieșea cărbune. Apoi un mecanic sătul de pâinea arsă a inventat prăjitorul care aruncă singur felia.\nAzi problema e alta: prăjitor, fierbător, cafetieră și o singură priză. Priza ATOMKIT din clip stă în blat: 3 prize, USB-A și USB-C cu încărcare rapidă de 18 W, sub un capac de protecție.",
 "Adevărat sau fals: primele prăjitoare electrice prăjeau doar o parte a pâinii? 🍞\nAdevărat. Felia se întorcea cu mâna, iar prăjitorul care o aruncă singur a apărut abia mai târziu, inventat de un mecanic sătul de pâinea arsă.\nPriza ATOMKIT din clip se montează în blat și are 3 prize, USB-A și USB-C cu încărcare rapidă de 18 W, sub un capac de protecție.\nCâte aparate ții tu pe blat?",
 "Primele prăjitoare de pâine prăjeau doar o parte. Felia o întorceai cu mâna. Voi câte aparate aveți pe blat și câte prize? 🍞",
 ("Primul prăjitor de pâine prăjea DOAR O PARTE?", "Primele prăjitoare electrice prăjeau o singură față a feliei, iar pâinea se întorcea cu mâna. Prăjitorul care aruncă singur felia a venit mai târziu. Priza încorporabilă în blat ATOMKIT din clip are 3 prize, USB-A și USB-C cu încărcare rapidă de 18 W și capac de protecție."),
 "Primul prăjitor prăjea doar o parte. Azi: priză în blat cu 3 prize, USB-A și USB-C 18 W, capac de protecție.", "Câte aparate ai pe blat și câte prize? 🍞", TAGS2, "Alege priza pentru toate aparatele pe atentales.ro.", True)
