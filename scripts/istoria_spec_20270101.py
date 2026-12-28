"""Specurile pentru 01.01.2027 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20270101.py → istoria/*.json"""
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
def spec(id, dir, pers, voce, sc, handle, scurt, fapte, surse, ig, fb, th, yt, pin, tik, tags, cta, atom=False, v=1):
    u = f"https://atentales.ro/products/{handle}"; L = lambda r: f"{u}?utm_source={r}&utm_medium=short&utm_campaign=povestio&utm_content={id}"; d = id.split("_")
    pl = {"tiktok": {"text": f"{tik}\n{AI}\n{tags}"}, "instagram": {"text": f"{ig}\n{cta}\n{AI}\n{tags}"}, "facebook": {"text": f"{fb}\n{cta[:-1]}: {L('facebook')}\n{AI}\n{tags}"},
          "threads": {"text": f"{th}\n{AI}"}, "youtube": {"titlu": yt[0], "descriere": f"{yt[1]} {cta[:-1]}: {L('youtube')}\n{AI}"}, "pinterest": {"text": f"{pin} {cta} {AI}", "link": L("pinterest")}, "first_comment": ""}
    s = dict(id=id, v=v, dir=dir, personaj=pers, voce_nume=voce[0], voce_id=voce[1], titlu_scurt=scurt, programare=dict(data=f"{d[1][:4]}-{d[1][4:6]}-{d[1][6:]}", ora=f"{d[2][:2]}:{d[2][2:]}"),
             campanie="atomkit_brand" if atom else "istoria", scene=sc, platforme=pl, produs=dict(handle=handle, url=u, fapte_din_fisa=fapte), surse_istorice=surse)
    (RAD / "istoria").mkdir(exist_ok=True); (RAD / "istoria" / f"{id}.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
D = "verificari/demo/ist_20270101"
AA = "{AtentAles.ro|Atent Ales punct ro}."
CR = ("Cristi Romana", "sGcPNcpR5PikknzyXcy7"); AD = ("Andreea", "QtObtrglHRaER8xlDZsr")

# 1. Atent Ales 08:08 — priză: primul brad cu luminițe electrice (Edward H. Johnson, New York, 1882)
spec("AA_20270101_0808_BradulCuBecuri", D, "priza", CR, [
 P("Pe vremuri, în brad *ardeau lumânări!*", fond="rosu", marime=[.84, 1.0], titluri=[T("FOC ÎN BRAD?!", "lumânări", px=130)], efecte=[BOOM("lumânări")]),
 I("Frumos. *Dar periculos!*", f("img_brad_lumanari1", [.5, .45, 1], [.45, .4, .8]), titluri=[T("PERICULOS!", "periculos", px=140)], efecte=[BOOM("periculos")]),
 I("New York. Omul lui Edison *pune optzeci de becuri!*", f("img_brad_18821", [.5, .4, 1], [.5, .35, .8]), titluri=[T("80 DE BECURI", "optzeci", px=130)], efecte=[dict(e="ding", la="becuri")]),
 I("Roșii, albe, albastre. *Și bradul se învârtea!*", f("img_brad_rotire1", [.5, .45, 1], [.5, .4, .82]), titluri=[T("SE ÎNVÂRTEA!", "învârtea", px=130)], efecte=[BOOM("învârtea")]),
 P("Toate *legate de mână!*", fond="galben", marime=[1.05, 1.3], rot=5, titluri=[T("DE MÂNĂ!", "mână", px=170)], efecte=[BOOM("mână")]),
 I("Și tu? Totul *într-un prelungitor!*", f("img_brad_azi1", [.5, .5, 1], [.45, .55, .78]), titluri=[T("1 PRELUNGITOR?!", "prelungitor", px=120)], efecte=[BOOM("prelungitor")]),
 dict(tip="card", voce="Priza asta *stă în birou!*", fond="mov", cadre=[dict(f="poza_N_1", box=[.0, .3, 1.0, .9])], titluri=[E("ÎN MOBILIER", "negru", "birou")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="O priză Schuko. *Două {USB-A!|u-se-be A!}*", fond="roz", cadre=[dict(f="poza_N_2", box=[.0, .3, 1.0, .9])], titluri=[E("1 SCHUKO", "rosu", "Schuko"), E("2 × USB-A", "teal", "Două", y=1270)]),
 dict(tip="card", voce="Telefonul compatibil? *Îl așezi deasupra!*", fond="galben", cadre=[dict(f="poza_N_4", box=[.0, .3, 1.0, .9])], titluri=[E("WIRELESS 15 W", "negru", "așezi")], efecte=[dict(e="ding", la="așezi")]),
 dict(tip="cta", voce="Alege priza fără prelungitor pe " + AA, fond="mov", f="poza_N_0", box=[.02, .2, .98, .8], sus="Alege priza fără prelungitor", jos="pe AtentAles.ro")],
 "priza-incorporabila-atomkit-incarcare-wireless-1-priza-schuko-2-usb-a-neagra", "Bradul cu 80 de becuri", ["1 priză Schuko 16 A", "2 porturi USB-A 5 V / 2,1 A", "încărcare wireless până la 15 W pentru telefoane compatibile", "până la 3 dispozitive la încărcat deodată, plus un aparat în priză", "montaj în birou, noptieră sau blat de bucătărie, fără prelungitoare pe birou; placă neagră mată 195 × 60 mm"],
 ["history.com/articles/electric-christmas-tree-lights (Edward H. Johnson, asociatul lui Edison, 1882, casa din Manhattan; „80 brilliant red, white and blue hand-wired bulbs”; „spun in a circle six times a minute”; lumânările de ceară „a huge fire hazard”)", "smithsonianmag.com/history/untangling-history-christmas-lights-180961140/ (1882, New York, 80 de becuri roșii, albe și albastre; „revolving pedestal”; lumânările „a fire hazard”)", "spectrum.ieee.org/history-electric-christmas-lights (22.12.1882, Johnson, vicepreședintele Edison Electric Light Co.; 80 de becuri legate de mână; „revolving box”)"],
 "Până să apară luminițele electrice, bradul de Crăciun se aprindea cu lumânări de ceară adevărate 🕯️ Frumos, dar periculos. În 1882, la New York, Edward Johnson, un apropiat al lui Edison, a legat de mână 80 de becuri roșii, albe și albastre în bradul lui. Și l-a pus să se învârtă.\nAzi, problema de sărbători e alta: brad, telefon, laptop, toate într-un singur prelungitor. Priza încorporabilă ATOMKIT stă direct în birou, noptieră sau blat: o priză Schuko, 2 porturi USB-A și încărcare wireless pentru telefoanele compatibile.",
 "Știai că primul brad cu luminițe electrice se învârtea? 🎄\nNew York, 1882. Edward Johnson, un apropiat al lui Edison, a legat de mână 80 de becuri roșii, albe și albastre și a pus bradul pe o cutie care se rotea. Până atunci, în brad ardeau lumânări de ceară.\nAzi, de sărbători, totul ajunge în același prelungitor. Priza încorporabilă ATOMKIT, neagră mată, se montează în birou, noptieră sau blat: o priză Schuko, 2 porturi USB-A și încărcare wireless până la 15 W pentru telefoanele compatibile. Până la 3 dispozitive la încărcat deodată, plus un aparat în priză.\nLa voi câte lucruri stau în prelungitorul de lângă brad?",
 "Primul brad cu luminițe electrice avea 80 de becuri legate de mână și se învârtea. New York, 1882. La voi luminițele de la brad în ce priză stau? 🎄",
 ("Primul brad cu becuri electrice se ÎNVÂRTEA: New York, 1882", "1882, New York: Edward Johnson, un apropiat al lui Edison, leagă de mână 80 de becuri roșii, albe și albastre într-un brad care se rotește. Până atunci: lumânări de ceară. Azi: priza încorporabilă ATOMKIT cu o priză Schuko, 2 USB-A și încărcare wireless pentru telefoanele compatibile."),
 "De la bradul cu 80 de becuri legate de mână la priza din mobilier: priza încorporabilă ATOMKIT cu o priză Schuko, 2 USB-A și încărcare wireless, fără prelungitoare pe birou.", "Câte lucruri ai în prelungitorul de lângă brad? 🎄", "#stiaica #curiozitati #istorie #prizaincorporabila #atentales", "Alege priza fără prelungitor pe AtentAles.ro.")

# 2. Atent Ales 17:11 — cadou: primul aparat de îndreptat părul brevetat (Isaac K. Shero, 1909): două fiare încălzite, apăsate una pe alta
spec("AA_20270101_1711_PrimaPlaca", D, "placa", AD, [
 P("Prima placă de păr *erau două fiare încinse!*", fond="roz", marime=[.82, .97], titluri=[T("2 FIARE?!", "fiare", px=160)], efecte=[BOOM("fiare")]),
 I("{1909.|O mie nouă sute nouă.} Un american *ia brevetul!*", f("img_placa_19091", [.5, .45, 1], [.5, .38, .8]), titluri=[T("1909", px=210)], efecte=[dict(e="ding", la="brevetul")]),
 I("Două fiare încălzite, *strânse pe păr!*", f("img_placa_apasa1", [.5, .4, 1], [.48, .35, .82]), titluri=[T("STRÂNGE!", "strânse", px=150)], efecte=[BOOM("strânse")]),
 P("Și le trăgeai *pe toată șuvița!*", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("TRAGE!", "șuvița")], efecte=[dict(e="bzz", la="șuvița")]),
 I("Și tu? Întâi ianuarie. *Părul de după petrecere!*", f("img_placa_azi1", [.5, .5, 1], [.45, .5, .78]), titluri=[T("1 IANUARIE", "ianuarie")], efecte=[BOOM("petrecere")]),
 dict(tip="card", voce="Asta are ecran. *Și șapte trepte!*", fond="mov", cadre=[dict(f="poza_M_3", box=[.0, .3, 1.0, .95])], titluri=[E("7 TREPTE · 220 °C", "rosu", "șapte")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Se încălzește *în cam două minute!*", fond="roz", cadre=[dict(f="poza_M_4", box=[.0, .3, 1.0, .95])], titluri=[E("~100–130 S", "negru", "două")]),
 dict(tip="card", voce="Și vine *într-un set cadou!*", fond="galben", cadre=[dict(f="poza_M_0", box=[.02, .05, .98, .98])], titluri=[T("HUSĂ + CLAME", "set", y=420)], efecte=[dict(e="ding", la="cadou")]),
 dict(tip="cta", voce="Alege placa cu ecran pe " + AA, fond="roz", f="poza_M_0", box=[.02, .05, .98, .98], sus="Alege placa cu ecran", jos="pe AtentAles.ro")],
 "placa-de-par-profesionala-cu-ecran-lcd-si-set-cadou", "Prima placă: două fiare", ["afișaj LCD, 7 trepte de temperatură, până la 220 °C", "încălzire PTC în aproximativ 100–130 de secunde", "plăci din aluminiu 100 × 45 mm", "set cadou: husă din catifea, 2 clame, 1 elastic", "oprire automată după 60 de minute"],
 ["patents.google.com/patent/US943321A/en (Isaac K. Shero, Okemah, Oklahoma, „Hair-straightener”, depus 08.03.1909, brevetat 14.12.1909; două „pressing irons” încălzite, strânse cu mânerul și trase de-a lungul părului)", "scienceinsights.org/when-did-hair-straighteners-become-popular/ („Isaac K. Shero, who in 1909 patented the first hair straightener built from two flat irons that are heated and pressed together”, brevetul 943321). Cum se încălzeau fiarele nu spune nicio sursă → nefolosit."],
 "Primul aparat de îndreptat părul a fost brevetat în 1909, în America, de Isaac Shero 😳 Erau două fiare încălzite, strânse cu un mâner pe șuviță și trase de-a lungul ei.\nAzi, în dimineața de 1 ianuarie, e mai simplu: placa de păr cu ecran LCD are 7 trepte de temperatură, până la 220 °C, se încălzește în aproximativ 100–130 de secunde și are plăci late din aluminiu. Vine într-un set cadou, cu husă din catifea, clame și elastic 🎁",
 "Știai cum arăta prima placă de păr? 🤔\nDouă fiare încălzite, prinse cu un mâner. Le strângeai pe șuviță și le trăgeai de-a lungul ei. Brevetul e din 1909, al unui american pe nume Isaac Shero.\nVarianta de azi: placa de păr cu ecran LCD, 7 trepte de temperatură, până la 220 °C, încălzire în aproximativ 100–130 de secunde, plăci din aluminiu de 100 × 45 mm și oprire automată după 60 de minute. Vine în set cadou, cu husă din catifea, 2 clame și un elastic.\nCum arată părul vostru în dimineața de după Revelion?",
 "Prima placă de păr brevetată, în 1909, erau două fiare încălzite pe care le strângeai pe șuviță. Voi ce coafură aveți azi, de 1 ianuarie? 😳",
 ("Prima PLACĂ de păr: două fiare încălzite (1909)", "În 1909, americanul Isaac Shero brevetează primul aparat de îndreptat părul: două fiare încălzite, strânse pe șuviță și trase de-a lungul ei. Azi: placa de păr cu ecran LCD, 7 trepte de temperatură până la 220 °C, plăci din aluminiu și set cadou cu husă și clame."),
 "Idee de cadou pentru ea 🎁 Placă de păr cu ecran LCD: 7 trepte până la 220 °C, plăci din aluminiu de 100 × 45 mm, set cu husă din catifea și clame.", "Ai fi încercat placa din 1909? 😳", "#curiozitati #stiaica #ideicadou #cadoupentruea #atentales", "Alege placa cu ecran pe AtentAles.ro.")
