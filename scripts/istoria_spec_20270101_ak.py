"""Specurile pentru 01.01.2027 (ATOMKIT) pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20270101_ak.py → istoria/*.json"""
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
D = "verificari/demo/ist_20270101b"
DESC = "{atentales.ro|Atent Ales punct ro}."
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"
TAGS2 = "#stiaica #curiozitati #istorie #prizaretractabila #atomkit"

# 1. ATOMKIT 08:25 — prima telecomandă TV (Zenith „Lazy Bones”, 1950) avea fir; lumea se împiedica de el
spec("AK_20270101_0825_IST13_TelecomandaCuFir", D, "usb", ("Liviu Mihai", "Q1khAM9K4Mi6p5TK0ueC"), [
 P("Prima telecomandă din lume *avea fir!*", fond="albastru", marime=[.84, 1.0], titluri=[T("CU FIR?!", "fir", px=170)], efecte=[BOOM("fir")]),
 P("*Pe bune!*", fond="rosu", marime=[1.05, 1.3], rot=-5, efecte=[BOOM()]),
 I("{1950.|Anul cincizeci.} Apeși. *Televizorul ascultă!*", f("img_tv_19501", [.5, .45, 1], [.5, .38, .82]), titluri=[T("1950", px=210)], efecte=[BOOM("ascultă")]),
 I("Dar firul trecea *prin sufragerie!*", f("img_tv_cablu1", [.5, .45, 1], [.45, .4, .8]), titluri=[E("CABLU PE JOS!", "rosu", "firul", y=1270)], efecte=[BOOM("sufragerie")]),
 I("Lumea se împiedica. *Și se plângea!* Uită-te!", f("img_tv_plangere1", [.5, .45, 1], [.5, .35, .8]), titluri=[E("PLÂNGERI!", "negru", "plângea", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Cabluri pe jos, *telefon descărcat!*", f("img_tv_azi1", [.5, .5, 1], [.5, .6, .78]), titluri=[T("1%?!", "descărcat", px=200)], efecte=[BOOM("descărcat")]),
 I("Apeși. *Priza iese din mobilă!*", f("poza_R_5", [.5, .5, .56], [.5, .5, .44], rapid=True), efecte=[dict(e="sus", la="iese")]),
 I("Telefonul se încarcă *fără fir!*", f("poza_R_4", [.5, .5, .56], [.55, .45, .46]), titluri=[E("WIRELESS 15 W", "negru", "fir")], efecte=[dict(e="ding", la="fir")]),
 I("Plus o priză și *două mufe {USB!|u-se-be!}*", f("poza_R_3", [.5, .5, .56], [.5, .5, .46]), titluri=[E("1 SCHUKO", "rosu", "priză"), E("USB-A + USB-C", "teal", "mufe")]),
 dict(tip="cta", voce=f"Alege priza retractabilă wireless pe {DESC}", f="poza_R_1", box=[.02, .2, .99, .85], sus="Alege priza retractabilă wireless", jos="pe atentales.ro")],
 "priza-retractabila-in-mobilier-atomkit-1-priza-schuko-usb-a-usb-c-20-w-wireless-15-w", "Telecomanda cu fir",
 ["1 priză Schuko, 16 A", "USB-A și USB-C PD 20 W", "încărcare wireless 15 W pentru telefoane compatibile", "se ridică din blat și se ascunde complet, mecanism cu revenire lentă", "birouri, insule de bucătărie, mobilier de living"],
 ["zenith.com/heritage/remote-background/ („The first TV remote control, called the “Lazy Bones,” was developed in 1950 by Zenith”; „used a cable that ran from the TV set to the viewer”; „people tripped over the unsightly cable that meandered across the living room floor”; Flash-Matic 1955, primul wireless)",
  "ipwatchdog.com/2014/12/17/from-tesla-to-zenith-the-birth-of-television-remote-controls/id=52695/ („maintained a wired connection with the television”; „it was easy to trip on the wire connecting the remote control to the TV”)",
  "gizmodo.com/what-went-wrong-with-the-first-tv-remotes-390783 („Lazy Bones (1950)”, „secondary skill as a tripwire”); slashgear.com/2081515 („a dangerous tripping hazard”)"],
 "Prima telecomandă de televizor nu era deloc fără fir 📺\nÎn 1950 a apărut „Lazy Bones”: apăsai butonul din fotoliu și televizorul schimba canalul. Doar că telecomanda era legată de televizor cu un cablu care trecea prin toată sufrageria, iar oamenii se împiedicau de el și se plângeau. Varianta fără fir a venit abia în 1955.\nAzi cablurile de pe jos sunt ale încărcătoarelor. Priza retractabilă ATOMKIT din clip se ridică din mobilă când apeși: o priză Schuko, USB-A, USB-C PD 20 W și încărcare wireless 15 W pentru telefoanele compatibile, apoi se ascunde complet.",
 "Ghicește cum mergea prima telecomandă din lume 📺\n1. A apărut în 1950 și se numea „Lazy Bones”.\n2. Era legată de televizor cu un cablu lung, întins prin sufragerie.\n3. Lumea se împiedica de el, așa că au venit plângeri. Prima telecomandă fără fir a venit în 1955.\nPentru cablurile de azi: priza retractabilă ATOMKIT din clip se ridică din mobilă, are o priză Schuko, USB-A, USB-C PD 20 W și încărcare wireless 15 W pentru telefoanele compatibile, apoi dispare complet.\nLa voi câte cabluri sunt pe jos în sufragerie?",
 "Prima telecomandă TV, din 1950, era legată de televizor cu un cablu prin toată sufrageria. Lumea se împiedica de el și se plângea. Voi de ce cablu vă împiedicați acasă? 📺",
 ("Prima telecomandă din lume AVEA FIR: Lazy Bones, 1950", "În 1950, prima telecomandă TV era legată de televizor cu un cablu întins prin sufragerie, iar oamenii se împiedicau de el. Prima fără fir a apărut în 1955. Priza retractabilă ATOMKIT din clip se ridică din mobilă: o priză Schuko, USB-A, USB-C PD 20 W și încărcare wireless 15 W pentru telefoanele compatibile."),
 "Prima telecomandă TV avea fir (1950). Azi: priză retractabilă în mobilă, cu Schuko, USB-A, USB-C PD 20 W și wireless 15 W.", "Cum crezi că arăta prima telecomandă din lume? 📺",
 TAGS2, "Alege priza retractabilă wireless pe atentales.ro.", True)

# 2. ATOMKIT 17:29 — blenderul (Poplawski, Racine, cerere de brevet 1922) a fost făcut pentru milkshake-uri cu malț
spec("AK_20270101_1729_IST14_BlenderulPentruMilkshake", D, "bec", ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"), [
 P("Blenderul a fost inventat *pentru milkshake!*", fond="galben", marime=[.84, 1.0], titluri=[T("MILKSHAKE?!", "milkshake", px=140)], efecte=[BOOM("milkshake")]),
 P("*Ascultă!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("Wisconsin, *anul {1922!|douăzeci și doi!}*", f("img_mix_inventator2", [.5, .45, 1], [.5, .38, .82]), titluri=[T("1922", px=210)], efecte=[BOOM("anul")]),
 I("Un aparat care amestecă malțul *cu laptele!*", f("img_mix_19221", [.5, .45, 1], [.45, .4, .8]), titluri=[E("LAPTE + MALȚ", "teal", "malțul", y=1270)], efecte=[BOOM("laptele")]),
 I("Pentru restaurante. *Cozi la milkshake!* Uită-te!", f("img_mix_coada2", [.5, .45, 1], [.5, .35, .8]), titluri=[E("COADĂ!", "negru", "cozi", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Blender, cafetieră, fierbător. *Un prelungitor!*", f("img_mix_azi1", [.5, .5, 1], [.5, .6, .78]), titluri=[T("UNUL?!", "prelungitor")], efecte=[BOOM("prelungitor")]),
 dict(tip="card", voce="Pune priza *direct în blat!*", fond="albastru", cadre=[dict(f="poza_Q_3", box=[.02, .45, .98, .82])], titluri=[E("ÎN BLAT", "negru", "blat")], efecte=[dict(e="sus", la="blat")]),
 dict(tip="card", voce="Două Schuko, *trei porturi {USB!|u-se-be!}*", fond="rosu", cadre=[dict(f="poza_Q_5", box=[.05, .58, .98, .93])], titluri=[E("2 SCHUKO", "rosu", "Două"), E("USB-C + 2 × USB-A", "teal", "porturi")]),
 dict(tip="card", voce="Și *încărcare wireless!*", fond="teal", cadre=[dict(f="poza_Q_4", box=[.05, .4, .95, .78])], titluri=[E("WIRELESS Qi", "negru", "încărcare")], efecte=[dict(e="ding", la="wireless")]),
 dict(tip="cta", voce=f"Alege priza de blat cu capac pe {DESC}", f="poza_Q_1", box=[.0, .32, 1.0, .68], sus="Alege priza de blat cu capac", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-incarcare-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c", "Blenderul pentru milkshake",
 ["2 prize Schuko, 2 × USB-A, 1 × USB-C", "încărcare wireless Qi pentru telefoanele compatibile", "capac rabatabil", "montaj încastrat în blat sau mobilier, cablu 1,8 m", "negru havana"],
 ["wisconsinhistory.org/Records/Article/CS11926 (Stephen Poplawski, Racine, „inventor of the electric blender”; angajat în 1919 „to develop an automatic malted milk mixer for use in restaurants”; „In 1922 he filed a patent”)",
  "thetakeout.com/1912988/blender-original-purpose/ („first patented by Stephen Poplawski with the Arnold Electric Company in 1922”; „a tool to make blended drinks like malted milkshakes”)",
  "exhibits.museum.state.il.us/exhibits/athome/1920/objects/eblender.htm („The first electric blender was developed in 1922”, „specifically for making malts and milk shakes at soda fountains”). Brevet acordat vs. cerere în 1922 diferă → în clip doar „anul 1922”."],
 "Blenderul din bucătăria ta a pornit de la milkshake 🥤\nÎn 1922, Stephen Poplawski, un inventator din Racine, Wisconsin, lucra la un aparat care să bată automat laptele cu malț pentru restaurante. Așa a apărut blenderul electric, făcut la început pentru băuturi, nu pentru supe sau smoothie-uri.\nAzi pe blat stau blenderul, cafetiera și fierbătorul, toate într-un prelungitor. Priza ATOMKIT din clip se montează direct în blat: 2 prize Schuko, 2 USB-A, USB-C, încărcare wireless Qi pentru telefoanele compatibile și capac rabatabil, în negru havana.",
 "Știai pentru ce a fost inventat blenderul? 🥤\nPentru milkshake. În 1922, un inventator din Wisconsin, Stephen Poplawski, a făcut un aparat care bătea laptele cu malț pentru restaurantele cu cozi la băuturi. Supele și smoothie-urile au venit mult mai târziu.\nDacă și la tine pe blat stau blenderul, cafetiera și fierbătorul într-un singur prelungitor: priza ATOMKIT din clip se încastrează în blat, cu 2 prize Schuko, 2 USB-A, USB-C, încărcare wireless Qi pentru telefoanele compatibile și capac rabatabil.\nCe faceți cel mai des în blender?",
 "Blenderul a fost inventat în 1922 pentru milkshake-urile cu malț din restaurante. Voi ce faceți în el: smoothie, supă sau tot milkshake? 🥤",
 ("Blenderul a fost inventat PENTRU MILKSHAKE (1922)", "În 1922, Stephen Poplawski din Racine, Wisconsin, a făcut un aparat care bătea laptele cu malț pentru restaurante: primul blender electric. Priza ATOMKIT din clip se montează în blat: 2 prize Schuko, 2 USB-A, USB-C, încărcare wireless Qi pentru telefoanele compatibile și capac rabatabil."),
 "Blenderul, inventat în 1922 pentru milkshake. Azi: priză în blat cu 2 Schuko, 2 USB-A, USB-C, wireless Qi și capac rabatabil.", "Pentru ce crezi că a fost inventat blenderul? 🥤",
 TAGS, "Alege priza de blat cu capac pe atentales.ro.", True)
