"""Specurile pentru 27.12 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261227.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261227b"
DESC = "{atentales.ro|Atent Ales punct ro}."
TAGS1 = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"
TAGS2 = "#stiaica #curiozitati #simbol #prizaincorporabila #atomkit"

# 1. ATOMKIT 08:08 — înainte de prize, aparatele se înșurubau în dulia becului
spec("AK_20261227_0808_IST03_FierulInBec", D, "bec", ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"), [
 P("Fierul de călcat se băga *în bec!*", fond="galben", marime=[.84, 1.0], titluri=[T("ÎN BEC?!", "bec", px=170)], efecte=[BOOM("bec")]),
 P("*Pe bune!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("Pe vremuri, scoteai becul și *înșurubai fierul!*", f("img_hub_dulie1", [.5, .45, 1], [.5, .3, .8], gri=True), titluri=[T("ÎN DULIE!", "înșurubai", px=150)], efecte=[BOOM("înșurubai")]),
 I("{1904.|O mie nouă sute patru.} Harvey Hubbell face fișa din *două bucăți!*", f("img_hub_inventator1", [.5, .45, 1], [.5, .38, .82]), titluri=[T("1904", px=210), E("FIȘA SEPARABILĂ", "rosu", "două", y=1270)], efecte=[BOOM("două")]),
 P("Bunica prizei tale! *Uită-te!*", fond="teal", marime=[1, 1.15], rot=-4, titluri=[T("BUNICA!", "Bunica")], efecte=[BOOM("Uită-te")]),
 I("Și tu? Te târăști *după prize!*", f("img_hub_azi1", [.5, .5, 1], [.45, .55, .75]), titluri=[T("SERIOS?!", "târăști")], efecte=[BOOM("după")]),
 I("Apeși. *Se ridică din blat!*", f("poza_R_3", [.5, .5, .56], [.5, .5, .44], rapid=True), efecte=[dict(e="sus", la="ridică")]),
 I("Priză, {USB-A,|u-se-be A,} {USB-C.|u-se-be C.} Telefonul, *wireless!*", f("poza_R_4", [.5, .5, .56], [.55, .45, .46]), titluri=[E("1 SCHUKO", "rosu", "Priză"), E("USB-A + USB-C 20 W", "teal", "A"), E("WIRELESS 15 W", "negru", "wireless")], efecte=[dict(e="ding", la="wireless")]),
 I("*Dispare!*", f("poza_R_1", [.5, .5, .56], [.5, .5, .46], rapid=True), titluri=[T("PUF!", "Dispare")], efecte=[BOOM("Dispare")]),
 dict(tip="cta", voce=f"Alege priza care se ascunde pe {DESC}", f="poza_R_5", box=[.02, .2, .99, .85], sus="Alege priza care se ascunde", jos="pe atentales.ro")],
 "priza-retractabila-in-mobilier-atomkit-1-priza-schuko-usb-a-usb-c-20-w-wireless-15-w", "Fierul de călcat, în bec", ["1 priză Schuko", "USB-A și USB-C PD 20 W", "încărcare wireless 15 W pentru telefoane compatibile", "se ridică din blat și se ascunde complet"],
 ["jlconline.com „Dawn of the Duplex Receptacle” (aparate cu fișă înșurubabilă în dulia becului; Hubbell, „separable plugs”)", "patents.google.com/patent/US774250 și US774251 (Harvey Hubbell, Separable attachment-plug, 1904)"],
 "Acum mai bine de o sută de ani, ca să-ți folosești fierul de călcat, scoteai becul și înșurubai cablul în dulie 💡\nÎn 1904, Harvey Hubbell a patentat fișa din două bucăți: una rămânea în dulie, cealaltă pe cablul aparatului. Bunica prizei de azi.\nCapitolul de azi stă în blat: priza retractabilă ATOMKIT cu o priză Schuko, USB-A, USB-C PD 20 W și încărcare wireless de 15 W. Se ridică când ai nevoie și se ascunde complet când ai terminat.",
 "Adevărat sau fals: primele aparate electrice se băgau în dulia becului? 💡\nAdevărat. Multe aveau la capătul cablului o fișă care se înșuruba în locul becului. În 1904, Harvey Hubbell a patentat fișa separabilă, din două bucăți.\nPriza retractabilă ATOMKIT din clip are o priză Schuko, USB-A, USB-C PD 20 W și încărcare wireless de 15 W pentru telefoanele compatibile. Se ridică din blat și se ascunde complet.\nTu ai fi călcat la lumina lumânării?",
 "Străbunicii noștri își băgau fierul de călcat în dulia becului. Voi unde aveți cea mai incomodă priză din casă? 💡",
 ("Fierul de călcat se băga ÎN BEC? Povestea fișei", "Primele aparate electrice aveau la capătul cablului o fișă care se înșuruba în dulia becului. În 1904, Harvey Hubbell a patentat fișa separabilă. Varianta de azi: priza retractabilă ATOMKIT cu o priză Schuko, USB-A, USB-C PD 20 W și încărcare wireless de 15 W, care se ascunde complet în blat."),
 "De la fierul de călcat băgat în dulie la priza care se ridică din blat: Schuko, USB-A, USB-C PD 20 W, wireless 15 W.", "Unde e cea mai incomodă priză din casa ta? 💡", TAGS1, "Alege priza care se ascunde pe atentales.ro.", True)

# 2. ATOMKIT 17:12 — simbolul de pornire = 1 + 0
spec("AK_20261227_1712_IST04_UnuSiZero", D, "priza", ("Bogdan Gamaleț", "NKQBjfoAhInP7Bjx6P7l"), [
 P("Butonul de pornire e *un unu și un zero!*", fond="albastru", marime=[.82, .98], titluri=[T("1 + 0 ?!", "unu", px=190)], efecte=[BOOM("zero")]),
 P("*Stai așa!*", fond="rosu", marime=[1, 1.2], rot=-5, efecte=[BOOM()]),
 I("Pentru ingineri: unu, *pornit.* Zero, *oprit.*", f("img_sim_comitet1", [.5, .45, 1], [.5, .38, .82], gri=True), titluri=[E("1 = PORNIT", "teal", "unu"), E("0 = OPRIT", "rosu", "Zero")], efecte=[BOOM("oprit")]),
 I("{1973.|Șaptezeci și trei.} Cele două se unesc. *Gata simbolul!*", f("img_sim_comitet2", [.5, .4, 1], [.55, .3, .8]), titluri=[T("1973", px=210), T("SIMBOLUL!", "Gata", y=1270)], efecte=[BOOM("Gata")]),
 P("Acum e pe orice aparat. *Uită-te!*", fond="teal", marime=[1, 1.15], rot=4, efecte=[BOOM("Uită-te")]),
 I("Și tu? Scoți fișele *una câte una!*", f("img_sim_azi1", [.5, .5, 1], [.45, .55, .75]), titluri=[T("IAR?!", "una")], efecte=[BOOM("una")]),
 I("Priza asta *are buton!*", f("poza_B_3", [.5, .55, .56], [.5, .58, .44], rapid=True), titluri=[E("ON / OFF", "negru", "buton")], efecte=[dict(e="sus", la="buton")]),
 I("Două prize. Trei {USB-uri.|u-se-be-uri.}", f("poza_B_0", [.45, .42, .62], [.38, .4, .52]), titluri=[E("2 SCHUKO", "rosu", "Două"), E("2 × USB-A + 1 × USB-C", "teal", "Trei")]),
 I("Apeși. *Curentul, oprit!*", f("poza_B_2", [.5, .65, .56], [.5, .7, .44]), titluri=[T("CLIC!", "Apeși")], efecte=[BOOM("oprit")]),
 dict(tip="cta", voce=f"Alege priza cu buton pe {DESC}", f="poza_B_0", box=[.02, .15, .98, .9], sus="Alege priza cu buton", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-2-prize-schuko-2-usb-a-1-usb-c-buton-on-off-neagra", "Butonul de pornire = 1 + 0", ["2 prize Schuko, până la 2400 W", "2 × USB-A 5 V / 2 A, 1 × USB-C", "buton ON/OFF pentru întreruperea alimentării", "doză de încastrare inclusă, cablu 1,8 m"],
 ["en.wikipedia.org/wiki/Power_symbol (IEC 60417: linia = pornit, cercul = oprit; ediția din 1973, IEC 417)", "99percentinvisible.org (simbolul = combinație între 1 și 0, „pornit” și „oprit” în binar)"],
 "Simbolul de pe butonul de pornire e, de fapt, un 1 și un 0 puse unul peste altul ⏻\nÎn limbajul inginerilor, 1 înseamnă pornit și 0 oprit. Combinația a ajuns în standardul internațional IEC în 1973 și azi o vezi pe aproape orice aparat.\nCapitolul de azi: priza încorporabilă în blat ATOMKIT, cu 2 prize Schuko, 2 USB-A, un USB-C și buton ON/OFF care întrerupe alimentarea cu o apăsare.",
 "Știai ce înseamnă simbolul de pe butonul de pornire? ⏻\nE un 1 (pornit) și un 0 (oprit), combinate. A intrat în standardul IEC în 1973.\nCât despre fișele pe care le scoți una câte una: priza ATOMKIT din clip se montează în blat, are 2 prize Schuko, 2 USB-A, un USB-C și un buton ON/OFF care întrerupe alimentarea.\nTu ai observat vreodată că e un 1 și un 0?",
 "Simbolul de pornire e un 1 și un 0 suprapuse. Voi ați știut sau abia acum vă uitați la telecomandă? ⏻",
 ("Simbolul de PORNIRE e un 1 și un 0?", "În limbajul inginerilor, 1 înseamnă pornit și 0 oprit; simbolul care le combină a intrat în standardul IEC în 1973. Priza încorporabilă în blat ATOMKIT din clip are 2 prize Schuko, 2 USB-A, un USB-C și buton ON/OFF pentru întreruperea alimentării."),
 "Simbolul de pornire = 1 + 0. Și o priză de blat cu buton ON/OFF, 2 prize Schuko, 2 USB-A și un USB-C.", "Ai știut că butonul de pornire e un 1 și un 0? ⏻", TAGS2, "Alege priza cu buton pe atentales.ro.", True)
