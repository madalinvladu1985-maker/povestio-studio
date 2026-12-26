"""Specurile pentru 29.12 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261229.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261229"
DESC = "{atentales.ro|Atent Ales punct ro}."; KIT = "{ATOMKIT|Atom Kit}"; AA = "{AtentAles.ro|Atent Ales punct ro}."



BG = ("Bogdan Gamaleț", "NKQBjfoAhInP7Bjx6P7l"); GA = ("Gabriela", "kZXTQfulCLOSFsxuZQHx")

# 1. Atent Ales 08:10 — priză: primul cuptor cu microunde, cât un frigider (Radarange, 1947)
spec("AA_20261229_0810_CuptorulGigant", D, "priza", BG, [
 P("Primul cuptor cu {microunde|micro-unde} era *cât un frigider!*", fond="rosu", marime=[.84, 1.0], titluri=[T("CÂT UN FRIGIDER?!", "frigider", px=130)], efecte=[BOOM("frigider")]),
 I("{În 1947:|În patruzeci și șapte:} *Trei sute patruzeci de kilograme!*", f("img_mw_gigant2", [.5, .5, 1], [.45, .55, .8]), titluri=[T("340 KG", "Trei", px=200)], efecte=[BOOM("kilograme")]),
 I("Și costa *cinci mii de dolari!*", f("img_mw_carat2", [.5, .45, 1], [.55, .45, .82], gri=True), titluri=[E("5.000 $", "rosu", "cinci", px=170)], efecte=[BOOM("dolari")]),
 P("*Nu era pentru casă!*", fond="galben", marime=[1.1, 1.36], rot=5, titluri=[T("NU ÎN CASĂ!", "casă")], efecte=[BOOM()]),
 I("Și tu? *Prelungitor pe blat!*", f("img_mw_azi2", [.5, .5, 1], [.45, .55, .78]), titluri=[T("SERIOS?!", "Prelungitor")], efecte=[BOOM("Prelungitor")]),
 dict(tip="card", voce="Asta intră *direct în blat!*", fond="teal", cadre=[dict(f="poza_R_1", box=[.0, .25, 1.0, .95])], titluri=[E("ÎN BLAT", "teal", "direct")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="O priză, două {USB-A|u-se-be A}, *și wireless!*", fond="rosu", cadre=[dict(f="poza_R_3", box=[.0, .22, 1.0, 1.0])], titluri=[E("1 SCHUKO + 2 USB-A", "negru", "priză"), E("WIRELESS", "rosu", "wireless")], efecte=[dict(e="ding", la="wireless")]),
 dict(tip="card", voce="Telefonul compatibil? *Îl pui și gata!*", fond="galben", cadre=[dict(f="poza_R_4", box=[.0, .22, 1.0, 1.0])], titluri=[T("PÂNĂ LA 3 DISPOZITIVE", "pui", px=95, y=420)], efecte=[BOOM("gata")]),
 dict(tip="cta", voce=f"Alege priza cu încărcare wireless pe {AA}", f="poza_R_1", box=[.0, .25, 1.0, .95], sus="Alege priza cu încărcare wireless", jos="pe AtentAles.ro")],
 "priza-incorporabila-atomkit-incarcare-wireless-1-priza-schuko-2-usb-a-neagra", "Cuptorul cât un frigider", ["1 priză Schuko 16 A", "2 porturi USB-A 5 V / 2,1 A", "încărcare wireless până la 15 W pentru telefoane compatibile", "până la 3 dispozitive la încărcat deodată, plus un aparat în priză", "montaj în birou, noptieră sau blat de bucătărie, placă neagră mată 195 × 60 mm"],
 ["history.com/articles/microwave-oven-invention („Standing nearly six feet tall and weighing 750 pounds … cost around $5,000”; Radarange, 1947; primul model de casă: Tappan, 1955)", "livescience.com/57405-who-invented-microwave-oven.html („5.5 feet (1.7 meters) tall, weighed 750 lbs. (340 kilograms) and cost $5,000”)", "aps.org/apsnews/2015/10/first-patent-for-microwave („nearly six feet tall and more than 750 pounds, and cost $5000”)"],
 "Primul cuptor cu microunde, Radarange, a apărut în 1947: cam cât un frigider de înalt, 340 de kilograme și 5.000 de dolari 😳 Nu era pentru casă, primul model de bucătărie de acasă a venit abia în 1955.\nAzi problema din bucătărie e alta: prelungitorul de pe blat. Priza ATOMKIT încorporabilă se montează în blat sau în mobilier și are o priză Schuko, 2 porturi USB-A și încărcare wireless pentru telefoanele compatibile.",
 "Ghicitoare: cât cântărea primul cuptor cu microunde? 🤔\n30 kg? 100 kg? 340 kg?\nRăspunsul: 340 de kilograme. Radarange, 1947, cam cât un frigider, 5.000 de dolari.\nPe blatul de azi încape altceva: priza ATOMKIT încorporabilă, cu o priză Schuko, 2 porturi USB-A și încărcare wireless până la 15 W pentru telefoanele compatibile. Până la 3 dispozitive la încărcat deodată, fără prelungitor pe blat.\nVoi unde țineți prelungitorul în bucătărie?",
 "Primul cuptor cu microunde cântărea 340 de kilograme. Al vostru ce aparat din bucătărie are cea mai ciudată poveste? 🤔",
 ("Primul cuptor cu microunde: 340 kg și cât un frigider", "Radarange, 1947: cam 1,7 metri înălțime, 340 de kilograme, 5.000 de dolari. Azi: priza ATOMKIT încorporabilă în blat sau mobilier, cu o priză Schuko, 2 porturi USB-A și încărcare wireless până la 15 W pentru telefoane compatibile."),
 "De la cuptorul de 340 de kilograme la priza din blat: priza ATOMKIT cu o priză Schuko, 2 USB-A și încărcare wireless.", "Ghicește cât cântărea primul cuptor cu microunde 🤔", "#stiaica #curiozitati #bucatarie #prizaincorporabila #atentales", "Alege priza cu încărcare wireless pe AtentAles.ro.", v=2)

# 2. Atent Ales 17:02 — cadou: bigudiuri din cutii de suc, anii '60
spec("AA_20261229_1702_CutiiDeSuc", D, "uscator", GA, [
 P("Bunicile își făceau părul *cu cutii de suc!*", fond="roz", marime=[.82, .97], titluri=[T("CUTII DE SUC?!", "cutii", px=140)], efecte=[BOOM("cutii")]),
 I("Anii șaizeci. Cutii goale, *pe post de bigudiuri!*", f("img_can_bigudiuri2", [.5, .45, 1], [.5, .4, .8]), titluri=[T("ANII '60", "Anii", px=170)], efecte=[BOOM("bigudiuri")]),
 I("Pentru volum. Unele *dormeau cu ele!*", f("img_can_bigudiuri1", [.5, .45, 1], [.48, .38, .82], gri=True), titluri=[T("TOATĂ NOAPTEA?!", "dormeau", px=120)], efecte=[dict(e="bzz", la="dormeau")]),
 P("Pe bune! *Cutii de suc!*", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("PE BUNE!", "Pe")], efecte=[BOOM()]),
 I("Și tu? Uscător, perie, ondulator. *Trei aparate!*", f("img_can_azi1", [.5, .5, 1], [.45, .55, .78]), titluri=[T("TREI?!", "Trei")], efecte=[BOOM("Trei")]),
 dict(tip="card", voce="Ăsta le face pe toate. *Șapte în unu!*", fond="roz", cadre=[dict(f="poza_S_0", box=[.02, .05, .98, .98])], titluri=[E("7 ÎN 1", "rosu", "Șapte", px=170)], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Usucă, îndreaptă, *face bucle!*", fond="mov", cadre=[dict(f="poza_S_2", box=[.0, .0, 1.0, 1.0])], titluri=[E("1400 W", "negru", "Usucă"), E("BUCLE CU AER", "rosu", "bucle", y=1270)]),
 dict(tip="card", voce="Și vine *într-o cutie de cadou!*", fond="galben", cadre=[dict(f="poza_S_1", box=[.0, .0, 1.0, 1.0])], titluri=[T("GATA DE OFERIT!", "cutie", y=420)], efecte=[dict(e="ding", la="cadou")]),
 dict(tip="cta", voce=f"Alege stylerul șapte în unu pe {AA}", fond="roz", f="poza_S_0", box=[.02, .05, .98, .98], sus="Alege stylerul 7 în 1", jos="pe AtentAles.ro")],
 "styler-si-uscator-de-par-7-in-1-perie-cu-aer-cald", "Bigudiuri din cutii de suc", ["7 funcții: uscare, netezire, îndreptare, volum, ondulare, definirea buclelor", "motor 1400 W, aer 20 m/s, 3 viteze, 3 temperaturi", "2 capete de ondulare automată (stânga și dreapta), efect Coandă", "perie 2 în 1, perie rotundă, 2 difuzoare, duză de netezire", "ambalaj elegant, potrivit pentru cadou"],
 ["mentalfloss.com/article/92787/8-vintage-hairstyling-products-your-grandmother-probably-swore („rinsed-out cans of frozen orange juice concentrate … as makeshift jumbo hair rollers”; „women often had to sleep with their hair rolled thusly”)", "historiola.substack.com/p/the-history-of-orange-juice-can-curlers (Olathe News, iulie 1965: „roll your hair in empty frozen juice cans”; scopul era volumul)"],
 "În anii '60, fetele își rulau părul pe cutii goale de suc concentrat, pe post de bigudiuri uriașe, pentru volum 🥫 Unele dormeau așa toată noaptea.\nAzi e un singur aparat: stylerul 7 în 1 usucă, netezește, îndreaptă, dă volum și face bucle cu cele 2 capete de ondulare automată, stânga și dreapta. Motor de 1400 W, 3 viteze și 3 temperaturi. Vine într-un ambalaj elegant, gata de oferit 🎁",
 "Adevărat sau fals: în anii '60, fetele își făceau părul cu cutii de suc? 🥫\nAdevărat. Cutiile goale de suc concentrat erau bigudiuri „jumbo” pentru volum, iar unele fete dormeau cu ele.\nVarianta de azi: stylerul și uscătorul 7 în 1, cu 2 capete de ondulare automată, perie rotundă pentru volum, perie 2 în 1, 2 difuzoare și duză de netezire. Motor de 1400 W, ambalaj potrivit pentru cadou.\nTu ai fi dormit cu cutii în păr?",
 "În anii '60, bigudiurile erau cutii goale de suc. Mamele voastre ce trucuri foloseau? 🥫",
 ("Bigudiuri din CUTII DE SUC? Trucul anilor '60", "În anii '60, fetele își rulau părul pe cutii goale de suc concentrat, pentru volum, și uneori dormeau cu ele. Azi: stylerul și uscătorul 7 în 1, cu motor de 1400 W, 2 capete de ondulare automată (stânga și dreapta), perie rotundă, perie 2 în 1, 2 difuzoare și duză de netezire, în ambalaj de cadou."),
 "Idee de cadou pentru ea 🎁 Styler și uscător 7 în 1: uscare, îndreptare, volum și bucle cu aer, motor de 1400 W, ambalaj elegant.", "Tu ai fi dormit cu cutii de suc în păr? 🥫", "#curiozitati #stiaica #ideicadou #cadoupentruea #atentales", "Alege stylerul 7 în 1 pe AtentAles.ro.")
