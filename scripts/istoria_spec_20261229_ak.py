"""Specurile pentru 29.12 (ATOMKIT) pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261229_ak.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261229b"
DESC = "{atentales.ro|Atent Ales punct ro}."

# 1. ATOMKIT 08:30 — primul fierbător electric (Carpenter, 1891): rezistența separată, peste 10 minute
spec("AK_20261229_0830_IST07_FierbatorulLent", D, "bec", ("Cristi Romana", "sGcPNcpR5PikknzyXcy7"), [
 P("Primul fierbător electric fierbea *peste zece minute!*", fond="galben", marime=[.84, 1.0], titluri=[T("10+ MINUTE?!", "zece", px=140)], efecte=[BOOM("zece")]),
 P("*Pe cuvânt!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("{1891.|O mie opt sute nouăzeci și unu.} Rezistența stătea *separat!*", f("img_ket_18911", [.5, .45, 1], [.45, .6, .8]), titluri=[T("1891", "O", px=200), E("SEPARAT", "rosu", "separat", y=1270)], efecte=[BOOM("separat")]),
 I("Puneai apa. *Și așteptai!*", f("img_ket_somn1", [.5, .45, 1], [.5, .38, .82], gri=True), titluri=[T("ZZZ…", "așteptai", px=180)], efecte=[BOOM("așteptai")]),
 P("Abia prin anii douăzeci rezistența intră *în apă!* Uită-te!", fond="teal", marime=[1, 1.15], rot=-4, titluri=[T("ÎN APĂ!", "apă", px=170)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Azi fierbe repede. Dar blatul? *Plin de cabluri!*", f("img_ket_azi2", [.5, .5, 1], [.5, .6, .78]), titluri=[T("CABLURI!", "cabluri")], efecte=[BOOM("Plin")]),
 dict(tip="card", voce="Priza asta stă *în blat!*", fond="albastru", cadre=[dict(f="poza_Q_3", box=[.02, .45, .98, .82])], titluri=[E("ÎNCORPORATĂ", "negru", "blat")], efecte=[dict(e="sus", la="blat")]),
 dict(tip="card", voce="Două prize și trei {USB-uri!|u-se-be-uri!}", fond="rosu", cadre=[dict(f="poza_Q_5", box=[.05, .58, .98, .93])], titluri=[E("2 SCHUKO", "rosu", "două"), E("USB-C + 2 × USB-A", "teal", "trei")]),
 dict(tip="card", voce="Telefonul pe cerc. *Se încarcă!*", fond="teal", cadre=[dict(f="poza_Q_4", box=[.05, .4, .95, .78])], titluri=[E("WIRELESS Qi", "negru", "cerc")], efecte=[dict(e="ding", la="încarcă")]),
 dict(tip="cta", voce=f"Alege priza din blat pe {DESC}", f="poza_Q_1", box=[.0, .32, 1.0, .68], sus="Alege priza din blat", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-incarcare-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c", "Fierbătorul de 10 minute",
 ["2 prize Schuko, 2 × USB-A, 1 × USB-C", "încărcare wireless Qi pentru telefoanele compatibile", "capac rabatabil", "montaj încastrat în blat sau mobilier, cablu 1,8 m", "negru havana"],
 ["nationalmaglab.org/magnet-academy/history-of-electricity-magnetism/museum/kettle-1891 („The first kettle to use electricity to heat water came from Carpenter Electric Company in Chicago in 1891”; „the heating element was in a separate compartment, rather than in the water”; „the water took more than 10 minutes to come to a boil”; Swan, „In the 1920s”, elementul direct în apă)",
  "bitesizedbritain.co.uk/electric-kettle1111 („The Carpenter Electric Company developed the first electric kettle in the year 1891”; „it took almost twelve minutes to boil the water as the elements were placed in separate chambers”; Swan, 1922, elementul în apă)"],
 "Primul fierbător electric, din Chicago, 1891, fierbea apa în peste zece minute ☕\nRezistența nu stătea în apă, ci într-o cutie separată. Abia prin anii '20 a fost pusă direct în apă.\nAzi apa fierbe repede, doar că blatul e plin de cabluri. Priza ATOMKIT din clip se montează în blat: 2 prize Schuko, USB-C, 2 USB-A și încărcare wireless Qi, sub un capac rabatabil.",
 "3 lucruri despre fierbătorul electric pe care nu le știai ☕\n1. Primul a apărut la Chicago, în 1891.\n2. Rezistența stătea într-o cutie separată, nu în apă, așa că așteptai peste zece minute.\n3. Abia prin anii '20 a fost pusă direct în apă.\nȘi un lucru despre blatul tău: priza ATOMKIT din clip se montează în el și are 2 prize Schuko, USB-C, 2 USB-A și încărcare wireless Qi pentru telefoanele compatibile, sub un capac rabatabil.\nCât aștepți tu dimineața după apă?",
 "Primul fierbător electric, 1891: peste zece minute până fierbea apa. Voi ați fi avut răbdare? ☕",
 ("Primul fierbător electric: peste 10 MINUTE până fierbea apa", "În 1891, la Chicago, apărea primul fierbător electric: rezistența stătea separat, nu în apă, iar apa fierbea în peste zece minute. Priza ATOMKIT din clip se montează în blat: 2 prize Schuko, USB-C, 2 USB-A și încărcare wireless Qi, cu capac rabatabil."),
 "Primul fierbător electric fierbea apa în peste zece minute. Azi: priză în blat cu 2 Schuko, USB-C, 2 USB-A și wireless Qi.", "Cât ai fi așteptat după apă? ☕",
 "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit", "Alege priza din blat pe atentales.ro.", True)

# 2. ATOMKIT 17:30 — primul mouse (SRI, 1964): cutie de lemn, două rotițe, cablul-coadă
spec("AK_20261229_1730_IST08_MouseDinLemn", D, "usb", ("Liviu Mihai", "Q1khAM9K4Mi6p5TK0ueC"), [
 P("Primul mouse de calculator era *din lemn!*", fond="albastru", marime=[.82, .98], titluri=[T("DIN LEMN?!", "lemn", px=160)], efecte=[BOOM("lemn")]),
 P("*Jur!*", fond="rosu", marime=[1, 1.2], rot=-5, efecte=[BOOM()]),
 I("1964. O cutiuță *cu două rotițe!*", f("img_mou_lemn2", [.5, .45, 1], [.5, .3, .8]), titluri=[T("1964", "1964", px=200), E("2 ROTIȚE", "rosu", "rotițe", y=1270)], efecte=[BOOM("rotițe")]),
 I("Cablul ieșea prin spate. *Ca o coadă!*", f("img_mou_coada2", [.5, .5, 1], [.55, .55, .8]), titluri=[T("COADA!", "coadă", px=170)], efecte=[BOOM("coadă")]),
 P("Și i-au zis *șoarece!* Uită-te!", fond="teal", marime=[1, 1.15], rot=4, titluri=[T("MOUSE = ȘOARECE", "șoarece", px=120)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Laptop, proiector. Iar cablul *nu ajunge!*", f("img_mou_azi2", [.5, .5, 1], [.5, .6, .78]), titluri=[T("NU AJUNGE?!", "ajunge")], efecte=[BOOM("ajunge")]),
 dict(tip="card", voce="Priza asta stă *ascunsă în masă!*", fond="galben", cadre=[dict(f="poza_HD_2", box=[.0, .3, 1.0, .95])], titluri=[E("POP-UP", "negru", "ascunsă")], efecte=[dict(e="sus", la="masă")]),
 dict(tip="card", voce="Curent, internet. *Și HDMI pentru proiector!*", fond="albastru", cadre=[dict(f="poza_HD_5", box=[.0, .08, 1.0, .92])], titluri=[E("2 SCHUKO", "rosu", "Curent"), E("LAN + HDMI", "teal", "internet")]),
 dict(tip="card", voce="Terminat? *Coboară în blat!*", fond="mov", cadre=[dict(f="poza_HD_4", box=[.1, .4, .95, .75])], titluri=[T("GATA!", "Coboară")], efecte=[BOOM("blat")]),
 dict(tip="cta", voce=f"Alege priza cu HDMI pe {DESC}", f="poza_HD_0", box=[.0, .05, 1.0, .95], sus="Alege priza cu HDMI", jos="pe atentales.ro")],
 "priza-pop-up-in-mobilier-atomkit-2-prize-schuko-usb-a-usb-c-hdmi-si-retea-neagra", "Primul mouse, din lemn",
 ["2 prize Schuko 16 A / 250 V", "1 × USB-A, 1 × USB-C", "port LAN și port HDMI (pentru proiector sau monitor)", "dispare complet în blat când ai terminat", "neagră"],
 ["ethw.org/Milestones:SRI_Computer_Mouse („a small wooden block housing two perpendicular metal wheels”; „nicknamed the 'mouse' because the cord emerged from the back like a tail”; „The first prototype – a one-button mouse in a wooden shell on wheels – was built in the fall of 1964”)",
  "computerhistory.org/revolution/input-output/14/350 („Bill English built the original wooden Engelbart mouse prototype”; Engelbart: „It just looked like a mouse with a tail, and we all called it that.”); sri.com/hoi/computer-mouse-and-interactive-computing („built the first computer mouse prototype in 1964”)"],
 "Primul mouse de calculator era o cutiuță de lemn cu două rotițe de metal 🖱️\nA fost construit în 1964, iar cablul îi ieșea prin spate, ca o coadă. De aici și numele: mouse, adică șoarece.\nAzi problema din sala de ședințe e alta: cablul de la laptop care nu ajunge. Priza pop-up ATOMKIT din clip stă în masă: 2 prize Schuko, USB-A, USB-C, port de rețea și HDMI pentru proiector sau monitor.",
 "Adevărat sau fals: primul mouse de calculator era din lemn? 🖱️\nAdevărat. În 1964 era o cutiuță de lemn cu două rotițe de metal, iar cablul îi ieșea prin spate ca o coadă. Așa a primit numele de „șoarece”.\nPentru masa de ședințe: priza pop-up ATOMKIT cu 2 prize Schuko, USB-A, USB-C, port LAN și HDMI. Când ai terminat, dispare complet în blat.\nTu știai de unde vine numele?",
 "Primul mouse era din lemn și i-au zis „șoarece” din cauza cablului-coadă. Voi știați? 🖱️",
 ("Primul mouse de calculator era DIN LEMN?", "În 1964, primul mouse era o cutiuță de lemn cu două rotițe de metal, iar cablul ieșea prin spate ca o coadă. Priza pop-up ATOMKIT din clip are 2 prize Schuko, USB-A, USB-C, LAN și HDMI și dispare în blat când ai terminat."),
 "Primul mouse, 1964, era o cutie de lemn cu cablu-coadă. Azi: priză pop-up în masă cu 2 Schuko, USB, LAN și HDMI.", "Știai de ce i se zice „mouse”? 🖱️",
 "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit", "Alege priza cu HDMI pe atentales.ro.", True)
