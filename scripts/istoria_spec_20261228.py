"""Specurile pentru 28.12 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261227.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261228"
DESC = "{atentales.ro|Atent Ales punct ro}."; KIT = "{ATOMKIT|Atom Kit}"; AA = "{AtentAles.ro|Atent Ales punct ro}."


CR = ("Cristi Romana", "sGcPNcpR5PikknzyXcy7"); CI = ("Corina Ioana", "gbLy9ep70G3JW53cTzFC")

# 1. Atent Ales 08:15 — priză: primul telefon mobil, cât o cărămidă, 10 ore la încărcat
spec("AA_20261228_0815_TelefonCaramida", D, "telefon", CR, [
 P("Primul telefon mobil cântărea *cât o cărămidă!*", fond="rosu", marime=[.84, 1.0], titluri=[T("CĂRĂMIDA?!", "cărămidă", px=150)], efecte=[BOOM("cărămidă")]),
 P("*Și nu-i tot!*", fond="galben", marime=[1.1, 1.36], rot=5, efecte=[BOOM()]),
 I("Anii optzeci. *Aproape opt sute de grame* la ureche!", f("img_tel_caramida3", [.5, .42, 1], [.48, .35, .82], gri=True), titluri=[T("~800 g", "Aproape", px=190)], efecte=[BOOM("ureche")]),
 I("Vorbeai o jumătate de oră. Îl încărcai *zece ore!*", f("img_tel_noapte2", [.5, .45, 1], [.55, .5, .8]), titluri=[T("30 MIN", "jumătate", px=150), E("10 ORE!", "rosu", "zece", y=1270)], efecte=[BOOM("zece")]),
 I("Și tu? *Tot sub birou,* după priză!", f("img_tel_azi1", [.5, .55, 1], [.45, .6, .78]), titluri=[T("SERIOS?!", "Tot")], efecte=[BOOM("Tot")]),
 dict(tip="card", voce="Pui telefonul compatibil pe blat. *Se încarcă!*", fond="teal", cadre=[dict(f="poza_Q_1", box=[.0, .36, 1.0, .62])], titluri=[E("WIRELESS Qi", "teal", "blat")], efecte=[dict(e="ding", la="încarcă")]),
 dict(tip="card", voce="Două prize. Trei porturi {USB!|u-se-be!}", fond="rosu", cadre=[dict(f="poza_Q_5", box=[.02, .66, .98, .92])], titluri=[E("2 PRIZE SCHUKO", "rosu", "Două"), E("USB-C + 2 USB-A", "negru", "Trei")]),
 dict(tip="card", voce="Gata? *Tragi capacul!*", fond="galben", cadre=[dict(f="poza_Q_2", box=[.05, .45, .98, .75])], titluri=[T("CLAC!", "capacul")], efecte=[BOOM("capacul")]),
 dict(tip="cta", voce=f"Alege priza cu wireless pe {AA}", f="poza_Q_1", box=[.0, .34, 1.0, .64], sus="Alege priza cu wireless", jos="pe AtentAles.ro")],
 "priza-incorporabila-in-blat-atomkit-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-capac", "Telefonul cât o cărămidă", ["2 prize Schuko, 2400 W total", "1 USB-C și 2 USB-A", "încărcare wireless Qi pentru telefoane compatibile", "capac glisant", "cablu 1,8 m"],
 ["en.wikipedia.org/wiki/DynaTAC (DynaTAC 8000X: 790 g, 30 min de vorbire, ~10 ore de încărcare, „the brick”)", "mobilephonemuseum.com/phone-detail/dynatac-8000x (790 g, 30 min, încărcare de 10 ore, 1984)"],
 "Primul telefon mobil vândut în magazin cântărea cam 800 de grame și i se spunea „cărămida” 📱\nVorbeai cu el o jumătate de oră, apoi îl încărcai… zece ore.\nAzi telefonul compatibil stă pe blat și se încarcă wireless. Priza ATOMKIT încorporată în blat are și 2 prize Schuko, un port USB-C și 2 USB-A, iar capacul glisant le acoperă când nu le folosești.",
 "Ghicitoare: cât se încărca primul telefon mobil din magazine? 📱\n1 oră? 3 ore? 10 ore?\nRăspunsul e 10 ore, pentru 30 de minute de vorbit. Îi spuneau „cărămida”: avea cam 800 de grame.\nPe birou sau pe blatul din bucătărie, priza ATOMKIT încorporată are încărcare wireless Qi pentru telefoanele compatibile, 2 prize Schuko, USB-C și 2 USB-A, cu capac glisant.\nCe telefon ai avut primul?",
 "Primul telefon mobil se încărca 10 ore ca să vorbești o jumătate de oră. Voi cât stați azi după priză? 📱",
 ("Primul telefon mobil: 800 de grame și 10 ore la încărcat", "DynaTAC 8000X, „cărămida” anilor '80: cam 790 de grame, 30 de minute de vorbit, aproximativ 10 ore de încărcare. Azi: priza ATOMKIT încorporată în blat, cu încărcare wireless Qi pentru telefoane compatibile, 2 prize Schuko, USB-C și 2 USB-A, capac glisant."),
 "De la telefonul-cărămidă la încărcarea wireless din blat: priza ATOMKIT cu 2 prize Schuko, USB-C, 2 USB-A și capac glisant.", "Ce telefon ai avut primul? 📱", "#stiaica #curiozitati #incarcarewireless #prizaincorporabila #atentales", "Alege priza cu wireless pe AtentAles.ro.")

# 2. Atent Ales 17:16 — cadou: părul călcat cu fierul de haine, New York 1964
spec("AA_20261228_1716_ParulCalcat", D, "placa", CI, [
 P("Bunicile își călcau părul *cu fierul de haine!*", fond="roz", marime=[.82, .97], titluri=[T("CU FIERUL?!", "fierul", px=150)], efecte=[BOOM("fierul")]),
 I("Pe masa de călcat. *Cu abur!*", f("img_par_masa2", [.5, .45, 1], [.5, .5, .8]), titluri=[T("FSSS!", "abur", px=200)], efecte=[dict(e="bzz", la="abur")]),
 I("{New York, 1964.|New York, anii șaizeci.} Așa ieșeau *în oraș!*", f("img_par_ny1", [.5, .5, 1], [.5, .42, .8], gri=True), titluri=[T("NEW YORK, 1964", px=120)], efecte=[BOOM("oraș")]),
 P("Pe bune! *Fierul de cămăși!*", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("PE BUNE!", "Fierul")], efecte=[BOOM()]),
 I("Și tu? Trei aparate, *zece cabluri!*", f("img_par_azi1", [.5, .5, 1], [.45, .55, .78]), titluri=[T("ZECE?!", "zece")], efecte=[BOOM("zece")]),
 dict(tip="card", voce="Asta are plăci late, *din aluminiu!*", fond="roz", cadre=[dict(f="poza_M_3", box=[.0, .15, 1.0, .95])], titluri=[E("100 × 45 mm", "rosu", "late")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Ecran cu *șapte trepte!*", fond="mov", cadre=[dict(f="poza_M_6", box=[.0, .28, 1.0, 1.0])], titluri=[E("7 TREPTE · 220 °C", "negru", "șapte")]),
 dict(tip="card", voce="Și vine cu *husă și clame!*", fond="galben", cadre=[dict(f="poza_M_0", box=[.02, .05, .98, .98])], titluri=[T("SET CADOU!", "husă", y=420)], efecte=[dict(e="ding", la="husă")]),
 dict(tip="cta", voce=f"Alege placa cu set cadou pe {AA}", fond="roz", f="poza_M_0", box=[.02, .05, .98, .98], sus="Alege placa cu set cadou", jos="pe AtentAles.ro")],
 "placa-de-par-profesionala-cu-ecran-lcd-si-set-cadou", "Părul călcat cu fierul", ["plăci din aluminiu 100 × 45 mm", "afișaj LCD, 7 trepte, până la 220 °C", "husă din catifea, 2 clame, 1 elastic", "oprire automată după 60 de minute"],
 ["designyoutrust.com/2017/05/teenage-girls-iron-their-hair-before-a-night-out-in-new-york-city-in-1964 (Glen Oaks, Queens, 23.12.1964: adolescente își calcă părul cu fierul cu abur)", "refinery29.com/en-us/2017/03/145602/throwback-straightening-hair-photo-ironing-board (fier de haine pe masa de călcat, anii '60)"],
 "În 1964, la New York, fetele se pregăteau de ieșit în oraș așa: una întindea părul pe masa de călcat, alta îl călca cu fierul de haine 😳\nAzi e o singură placă: plăci late din aluminiu de 100 × 45 mm, afișaj LCD cu 7 trepte până la 220 °C și oprire automată după 60 de minute. Vine într-un set cu husă din catifea, 2 clame și un elastic, gata de oferit 🎁",
 "Adevărat sau fals: în anii '60, fetele își îndreptau părul cu fierul de călcat? 😳\nAdevărat. Există o fotografie din decembrie 1964, din New York: trei adolescente, o masă de călcat și un fier cu abur, înainte de o seară în oraș.\nVarianta de azi: placa de păr cu plăci late de 100 × 45 mm, afișaj LCD, 7 trepte de temperatură și set cadou cu husă și clame.\nTu ai fi avut curaj?",
 "În 1964 fetele își călcau părul pe masa de călcat. Voi ce metodă ciudată ați încercat? 😳",
 ("Își CĂLCAU părul cu fierul de haine? New York, 1964", "În decembrie 1964, la New York, trei adolescente își îndreptau părul cu fierul de călcat, pe masa de călcat, înainte de o seară în oraș. Azi: placa de păr cu plăci din aluminiu de 100 × 45 mm, afișaj LCD cu 7 trepte până la 220 °C, oprire automată după 60 de minute și set cadou cu husă din catifea, 2 clame și elastic."),
 "Idee de cadou pentru ea 🎁 Placă de păr cu plăci late de 100 × 45 mm, afișaj LCD cu 7 trepte și set cu husă din catifea și clame.", "Tu ți-ai fi călcat părul? 😳", "#curiozitati #stiaica #ideicadou #cadoupentruea #atentales", "Alege placa cu set cadou pe AtentAles.ro.")
