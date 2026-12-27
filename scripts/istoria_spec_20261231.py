"""Specurile pentru 31.12 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261230.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261231"
AA = "{AtentAles.ro|Atent Ales punct ro}."
DM = ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"); ST = ("Stela", "Qweusd8gxjdsP8dWKMSG")

LM = ("Liviu Mihai", "Q1khAM9K4Mi6p5TK0ueC"); AN = ("Antonia", "3z9q8Y7plHbvhDZehEII")

# 1. Atent Ales 08:19 — priză: primul glob de Revelion din New York (1907), 100 de becuri, după interzicerea artificiilor
spec("AA_20261231_0819_GlobulCuBecuri", D, "bec", LM, [
 P("Globul de Revelion avea *o sută de becuri!*", fond="rosu", marime=[.84, 1.0], titluri=[T("100 DE BECURI", "sută", px=130)], efecte=[BOOM("becuri")]),
 I("New York. Artificiile? *Interzise de oraș!*", f("img_glob_artificii2", [.5, .45, 1], [.45, .4, .8]), titluri=[T("INTERZISE!", "Interzise", px=140)], efecte=[BOOM("Interzise")]),
 I("Au coborât *un glob de fier și lemn!*", f("img_glob_19072", [.5, .4, 1], [.5, .35, .8]), titluri=[T("1907", px=210)], efecte=[dict(e="ding", la="glob")]),
 P("Cântărea *peste trei sute de kile!*", fond="galben", marime=[1.05, 1.3], rot=5, titluri=[T("300+ KG", "trei", px=170)], efecte=[BOOM("kile")]),
 I("Și tu? La miezul nopții, *telefonul mort!*", f("img_glob_azi2", [.5, .5, 1], [.45, .55, .78]), titluri=[T("0%?!", "mort", px=210)], efecte=[BOOM("mort")]),
 I("Priza asta *e încastrată!*", f("poza_W_3", [.5, .55, .56], [.5, .58, .44], rapid=True), titluri=[E("ÎNCASTRATĂ", "negru", "încastrată")], efecte=[dict(e="sus", la="încastrată")]),
 I("Două prize Schuko. *Trei {USB-uri!|u-se-be-uri!}*", f("poza_W_5", [.5, .55, .58], [.6, .58, .46]), titluri=[E("2 SCHUKO", "rosu", "Două"), E("2 × USB-A + 1 × USB-C", "teal", "Trei")]),
 I("Cu capacul pus? *Tot se încarcă!*", f("poza_W_0", [.5, .5, .56], [.35, .4, .44]), titluri=[E("WIRELESS QI", "negru", "încarcă")], efecte=[dict(e="ding", la="încarcă")]),
 dict(tip="cta", voce=f"Alege priza cu wireless {{Qi|ci}} pe {AA}", f="poza_W_1", box=[.05, .3, .97, .75], sus="Alege priza cu wireless Qi", jos="pe AtentAles.ro")],
 "priza-incastrabila-atomkit-incarcare-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-alba", "Globul cu 100 de becuri", ["2 prize Schuko", "2 × USB-A, 1 × USB-C", "încărcare wireless standard Qi, accesibilă și cu capacul închis", "capac rabatabil, montaj încastrat în blat sau mobilier, cablu 1,8 m", "albă"],
 ["timessquarenyc.org/nye/nye-history-times-square-ball („made of iron and wood and adorned with one hundred 25-watt light bulbs”; 700 lb, 5 ft; „the city banned the fireworks display”)", "smithsonianmag.com/smart-news/the-first-ever-times-square-ball-drop-was-held-atop-the-new-york-times-headquarters-on-this-day-in-1907-starting-a-cherished-tradition-180985753/ (lemn și fier, „covered in 100 lightbulbs”, 700 lb)", "history.com/articles/how-times-square-became-the-home-of-new-years-eve (100 de becuri, 700 lb; cenușa fierbinte a artificiilor → interzise de oraș)"],
 "În 1907, orașul New York a interzis artificiile de Revelion 🎆 Așa că, la miezul nopții, organizatorii au coborât de pe un catarg un glob de fier și lemn, cu o sută de becuri, care cântărea peste 300 de kilograme. Așa a început globul de Revelion.\nAzi problema de la miezul nopții e alta: telefonul descărcat fix când vrei să filmezi. Priza încastrabilă ATOMKIT are 2 prize Schuko, 2 USB-A, un USB-C și încărcare wireless Qi, accesibilă și cu capacul închis.",
 "Știai de ce coboară un glob la Revelion? 🎆\nÎn 1907, New York a interzis artificiile. În loc de ele, la miezul nopții a coborât un glob de fier și lemn, cu o sută de becuri, de peste 300 de kilograme.\nAzi, la miezul nopții, contează mai mult ca telefonul să nu moară. Priza încastrabilă ATOMKIT, albă, cu 2 prize Schuko, 2 porturi USB-A, un USB-C și încărcare wireless Qi, care merge și cu capacul închis.\nVoi cu cât la sută intrați în noul an?",
 "Primul glob de Revelion din New York a apărut pentru că orașul a interzis artificiile. Avea o sută de becuri. Voi la miezul nopții aveți telefonul încărcat? 🎆",
 ("Globul de Revelion cu 100 de becuri: povestea din 1907", "1907, New York: artificiile sunt interzise, așa că la miezul nopții coboară un glob de fier și lemn, cu o sută de becuri, de peste 300 de kilograme. Azi: priza încastrabilă ATOMKIT cu 2 prize Schuko, 2 USB-A, un USB-C și încărcare wireless Qi, accesibilă și cu capacul închis."),
 "De la globul cu o sută de becuri la telefonul încărcat la miezul nopții: priza încastrabilă ATOMKIT cu wireless Qi, 2 prize Schuko, 2 USB-A și USB-C.", "Cu cât la sută intri în noul an? 🔋", "#revelion #stiaica #curiozitati #prizaincorporabila #atentales", "Alege priza cu wireless Qi pe AtentAles.ro.")

# 2. Atent Ales 17:29 — cadou: primul uscător de păr era o cască legată de coșul unei sobe pe gaz (Godefroy, Franța)
spec("AA_20261231_1729_UscatorulDeLaSoba", D, "uscator", AN, [
 P("Primul uscător de păr *se lega de sobă!*", fond="roz", marime=[.82, .97], titluri=[T("DE SOBĂ?!", "sobă", px=160)], efecte=[BOOM("sobă")]),
 I("Franța. O cască uriașă, *legată de coșul sobei!*", f("img_usc_soba1", [.5, .45, 1], [.5, .38, .8]), titluri=[T("CASCĂ + SOBĂ", "cască", px=120)], efecte=[BOOM("coșul")]),
 I("Stăteai sub ea. *Fără să te miști!*", f("img_usc_fum1", [.5, .4, 1], [.48, .35, .82]), titluri=[T("NU TE MIȘCA!", "Fără", px=130)], efecte=[dict(e="bzz", la="Fără")]),
 P("Acasă cu ea? *Nici vorbă!*", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("NICI VORBĂ!", "vorbă")], efecte=[BOOM("vorbă")]),
 I("Și tu? Diseară e Revelion. *Și părul, ud!*", f("img_usc_azi2", [.5, .5, 1], [.45, .5, .78]), titluri=[T("REVELION!", "Revelion")], efecte=[BOOM("ud")]),
 dict(tip="card", voce="Peria asta usucă *și coafează!*", fond="mov", cadre=[dict(f="poza_R_6", box=[.0, .3, .62, 1.0])], titluri=[E("1200 W", "rosu", "usucă")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Patru accesorii. *Se rotește singură!*", fond="roz", cadre=[dict(f="poza_R_2", box=[.0, .35, 1.0, 1.0])], titluri=[E("4 ACCESORII", "negru", "Patru"), E("ROTAȚIE AUTOMATĂ", "rosu", "rotește", y=1270)]),
 dict(tip="card", voce="Și vine *în cutie de prezentare!*", fond="galben", cadre=[dict(f="poza_R_0", box=[.02, .05, .98, .98])], titluri=[T("DE DĂRUIT!", "cutie", y=420)], efecte=[dict(e="ding", la="cutie")]),
 dict(tip="cta", voce="Alege peria rotativă pe " + AA, fond="roz", f="poza_R_0", box=[.02, .05, .98, .98], sus="Alege peria rotativă", jos="pe AtentAles.ro")],
 "perie-rotativa-4-in-1-cu-aer-cald-1200-w", "Uscătorul legat de sobă", ["usucă și coafează în același timp", "rotație automată în ambele direcții", "1200 W, 2 trepte de căldură și aer rece", "4 accesorii: duză concentratoare, perie de îndreptare, perie de volum, perie rotundă", "cutie de prezentare și săculeț de depozitare"],
 ["wikiwand.com/en/articles/Blowdryer (Wikipedia: Alexandre Godefroy, Franța; „a bonnet that attached to the chimney pipe of a gas stove”; „could only be used by having the person sit underneath it”)", "rarehistoricalphotos.com/vintage-hairdryers-history-1910-1930/ (Godefroy, salonul lui din Franța; aceeași cască legată de coșul unei sobe pe gaz; mare, nu se putea muta). Anul diferă între surse (1888 / 1890) → nefolosit."],
 "Primul uscător de păr nu încăpea în sertar 😳 În Franța, coaforul Alexandre Godefroy a legat o cască uriașă de coșul unei sobe pe gaz. Stăteai sub ea, pe scaun, până se usca părul.\nAzi, înainte de Revelion, e mai simplu: peria rotativă 4 în 1 usucă și coafează în același timp, se rotește singură în ambele direcții și are 4 accesorii. 1200 W, 2 trepte de căldură și aer rece. Vine în cutie de prezentare 🎁",
 "Știai de ce era legat primul uscător de păr? 🤔\nDe o sobă. Coaforul francez Alexandre Godefroy a pus o cască mare pe capul clientei și a legat-o de coșul unei sobe pe gaz. Te uscai stând sub ea, fără să te miști.\nVarianta de azi, pentru seara de Revelion: peria rotativă 4 în 1, care usucă și coafează în același timp, cu rotație automată în ambele direcții, 1200 W, 2 trepte de căldură, aer rece și 4 accesorii. În cutie de prezentare, bună de dăruit.\nVoi cum vă aranjați părul diseară?",
 "Primul uscător de păr era o cască legată de coșul unei sobe pe gaz. Voi v-ați fi uscat așa părul înainte de Revelion? 😳",
 ("Primul USCĂTOR de păr era legat de sobă", "Coaforul francez Alexandre Godefroy a legat o cască uriașă de coșul unei sobe pe gaz: stăteai sub ea până se usca părul. Azi: peria rotativă 4 în 1, care usucă și coafează în același timp, cu rotație automată, 1200 W, 2 trepte de căldură, aer rece și 4 accesorii."),
 "Idee de cadou pentru ea 🎁 Perie rotativă 4 în 1 cu aer cald: usucă și coafează în același timp, rotație automată, 4 accesorii, cutie de prezentare.", "Te-ai fi uscat sub casca legată de sobă? 😳", "#revelion #curiozitati #stiaica #ideicadou #atentales", "Alege peria rotativă pe AtentAles.ro.")
