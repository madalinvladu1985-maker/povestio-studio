"""Specurile pentru 03.01.2027 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20270103.py → istoria/*.json"""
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
D = "verificari/demo/ist_20270103"
AA = "{AtentAles.ro|Atent Ales punct ro}."
DM = ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"); ST = ("Stela", "Qweusd8gxjdsP8dWKMSG")

# 1. Atent Ales 08:14 — priză: primul email (Ray Tomlinson, BBN, 1971), trimis între două calculatoare așezate unul lângă altul
spec("AA_20270103_0814_EmailulDeAlaturi", D, "priza", DM, [
 P("Primul email s-a dus *la calculatorul de alături!*", fond="albastru", marime=[.84, 1.0], titluri=[T("ALĂTURI?!", "alături", px=150)], efecte=[BOOM("alături")]),
 I("{1971.|O mie nouă sute șaptezeci și unu.} Două calculatoare, *unul lângă altul!*", f("img_em_19712", [.5, .45, 1], [.5, .4, .8]), titluri=[T("1971", px=210)], efecte=[dict(e="ding", la="altul")]),
 I("Din primul, *direct în al doilea!*", f("img_em_alaturi2", [.6, .5, .78], [.58, .45, .7]), titluri=[T("UN PAS!", "doilea", px=150)], efecte=[BOOM("doilea")]),
 I("Ce scria în el? *Nici el nu mai știa!*", f("img_em_uitat1", [.55, .55, .8], [.55, .5, .72]), titluri=[T("UITAT!", "știa", px=170)], efecte=[BOOM("știa")]),
 P("Și totuși, *a pornit totul!*", fond="galben", marime=[1.05, 1.3], rot=5, titluri=[T("@", "totul", px=220)], efecte=[dict(e="ding", la="totul")]),
 I("Și tu? Cauți cablul *pe sub masă!*", f("img_em_azi2", [.5, .5, 1], [.45, .55, .78]), titluri=[T("SUB MASĂ?!", "masă", px=130)], efecte=[BOOM("masă")]),
 dict(tip="card", voce="Aici ai curent, internet *și HDMI!*", fond="mov", cadre=[dict(f="poza_HD_5", box=[.0, .0, 1.0, 1.0])], titluri=[E("LAN + HDMI", "rosu", "internet")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Plus două prize *și USB-C!*".replace("USB-C!", "{USB-C!|u-se-be C!}"), fond="roz", cadre=[dict(f="poza_HD_2", box=[.0, .0, 1.0, 1.0])], titluri=[E("2 PRIZE · USB-A · USB-C", "teal", "prize")]),
 dict(tip="card", voce="Ai terminat? *Dispare în blat!*", fond="galben", cadre=[dict(f="poza_HD_4", box=[.0, .0, 1.0, 1.0])], titluri=[E("DISPARE ÎN BLAT", "negru", "Dispare")], efecte=[dict(e="ding", la="blat")]),
 dict(tip="cta", voce="Alege priza pop-up pe " + AA, fond="mov", f="poza_HD_0", box=[.02, .15, .98, .85], sus="Alege priza pop-up", jos="pe AtentAles.ro")],
 "priza-pop-up-in-mobilier-atomkit-2-prize-schuko-usb-a-usb-c-hdmi-si-retea-neagra", "Emailul de alături", ["2 prize Schuko 16 A / 250 V", "1 × USB-A, 1 × USB-C", "port LAN (internet prin cablu) și port HDMI pentru proiector sau monitor", "apare cu o mișcare lină când o folosești, dispare complet în blat când ai terminat", "neagră, cablu 1,8 m"],
 ["ebsco.com/research-starters/history/tomlinson-sends-first-e-mail (noiembrie–decembrie 1971, BBN Cambridge; „two computers that sat only a few feet apart”; mesajul de test „so forgetable that Tomlinson later had only a faint recollection”; QWERTYUIOP nesigur → nefolosit)", "npr.org/2016/03/06/469428062 (1971; calculatoarele „were side-by-side”; mesajele de test „entirely forgettable and I have, therefore, forgotten them”; semnul @ ales de pe tastatură)", "guinnessworldrecords.com/world-records/first-email (1971, Tomlinson, ARPANET, @ separă numele de locație)"],
 "Primul email din istorie n-a călătorit deloc departe 😄 În 1971, la Cambridge, în Statele Unite, Ray Tomlinson l-a trimis între două calculatoare uriașe așezate unul lângă altul. Ce scria în el? Nici el nu și-a mai amintit. Tot atunci a ales semnul @ de pe tastatură.\nAzi problema din sala de ședințe e alta: cauți cablul pe sub masă. Priza pop-up ATOMKIT are 2 prize Schuko, USB-A, USB-C, port de internet prin cablu și HDMI pentru proiector sau monitor. Iese din blat când o folosești și dispare când ai terminat.",
 "Știai că primul email a fost trimis la calculatorul de alături? 💻\n1971, Cambridge. Ray Tomlinson lucra la o firmă care construia rețeaua ARPANET, strămoșul internetului. A trimis un mesaj de test între două calculatoare uriașe așezate unul lângă altul. Ce a scris? Nici el nu mai știa: a spus mai târziu că mesajele au fost de uitat. Semnul @ l-a ales pentru că nu apărea în niciun nume.\nAzi avem alte griji: proiectorul, laptopul și telefonul de la ședință. Priza pop-up ATOMKIT are 2 prize Schuko 16 A, un port USB-A, un port USB-C, port LAN pentru internet prin cablu și port HDMI. Apare cu o mișcare lină când o folosești și dispare complet în blat când ai terminat.\nLa voi unde stă priza în sala de ședințe?",
 "Primul email a fost trimis în 1971 între două calculatoare așezate unul lângă altul. Iar cel care l-a trimis a uitat ce a scris. Voi vă mai amintiți primul vostru email? 💻",
 ("Primul EMAIL a ajuns la calculatorul de alături (1971)", "1971: Ray Tomlinson trimite primul email între două calculatoare așezate unul lângă altul și alege semnul @. Ce scria mesajul? Nici el nu mai știa. Azi: priza pop-up ATOMKIT cu 2 prize Schuko, USB-A, USB-C, LAN și HDMI, care dispare în blat."),
 "De la primul email din 1971 la sala de ședințe de azi: priza pop-up ATOMKIT cu 2 prize Schuko, USB-A, USB-C, LAN și HDMI, care dispare în blat.", "Tu îți mai amintești primul tău email? 💻", "#stiaica #curiozitati #istorie #prizapopup #atentales", "Alege priza pop-up pe AtentAles.ro.", v=2)

# 2. Atent Ales 17:14 — cadou: coafura „à la Belle Poule” (Franța, 1778), cu o corabie în vârful părului
spec("AA_20270103_1714_CorabiaDinPar", D, "placa", ST, [
 P("Pe vremuri, femeile purtau *o corabie în păr!*", fond="roz", marime=[.82, .97], titluri=[T("O CORABIE?!", "corabie", px=150)], efecte=[BOOM("corabie")]),
 I("Franța, {1778.|o mie șapte sute șaptezeci și opt.} Pentru *o bătălie pe mare!*", f("img_pou_17781", [.55, .42, .85], [.52, .38, .75]), efecte=[dict(e="ding", la="mare")]),
 I("Coafezul urca *pe scară!*", f("img_pou_scara2", [.5, .4, 1], [.55, .35, .82]), titluri=[T("PE SCARĂ!", "scară", px=150)], efecte=[BOOM("scară")]),
 I("Iar în trăsură? *Părul nu încăpea!*", f("img_pou_caleasca2", [.5, .42, 1], [.52, .3, .8]), titluri=[T("NU ÎNCAPE!", "încăpea", px=150)], efecte=[BOOM("încăpea")]),
 P("Uită-te! *Mai înaltă decât trăsura!*", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("CE ÎNĂLȚIME!", "trăsura")], efecte=[dict(e="ding", la="trăsura")]),
 I("Și tu? Azi drept, *mâine valuri!*", f("img_pou_azi2", [.5, .4, .85], [.5, .35, .75]), titluri=[T("DREPT SAU VALURI?", "valuri")], efecte=[BOOM("valuri")]),
 dict(tip="card", voce="Un singur aparat. *Patru coafuri!*", fond="mov", cadre=[dict(f="poza_PL_1", box=[.0, .0, 1.0, 1.0])], titluri=[E("4 STILURI", "rosu", "Patru")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Inclusiv *valuri retro!*", fond="roz", cadre=[dict(f="poza_PL_5", box=[.0, .0, 1.0, 1.0])], titluri=[E("VALURI RETRO", "teal", "valuri")]),
 dict(tip="card", voce="Și douăsprezece trepte *de temperatură!*", fond="galben", cadre=[dict(f="poza_PL_7", box=[.0, .0, 1.0, 1.0])], titluri=[E("12 TREPTE · 120–230 °C", "negru", "Douăsprezece")], efecte=[dict(e="ding", la="temperatură")]),
 dict(tip="cta", voce="Alege placa pentru valuri retro pe " + AA, fond="roz", f="poza_PL_0", box=[.02, .05, .98, .98], sus="Alege placa pentru valuri retro", jos="pe AtentAles.ro")],
 "placa-si-ondulator-de-par-4-in-1-cilindru-36-mm", "Corabia din păr", ["4 stiluri: îndreptare, ondulare, creponare, valuri retro", "tub de 36 mm cu glazură ceramică", "12 trepte, 120–230 °C, afișaj LED", "oprire automată după 60 de minute", "livrat în cutia originală, potrivit pentru cadou"],
 ["encyclopedia.com (À la Belle Poule: coafura „commemorated the victory of a French ship over an English ship in 1778”, decorată cu „an elegant model of the Belle Poule ship, including sails and flags”; coafezii „climbed ladders”, femeile scoteau capul pe geamul trăsurii pentru că părul era „taller than the carriage roof”)", "dawlishchronicles.com/belle-poule-and-hms-arethusa-first-blood-1778/ (17 iunie 1778, Belle Poule vs Arethusa; doamnele de la curte cu „a small model of the ship at the top of a complicated coiffure”)", "blog.americanduchess.com/2012/02/v50-18th-century-hair-of-tall-ships.html (1778, „the tiny galleon perched atop a massive coif”). Cine a purtat-o exact (Maria Antoaneta sau doamnele curții): surse contradictorii → clipul spune doar „femeile”."],
 "Pe vremuri, femeile purtau o corabie în păr ⛵ În 1778, în Franța, după o bătălie pe mare, la curte a apărut coafura „à la Belle Poule”: un munte de păr pudrat, cu o machetă de corabie în vârf, cu pânze și steaguri. Coafezii urcau pe scară, iar în trăsură capul ieșea pe geam.\nAzi e mai simplu. Placa și ondulatorul 4 în 1 face păr drept, bucle, creponat sau valuri retro, cu 12 trepte între 120 și 230 °C. Vine în cutia originală, gata de dăruit 🎁",
 "Știai că în 1778 era la modă o corabie în păr? ⛵\nDupă o bătălie pe mare dintre o fregată franceză și una englezească, doamnele de la curtea Franței au purtat coafura „à la Belle Poule”: păr pudrat, ridicat cât un turn, cu o machetă de corabie în vârf. Coafurile erau atât de înalte încât coafezii urcau pe scară, iar în trăsură doamnele scoteau capul pe geam.\nAzi ajunge un aparat: placa și ondulatorul 4 în 1, pentru păr drept, bucle, creponat sau valuri retro. Tub de 36 mm cu glazură ceramică, 12 trepte de temperatură între 120 și 230 °C, afișaj LED și oprire automată după 60 de minute. Livrat în cutia originală, potrivit pentru cadou.\nVoi ce coafură ați alege: valuri sau drept?",
 "În 1778, în Franța, era la modă o coafură cu o machetă de corabie în vârful părului. În trăsură, doamnele scoteau capul pe geam. Voi ați fi purtat-o? ⛵",
 ("O CORABIE în păr: coafura la modă în 1778", "Franța, 1778: după o bătălie pe mare, doamnele de la curte poartă o machetă de corabie în vârful părului. Azi: placa și ondulatorul 4 în 1, pentru păr drept, bucle, creponat sau valuri retro, cu 12 trepte între 120 și 230 °C, în cutia originală."),
 "Idee de cadou pentru ea 🎁 Placă și ondulator 4 în 1: drept, bucle, creponat, valuri retro; 12 trepte între 120 și 230 °C; livrat în cutia originală.", "Ai fi purtat corabia în păr? ⛵", "#curiozitati #stiaica #ideicadou #cadoupentruea #atentales", "Alege placa pentru valuri retro pe AtentAles.ro.", v=2)
