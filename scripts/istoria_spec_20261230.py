"""Specurile pentru 30.12 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261230.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261230"
AA = "{AtentAles.ro|Atent Ales punct ro}."
DM = ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"); ST = ("Stela", "Qweusd8gxjdsP8dWKMSG")

# 1. Atent Ales 08:30 — priză: deșteptătorul lui Levi Hutchins suna mereu la 4 dimineața (1787)
spec("AA_20261230_0830_DesteptatorulDeLa4", D, "telefon", DM, [
 P("Deșteptătorul ăsta suna *mereu la patru dimineața!*", fond="rosu", marime=[.84, 1.0], titluri=[T("LA 4?!", "patru", px=200)], efecte=[BOOM("patru")]),
 I("{1787.|O mie șapte sute optzeci și șapte.} Levi Hutchins *și-l face singur!*", f("img_ala_17871", [.5, .45, 1], [.45, .4, .8]), titluri=[T("1787", px=210)], efecte=[BOOM("singur")]),
 I("Ora lui de trezire? *Patru fix!*", f("img_ala_41", [.5, .45, 1], [.55, .4, .8]), titluri=[E("04:00", "rosu", "Patru", px=190)], efecte=[dict(e="bzz", la="Patru")]),
 P("Noroc că *nu l-a patentat!*", fond="galben", marime=[1.05, 1.3], rot=5, titluri=[T("NOROC!", "Noroc")], efecte=[BOOM("patentat")]),
 I("Azi? Alarma e pe telefon. *Descărcat!*", f("img_ala_azi1", [.5, .5, 1], [.45, .55, .78]), titluri=[T("1%?!", "descărcat", px=200)], efecte=[BOOM("descărcat")]),
 I("Apeși. *Se ridică din mobilă!*", f("poza_R_5", [.5, .5, .56], [.5, .5, .44], rapid=True), efecte=[dict(e="sus", la="ridică")]),
 I("Telefonul se încarcă *wireless!*", f("poza_R_4", [.5, .5, .56], [.55, .45, .46]), titluri=[E("WIRELESS 15 W", "negru", "wireless")], efecte=[dict(e="ding", la="wireless")]),
 I("Plus priză, {USB-A|u-se-be A} și *{USB-C!|u-se-be C!}*", f("poza_R_3", [.5, .5, .56], [.5, .5, .46]), titluri=[E("1 SCHUKO", "rosu", "priză"), E("USB-C PD 20 W", "teal", "C")]),
 dict(tip="cta", voce=f"Alege priza retractabilă pe {AA}", f="poza_R_1", box=[.02, .2, .99, .85], sus="Alege priza retractabilă", jos="pe AtentAles.ro")],
 "priza-retractabila-in-mobilier-atomkit-1-priza-schuko-usb-a-usb-c-20-w-wireless-15-w", "Deșteptătorul de la 4", ["1 priză Schuko, 16 A", "USB-A și USB-C PD 20 W", "încărcare wireless 15 W pentru telefoane compatibile", "se ridică din blat și se ascunde complet, mecanism cu revenire lentă", "birouri, insule de bucătărie, mobilier de living"],
 ["en.wikipedia.org/wiki/Levi_Hutchins („In 1787 Hutchins created the first American alarm clock”; „an extra gear that rang an attached bell at 4 a.m.”; Concord)", "history.com/news/who-invented-alarm-clock (Hutchins, Concord, New Hampshire, 1787: „ring a bell every morning at precisely 4 a.m., his preferred wake-up time”; „Hutchins didn't patent his invention”)"],
 "În 1787, un ceasornicar din New Hampshire, Levi Hutchins, și-a făcut un deșteptător care suna în fiecare dimineață la ora 4 fix ⏰ Era ora lui de trezire. Nu l-a patentat, așa că restul lumii a mai dormit.\nAzi alarma e pe telefon, iar problema e alta: să fie încărcat. Priza retractabilă ATOMKIT se ridică din mobilă când ai nevoie și are încărcare wireless de 15 W pentru telefoanele compatibile, o priză Schuko, USB-A și USB-C PD 20 W. Când ai terminat, se ascunde complet.",
 "Te-ai trezi la 4 dimineața în fiecare zi? ⏰\nLevi Hutchins, din Concord, New Hampshire, așa făcea. În 1787 și-a construit un deșteptător care suna mereu la 4 fix, ora lui de trezire. Bine că nu l-a patentat.\nDe la clopoțelul lui la telefonul de azi: priza retractabilă ATOMKIT, încastrată în mobilier, cu încărcare wireless de 15 W, o priză Schuko, USB-A și USB-C PD 20 W. Se ridică din blat când îți trebuie și coboară la loc.\nLa ce oră vă sună alarma?",
 "Primul deșteptător american suna mereu la 4 dimineața, că așa voia inventatorul. Voi la ce oră vă treziți? ⏰",
 ("Deșteptătorul care suna mereu la 4 dimineața", "1787, Concord, New Hampshire: Levi Hutchins își face un deșteptător care sună zilnic la 4 fix, ora lui de trezire, și nu-l patentează. Azi alarma e pe telefon: priza retractabilă ATOMKIT, cu încărcare wireless 15 W, priză Schuko, USB-A și USB-C PD 20 W, se ascunde complet în mobilier."),
 "De la deșteptătorul de la 4 dimineața la telefonul încărcat wireless: priza retractabilă ATOMKIT cu priză Schuko, USB-A și USB-C PD 20 W.", "Te-ai trezi zilnic la 4 dimineața? ⏰", "#stiaica #curiozitati #istorie #prizaincorporabila #atentales", "Alege priza retractabilă pe AtentAles.ro.")

# 2. Atent Ales 17:12 — cadou: primul permanent, testat pe soția inventatorului (Karl Nessler)
spec("AA_20261230_1712_PrimulPermanent", D, "placa", ST, [
 P("Inventatorul permanentului *l-a testat pe soție!*", fond="roz", marime=[.82, .97], titluri=[T("PE SOȚIE?!", "soție", px=150)], efecte=[BOOM("soție")]),
 I("Karl Nessler. Tije de metal *încinse, în păr!*", f("img_perm_masina1", [.5, .45, 1], [.5, .38, .8]), titluri=[T("TIJE ÎNCINSE", "încinse", px=120)], efecte=[BOOM("încinse")]),
 I("Primele încercări? *Arsuri pe scalp!*", f("img_perm_fum1", [.5, .4, 1], [.48, .35, .82]), titluri=[T("AU!", "Arsuri", px=210)], efecte=[dict(e="bzz", la="Arsuri")]),
 P("Abia a treia oară *a mers!*", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("A TREIA!", "treia")], efecte=[BOOM("mers")]),
 I("Și tu? Raftul, *plin de aparate!*", f("img_perm_azi1", [.5, .5, 1], [.45, .5, .78]), titluri=[T("PLIN?!", "plin")], efecte=[BOOM("aparate")]),
 dict(tip="card", voce="Unul singur: drept, bucle, creponat, *valuri retro!*", fond="mov", cadre=[dict(f="poza_PL_1", box=[.0, .0, .5, .52])], titluri=[E("4 STILURI", "rosu", "Unul")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Tub cu *glazură ceramică!*", fond="roz", cadre=[dict(f="poza_PL_4", box=[.0, .4, 1.0, 1.0])], titluri=[E("TUB 36 MM", "negru", "Tub"), E("CERAMIC", "rosu", "glazură", y=1270)]),
 dict(tip="card", voce="Și vine *în cutia originală!*", fond="galben", cadre=[dict(f="poza_PL_0", box=[.02, .4, .99, .99])], titluri=[T("DE DĂRUIT!", "cutia", y=420)], efecte=[dict(e="ding", la="cutia")]),
 dict(tip="cta", voce="Alege ondulatorul {4 în 1|patru în unu} pe " + AA, fond="roz", f="poza_PL_0", box=[.02, .4, .99, .99], sus="Alege ondulatorul 4 în 1", jos="pe AtentAles.ro")],
 "placa-si-ondulator-de-par-4-in-1-cilindru-36-mm", "Primul permanent", ["4 stiluri: îndreptare, ondulare, creponare, valuri retro", "tub de 36 mm cu glazură ceramică", "12 trepte, 120–230 °C, afișaj LED", "oprire automată după 60 de minute", "livrat în cutia originală, potrivit pentru cadou"],
 ["en.wikipedia.org/wiki/Karl_Nessler (primul permanent testat pe Katharina Laible, viitoarea lui soție; „initially blisters rose on Laible's scalp”; reușit „on Nessler's third attempt”; tije de metal „like horns”)", "en.wikipedia.org/wiki/Perm_(hairstyle) („Nessler conducted his first experiments on his wife, Katharina Laible”; primele două încercări: păr ars și arsuri pe scalp; role de alamă încălzite)", "blogs.loc.gov/inside_adams/2022/06/nessler-inventor-hair-entrepreneur/ (Nessler, patentul aparatului de permanent din 1909)"],
 "Primul permanent a avut un cobai curajos: Katharina, soția inventatorului Karl Nessler 😳 Tije de metal încinse prinse în păr, primele încercări cu arsuri pe scalp și abia a treia oară a ieșit.\nAzi buclele nu mai cer curaj: placa și ondulatorul 4 în 1 face păr drept, bucle, creponat și valuri retro. Tub de 36 mm cu glazură ceramică, 12 trepte între 120 și 230 °C și oprire automată după 60 de minute. Vine în cutia originală 🎁",
 "Cine a fost primul om cu permanent? 🤔\nSoția inventatorului. Karl Nessler și-a încercat aparatul cu tije de metal încinse pe Katharina Laible. Primele încercări i-au lăsat arsuri pe scalp, a treia a reușit.\nVarianta de azi, fără cobai: placa și ondulatorul 4 în 1, cu îndreptare, ondulare, creponare și valuri retro, tub de 36 mm cu glazură ceramică, afișaj LED cu 12 trepte și oprire automată după 60 de minute. În cutia originală, bună de dăruit.\nVoi v-ați fi lăsat să fiți cobai?",
 "Primul permanent din istorie l-a încercat soția inventatorului. Cu tije de metal încinse. Voi ați fi avut curaj? 😳",
 ("Primul PERMANENT a fost testat pe soția inventatorului", "Karl Nessler și-a încercat aparatul cu tije de metal încinse pe Katharina Laible: primele încercări i-au lăsat arsuri pe scalp, abia a treia a reușit. Azi: placa și ondulatorul 4 în 1, cu îndreptare, ondulare, creponare și valuri retro, tub de 36 mm cu glazură ceramică, 12 trepte între 120 și 230 °C."),
 "Idee de cadou pentru ea 🎁 Placă și ondulator 4 în 1: drept, bucle, creponat și valuri retro, tub de 36 mm cu glazură ceramică, în cutia originală.", "Ai fi fost cobai pentru primul permanent? 😳", "#curiozitati #stiaica #ideicadou #permanent #atentales", "Alege ondulatorul 4 în 1 pe AtentAles.ro.")
