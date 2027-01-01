"""Specurile pentru 02.01.2027 (ATOMKIT) pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20270102_ak.py → istoria/*.json"""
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
D = "verificari/demo/ist_20270102b"
DESC = "{atentales.ro|Atent Ales punct ro}."
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"

# 1. ATOMKIT 08:13 — primul „bug” găsit într-un calculator era o molie adevărată (Harvard Mark II, 9 septembrie 1947)
spec("AK_20270102_0813_IST15_MoliaDinCalculator", D, "priza", ("Cristi Romana", "sGcPNcpR5PikknzyXcy7"), [
 P("Primul bug din calculator a fost *o molie reală!*", fond="albastru", marime=[.84, 1.0], titluri=[T("O MOLIE?!", "molie", px=170)], efecte=[BOOM("molie")]),
 P("*Serios!*", fond="rosu", marime=[1.05, 1.3], rot=-5, efecte=[BOOM()]),
 I("Harvard, {1947.|patruzeci și șapte.} *Calculator cât o cameră!*", f("img_mol_19472", [.5, .45, 1], [.5, .38, .82]), titluri=[T("1947", px=210)], efecte=[BOOM("cameră")]),
 I("Se oprește. *O molie între contacte!*", f("img_mol_releu1", [.5, .45, 1], [.45, .4, .8]), titluri=[E("MOLIE!", "rosu", "molie", y=1270)], efecte=[BOOM("contacte")]),
 I("Au lipit-o în jurnal. *Cu bandă!* Uită-te!", f("img_mol_caiet1", [.5, .45, 1], [.5, .35, .8]), titluri=[E("LIPITĂ ÎN JURNAL", "negru", "lipit", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Se blochează? *Stingi și pornești!*", f("img_mol_azi3", [.5, .5, 1], [.5, .6, .78]), titluri=[T("OFF / ON", "pornești", px=170)], efecte=[BOOM("pornești")]),
 dict(tip="card", voce="Priza asta intră *în blat!*", fond="albastru", cadre=[dict(f="poza_O_2", box=[.02, .45, .98, .82])], titluri=[E("ÎN BLAT", "negru", "blat")], efecte=[dict(e="sus", la="blat")]),
 dict(tip="card", voce="Două Schuko, *trei {USB!|u-se-be!}*", fond="rosu", cadre=[dict(f="poza_O_5", box=[.02, .28, .98, .72])], titluri=[E("2 SCHUKO", "rosu", "Două"), E("USB-C + 2 × USB-A", "teal", "trei")]),
 dict(tip="card", voce="Și are *buton de pornire!*", fond="teal", cadre=[dict(f="poza_O_4", box=[.05, .72, .95, .96])], titluri=[E("BUTON ON/OFF", "negru", "buton")], efecte=[dict(e="ding", la="pornire")]),
 dict(tip="cta", voce=f"Alege priza cu buton de pornire pe {DESC}", f="poza_O_1", box=[.0, .3, 1.0, .7], sus="Alege priza cu buton de pornire", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-2-prize-schuko-2-usb-a-1-usb-c-buton-on-off-neagra", "Molia din calculator",
 ["2 prize Schuko, până la 2400 W", "2 × USB-A 5 V / 2 A, 1 × USB-C", "buton ON/OFF pentru întreruperea alimentării", "doză de încastrare inclusă, cablu 1,8 m, ștecher european", "neagră"],
 ["computerhistory.org/tdih/September/9/ („On September 9, 1947, a team of computer scientists and engineers reported a moth caught between the relay contacts of the Harvard Mark II computer”; „They taped the dead moth into the logbook”; „First actual case of bug being found”; termenul „bug” vine de la Edison, anii 1800)",
  "si.edu/object/log-book-computer-bug:nmah_334663 („engineers working on the Mark II computer at Harvard University”, „a moth stuck in one of the components”, „They taped the insect in their logbook”; Edison vorbea de bugs în anii 1870)",
  "education.nationalgeographic.org/resource/worlds-first-computer-bug („Sep 9, 1947”, „this was the first bug identified in a computer”; Hopper nu a raportat ea molia). În clip: „primul bug din calculator”, nu „originea cuvântului”; Grace Hopper nenumită."],
 "Primul „bug” găsit într-un calculator a fost o molie adevărată 🦋\nPe 9 septembrie 1947, la Harvard, calculatorul Mark II, mare cât o cameră, a început să greșească. Inginerii au căutat și au găsit o molie prinsă între contactele unui releu. Au scos-o și au lipit-o cu bandă în jurnalul calculatorului.\nAzi, când se blochează ceva, stingi și pornești. Priza ATOMKIT din clip se montează direct în blat: 2 prize Schuko, USB-C, 2 USB-A și buton ON/OFF pentru întreruperea alimentării.",
 "Știai că primul „bug” din calculator era o insectă? 🦋\n1. 9 septembrie 1947, Harvard: calculatorul Mark II, mare cât o cameră, nu mai mergea cum trebuie.\n2. Inginerii au găsit cauza: o molie prinsă între contactele unui releu.\n3. Au lipit-o cu bandă în jurnal, cu nota „primul caz real de bug găsit”.\nPentru biroul de azi: priza ATOMKIT din clip se încorporează în blat, cu 2 prize Schuko, USB-C, 2 USB-A și buton ON/OFF pentru întreruperea alimentării.\nVoi ce faceți primul când se blochează ceva: restart sau răbdare?",
 "În 1947, la Harvard, calculatorul Mark II s-a oprit din cauza unei molii prinse într-un releu. Inginerii au lipit-o cu bandă în jurnal. Voi ce aparat stingeți și porniți cel mai des? 🦋",
 ("Primul BUG din calculator era o MOLIE adevărată (1947)", "Pe 9 septembrie 1947, inginerii de la Harvard au găsit o molie prinsă între contactele calculatorului Mark II și au lipit-o cu bandă în jurnal. Priza ATOMKIT din clip se montează în blat: 2 prize Schuko, USB-C, 2 USB-A și buton ON/OFF pentru întreruperea alimentării."),
 "Primul bug din calculator, o molie adevărată (Harvard, 1947). Azi: priză în blat cu 2 Schuko, USB-C, 2 USB-A și buton ON/OFF.", "Ce crezi că era primul bug din calculator? 🦋",
 TAGS, "Alege priza cu buton de pornire pe atentales.ro.", True)

# 2. ATOMKIT 17:00 — primele căști moderne, făcute de Nathaniel Baldwin în bucătărie (Utah, 1910), trimise Marinei SUA
spec("AK_20270102_1700_IST16_CastileDinBucatarie", D, "telefon", ("Liviu Mihai", "Q1khAM9K4Mi6p5TK0ueC"), [
 P("Primele căști au fost făcute *în bucătărie!*", fond="galben", marime=[.84, 1.0], titluri=[T("ÎN BUCĂTĂRIE?!", "bucătărie", px=130)], efecte=[BOOM("bucătărie")]),
 P("*Zău!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("{1910.|O mie nouă sute zece.} *Printre oale!*", f("img_cas_bucatarie1", [.5, .45, 1], [.5, .38, .82]), titluri=[T("1910", px=210)], efecte=[BOOM("oale")]),
 I("Trimite câteva *la Marina americană!*", f("img_cas_colet3", [.5, .55, .75], [.5, .5, .68]), titluri=[E("COLET!", "teal", "Trimite", y=1270)], efecte=[BOOM("Marina")]),
 I("Le testează. *Și vor mai multe!* Uită-te!", f("img_cas_marina1", [.5, .45, 1], [.5, .35, .8]), titluri=[E("MAI MULTE!", "negru", "vor", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Căști, telefon. *Toate descărcate!*", f("img_cas_azi4", [.38, .4, .72], [.38, .38, .66]), titluri=[T("0%?!", "descărcate", px=200)], efecte=[BOOM("descărcate")]),
 dict(tip="card", voce="Ridici capacul. *Două Schuko!*", fond="albastru", cadre=[dict(f="poza_W_3", box=[.02, .45, .98, .82])], titluri=[E("2 SCHUKO", "negru", "Schuko")], efecte=[dict(e="sus", la="capacul")]),
 dict(tip="card", voce="Pui telefonul pe capac. *Se încarcă!*", fond="rosu", cadre=[dict(f="poza_W_0", box=[.0, .08, 1.0, .62])], titluri=[E("WIRELESS Qi", "rosu", "telefonul")], efecte=[dict(e="ding", la="încarcă")]),
 dict(tip="card", voce="Plus trei {USB.|u-se-be.} *Pentru căști!*", fond="teal", cadre=[dict(f="poza_W_5", box=[.02, .6, .98, .92])], titluri=[E("USB-C + 2 × USB-A", "negru", "trei")]),
 dict(tip="cta", voce=f"Alege priza albă cu wireless pe {DESC}", f="poza_W_1", box=[.0, .3, 1.0, .7], sus="Alege priza albă cu wireless", jos="pe atentales.ro")],
 "priza-incastrabila-atomkit-incarcare-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-alba", "Căștile din bucătărie",
 ["2 prize Schuko", "2 × USB-A, 1 × USB-C", "încărcare wireless standard Qi, accesibilă și cu capacul închis", "capac rabatabil, montaj încastrat în blat sau mobilier, cablu 1,8 m", "albă"],
 ["ksl.com/article/38518915/utah-inventions-the-birth-of-the-modern-headphone (2016: „By spring 1910, Baldwin had invented the earphone receivers”; „Baldwin was building them in his kitchen!”; a trimis căștile Marinei SUA, care „asked for more to test”)",
  "ksl.com/article/42846735/the-rise-and-fall-of-a-utah-man-credited-as-the-inventor-of-modern-headphones (2017: „patented in 1910”; „send four headsets, built in his kitchen, to the U.S. Navy for evaluation”; „got orders for hundreds”)",
  "thehenryford.org/collections/explore/artifact/234315 (inscripția căștilor: „Nathaniel Baldwin Salt Lake City, Utah PAT. May 10, 1910”). Smithsonian (ordinul de 100) necitit → cifra nefolosită; „guffaws” într-o singură sursă → nefolosit."],
 "Primele căști moderne au fost făcute într-o bucătărie 🎧\nÎn jurul anului 1910, în Utah, Nathaniel Baldwin le construia pe masa din bucătărie. A trimis câteva Marinei americane, să le testeze. Rezultatul: Marina a cerut mai multe.\nAzi căștile, telefonul și laptopul se descarcă toate odată. Priza ATOMKIT albă din clip se încastrează în blat sau mobilier: 2 prize Schuko, USB-C, 2 USB-A și încărcare wireless Qi, accesibilă și cu capacul închis.",
 "Ghicește unde au fost făcute primele căști moderne 🎧\nÎntr-o bucătărie. În jurul lui 1910, în Utah, Nathaniel Baldwin le lucra printre oale. A trimis câteva la Marina americană, le-au testat și au cerut mai multe.\nDacă la tine căștile, telefonul și laptopul cer curent toate odată: priza ATOMKIT albă din clip se montează în blat sau mobilier, cu 2 prize Schuko, USB-C, 2 USB-A și încărcare wireless Qi, accesibilă și cu capacul închis.\nVoi cu ce căști ascultați: cu fir sau fără?",
 "Primele căști moderne au fost făcute în 1910 într-o bucătărie din Utah, apoi trimise la Marina americană, care a cerut mai multe. Voi unde vă încărcați căștile acasă? 🎧",
 ("Primele căști moderne au fost făcute ÎN BUCĂTĂRIE (1910)", "În jurul anului 1910, Nathaniel Baldwin din Utah făcea căști pe masa din bucătărie. Le-a trimis Marinei americane, care a cerut mai multe. Priza ATOMKIT albă din clip se încastrează în blat: 2 prize Schuko, USB-C, 2 USB-A și încărcare wireless Qi, accesibilă și cu capacul închis."),
 "Primele căști moderne, făcute într-o bucătărie din Utah (1910). Azi: priză albă în blat cu 2 Schuko, USB-C, 2 USB-A și wireless Qi.", "Unde crezi că au fost făcute primele căști? 🎧",
 TAGS, "Alege priza albă cu wireless pe atentales.ro.", True)
