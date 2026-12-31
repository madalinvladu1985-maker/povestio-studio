"""Specurile pentru 02.01.2027 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20270102.py → istoria/*.json"""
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
D = "verificari/demo/ist_20270102"
AA = "{AtentAles.ro|Atent Ales punct ro}."
BG = ("Bogdan Gamaleț", "NKQBjfoAhInP7Bjx6P7l"); CI = ("Corina Ioana", "gbLy9ep70G3JW53cTzFC")

# 1. Atent Ales 08:03 — priză: primul aspirator (Hubert Cecil Booth, Londra, 1901), tras de cai, parcat afară, furtunuri pe geam
spec("AA_20270102_0803_AspiratorulCuCai", D, "priza", BG, [
 P("Primul aspirator *venea cu calul!*", fond="rosu", marime=[.84, 1.0], titluri=[T("CU CALUL?!", "calul", px=150)], efecte=[BOOM("calul")]),
 I("Londra, {1901.|o mie nouă sute unu.} O căruță cu motor, *la ușă!*", f("img_vac_19012", [.5, .45, 1], [.5, .4, .8]), titluri=[T("1901", px=210)], efecte=[dict(e="ding", la="ușă")]),
 I("Furtunul intra *pe fereastră!*", f("img_vac_furtun2", [.5, .4, 1], [.45, .35, .8]), titluri=[T("PE FEREASTRĂ!", "fereastră", px=120)], efecte=[BOOM("fereastră")]),
 I("Testul? *Cu gura, printr-o batistă!*", f("img_vac_batista1", [.5, .42, 1], [.5, .36, .82]), titluri=[T("CU GURA?!", "gura", px=150)], efecte=[BOOM("batistă")]),
 P("Aproape *s-a sufocat!*", fond="galben", marime=[1.05, 1.3], rot=5, titluri=[T("PRAF!", "sufocat", px=170)], efecte=[BOOM("sufocat")]),
 I("Și tu? Cauți priza *pe sub mobilă!*", f("img_vac_azi1", [.5, .5, 1], [.45, .55, .78]), titluri=[T("UNDE E PRIZA?!", "mobilă", px=120)], efecte=[BOOM("mobilă")]),
 dict(tip="card", voce="Aici ai trei prize. *Direct în blat!*", fond="mov", cadre=[dict(f="poza_C_2", box=[.1, .32, 1.0, .85])], titluri=[E("3 PRIZE", "rosu", "trei")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Plus două {USB-A|u-se-be A} și *un {USB-C!|u-se-be C!}*", fond="roz", cadre=[dict(f="poza_C_3", box=[.15, .3, 1.0, .95])], titluri=[E("2 × USB-A + USB-C 18 W", "teal", "Plus")]),
 dict(tip="card", voce="Iar capacul o ascunde. *Gata!*", fond="galben", cadre=[dict(f="poza_C_7", box=[.2, .45, .9, .82])], titluri=[E("CAPAC DE PROTECȚIE", "negru", "capacul")], efecte=[dict(e="ding", la="Gata")]),
 dict(tip="cta", voce="Alege priza din blat pe " + AA, fond="mov", f="poza_C_0", box=[.02, .2, .98, .8], sus="Alege priza din blat", jos="pe AtentAles.ro")],
 "priza-incorporabila-in-blat-atomkit-3-prize-usb-a-si-usb-c-18-w-capac-de-protectie-neagra", "Aspiratorul tras de cai", ["3 prize", "2 × USB-A, 1 × USB-C, încărcare rapidă 18 W", "capac de protecție, protecție pentru copii", "montaj discret, încastrat în blat de birou, bucătărie sau masă de ședință"],
 ["history.com/articles/vacuum-cleaner-invention (Booth, 1901, brevet 30.08.1901; „pulled by a horse, then parked outside and hoses were fed through the windows”; „Puffing Billy”; motor pe benzină „loud”; testul cu „a cloth filter over his mouth … Booth nearly choked”)", "smithsonianmag.com/smart-news/vacuum-cleaner-was-harder-invent-you-might-think-180964631/ (1901; „the size of a coach and had to be pulled by a horse”; „parked outside”; furtunuri „in through the doors and windows”)", "time.com/5330077/google-doodle-hubert-cecil-booth-vacuum-cleaner (1901; „horses to pull the petrol-powered engine outside a home”; testul cu batista la gură)"],
 "Primul aspirator nu stătea în debara 🐴 În 1901, la Londra, Hubert Cecil Booth a construit o mașinărie cu motor, trasă de cai. Căruța se oprea în fața casei, iar furtunurile intrau pe fereastră. Ideea o testase întâi cu gura, printr-o batistă, pe tapițeria unui fotoliu. Era să se înece.\nAzi problema din casă e alta: cauți priza pe sub mobilă. Priza ATOMKIT stă direct în blat: 3 prize, 2 porturi USB-A și un USB-C cu încărcare rapidă de 18 W, sub un capac de protecție.",
 "Știai că primul aspirator venea cu calul la ușă? 🐴\nLondra, 1901. Hubert Cecil Booth a pus un motor zgomotos într-o căruță trasă de cai. Căruța rămânea afară, iar furtunurile intrau în casă pe fereastră. Înainte, își testase ideea sugând praful dintr-un fotoliu printr-o batistă.\nAzi cablurile se ascund altfel. Priza încorporabilă în blat ATOMKIT are 3 prize, 2 porturi USB-A și un port USB-C cu încărcare rapidă de 18 W, capac de protecție și protecție pentru copii. Se montează în blatul de birou, de bucătărie sau pe masa de ședință.\nVoi unde aveți priza: la îndemână sau pe sub mobilă?",
 "Primul aspirator, din 1901, era tras de cai și stătea în fața casei. Furtunurile intrau pe fereastră. Voi unde vă căutați priza azi? 🐴",
 ("Primul ASPIRATOR era tras de cai: Londra, 1901", "1901, Londra: Hubert Cecil Booth construiește un aspirator cu motor, tras de cai, care stă în fața casei; furtunurile intră pe fereastră. Azi: priza încorporabilă în blat ATOMKIT, cu 3 prize, 2 USB-A și USB-C de 18 W, sub capac de protecție."),
 "De la aspiratorul tras de cai la priza din blat: priza încorporabilă ATOMKIT cu 3 prize, 2 USB-A, USB-C 18 W și capac de protecție.", "Ai fi chemat aspiratorul cu cai? 🐴", "#stiaica #curiozitati #istorie #prizaincorporabila #atentales", "Alege priza din blat pe AtentAles.ro.", v=2)

# 2. Atent Ales 17:26 — cadou: tubul de spray (bug bomb, USDA, al Doilea Război Mondial, contra țânțarilor) preluat apoi de industria coafurii
spec("AA_20270102_1726_SprayulDinRazboi", D, "uscator", CI, [
 P("Tubul de spray *s-a născut în război!*", fond="roz", marime=[.82, .97], titluri=[T("ÎN RĂZBOI?!", "război", px=150)], efecte=[BOOM("război")]),
 I("Soldații îl foloseau *contra țânțarilor!*", f("img_spr_soldat2", [.5, .45, 1], [.5, .4, .8]), titluri=[T("ȚÂNȚARI!", "țânțarilor", px=150)], efecte=[dict(e="bzz", la="țânțarilor")]),
 I("După război, *l-au luat coafezele!*", f("img_spr_salon1", [.5, .4, 1], [.48, .35, .82]), titluri=[T("LA COAFOR!", "coafezele", px=140)], efecte=[BOOM("coafezele")]),
 I("Coafuri uriașe. *Și nori de fixativ!*", f("img_spr_nor1", [.5, .42, 1], [.5, .36, .82]), titluri=[T("NORI DE FIXATIV", "fixativ", px=120)], efecte=[BOOM("fixativ")]),
 P("Din cort, *direct la coafor!*", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("DIN CORT!", "coafor")], efecte=[dict(e="ding", la="coafor")]),
 I("Și tu? Uscător, perie, ondulator. *Toate încurcate!*", f("img_spr_azi1", [.5, .5, 1], [.45, .5, .78]), titluri=[T("3 APARATE?!", "încurcate")], efecte=[BOOM("încurcate")]),
 dict(tip="card", voce="Un singur aparat. *Șapte funcții!*", fond="mov", cadre=[dict(f="poza_S_2", box=[.0, .0, 1.0, 1.0])], titluri=[E("7 FUNCȚII · 1400 W", "rosu", "Șapte")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Două capete *pentru bucle!*", fond="roz", cadre=[dict(f="poza_S_0", box=[.02, .05, .98, .98])], titluri=[E("2 CAPETE DE BUCLE", "teal", "Două")]),
 dict(tip="card", voce="Și ambalajul *e gata de cadou!*", fond="galben", cadre=[dict(f="poza_S_1", box=[.0, .0, 1.0, 1.0])], titluri=[T("GATA DE CADOU", "ambalajul", y=420)], efecte=[dict(e="ding", la="cadou")]),
 dict(tip="cta", voce="Alege stylerul cu șapte funcții pe " + AA, fond="roz", f="poza_S_0", box=[.02, .05, .98, .98], sus="Alege stylerul cu 7 funcții", jos="pe AtentAles.ro")],
 "styler-si-uscator-de-par-7-in-1-perie-cu-aer-cald", "Spray-ul din război", ["7 funcții: uscare, netezire, îndreptare, volum, ondulare, definirea buclelor", "motor 1400 W, aer 20 m/s, 3 viteze, 3 temperaturi", "2 capete de ondulare automată (stânga și dreapta), efect Coandă", "perie 2 în 1, perie rotundă, 2 difuzoare, duză de netezire", "ambalaj elegant, potrivit pentru cadou"],
 ["cosmeticsandskin.com/efe/aerosols.php (Goodhue și Sullivan, USDA, al Doilea Război Mondial, „bug bomb”; ~50 de milioane pentru armată; foto 1946: soldat care folosește „bug bomb” contra țânțarilor de malarie; „The most successful aerosols cosmetics in the 1950s were hair-sprays”)", "encyclopedia.com (Hair Spray: „Aerosol sprays … developed for use with insecticides during World War II, and they were quickly adopted by the hair-care industry”; popular în anii '50–'60)", "en.wikipedia.org/wiki/Lyle_Goodhue („bug bomb”, insecticid contra țânțarilor de malarie, brevet 1943; ulterior „hair spray” în aerosoli). Primul an al fixativului în aerosoli: nedat clar → nefolosit."],
 "Tubul de spray s-a născut în război 😳 În al Doilea Război Mondial, soldații primeau „bombe” cu spray contra țânțarilor. După război, aerosolii au ajuns repede la coafor, iar anii '50–'60 au venit cu coafuri uriașe și nori de fixativ.\nAzi, după sărbători, e mai simplu: stylerul și uscătorul 7 în 1 are 7 funcții (uscare, netezire, îndreptare, volum, ondulare, definirea buclelor), motor de 1400 W și 2 capete de ondulare cu efect Coandă. Vine într-un ambalaj elegant, gata de cadou 🎁",
 "Știai că spray-ul a pornit de la soldați și țânțari? 🦟\nÎn al Doilea Război Mondial, cercetătorii americani au făcut un tub de spray cu insecticid pentru armată. După război, industria coafurii l-a preluat imediat: așa au venit coafurile înalte și norii de fixativ din anii '50–'60.\nAzi, un singur aparat ține locul mai multora: stylerul și uscătorul 7 în 1, cu motor de 1400 W, aer de 20 m/s, 3 viteze și 3 temperaturi, 2 capete de ondulare automată, perie 2 în 1, perie rotundă, 2 difuzoare și duză de netezire. Ambalaj elegant, potrivit pentru cadou.\nVoi câte aparate de păr aveți pe raft?",
 "Tubul de spray a fost făcut în al Doilea Război Mondial, pentru soldați, contra țânțarilor. Apoi l-au preluat coafezele. Voi folosiți fixativ? 😳",
 ("Spray-ul de păr a pornit din RĂZBOI: povestea fixativului", "În al Doilea Război Mondial, aerosolii au fost făcuți pentru insecticidul soldaților. După război, industria coafurii i-a preluat. Azi: stylerul și uscătorul 7 în 1, cu 7 funcții, 1400 W, 2 capete de ondulare cu efect Coandă și ambalaj gata de cadou."),
 "Idee de cadou pentru ea 🎁 Styler și uscător 7 în 1: 7 funcții, motor de 1400 W, 2 capete de ondulare cu efect Coandă, ambalaj elegant.", "Ai fi purtat coafura cu nori de fixativ? 😳", "#curiozitati #stiaica #ideicadou #cadoupentruea #atentales", "Alege stylerul cu șapte funcții pe AtentAles.ro.")
