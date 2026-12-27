"""Specurile pentru 31.12 (ATOMKIT) pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261230_ak.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261231b"
DESC = "{atentales.ro|Atent Ales punct ro}."
TAGS = "#stiaica #curiozitati #istorie #prizaincorporabila #atomkit"
TAGS2 = "#stiaica #curiozitati #istorie #prizapopup #atomkit"

# 1. ATOMKIT 08:05 — primul SMS (3.12.1992), trimis de pe un calculator; destinatarul nu putea răspunde
spec("AK_20261231_0805_IST11_PrimulSms", D, "telefon", ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"), [
 P("Primul SMS din lume a fost scris *pe calculator!*", fond="albastru", marime=[.84, 1.0], titluri=[T("PE PC?!", "calculator", px=150)], efecte=[BOOM("calculator")]),
 P("*Serios!*", fond="rosu", marime=[1.05, 1.3], rot=-5, efecte=[BOOM()]),
 I("Un inginer tastează: *Merry Christmas!*", f("img_sms_pc1", [.5, .45, 1], [.5, .38, .82]), titluri=[T("1992", "inginer", px=200), E("„MERRY CHRISTMAS”", "rosu", "Merry", y=1270)], efecte=[BOOM("Christmas")]),
 I("Șeful îl citește *pe un telefon uriaș!*", f("img_sms_petrecere1", [.5, .45, 1], [.45, .4, .8]), titluri=[T("PRIMUL SMS", "Șeful", px=140)], efecte=[BOOM("uriaș")]),
 I("Răspuns? *Imposibil!* Telefonul nu trimitea mesaje! Uită-te!", f("img_sms_raspuns2", [.5, .45, 1], [.5, .35, .8]), titluri=[E("FĂRĂ RĂSPUNS!", "negru", "Imposibil", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Ședință, iar laptopul *e pe roșu!*", f("img_sms_azi1", [.5, .5, 1], [.5, .6, .78]), titluri=[T("PE ROȘU!", "roșu")], efecte=[BOOM("roșu")]),
 dict(tip="card", voce="Priza asta *iese din masă!*", fond="galben", cadre=[dict(f="poza_HD_2", box=[.0, .45, 1.0, .95])], titluri=[E("POP-UP", "negru", "iese")], efecte=[dict(e="sus", la="masă")]),
 dict(tip="card", voce="Curent, internet *și HDMI!*", fond="rosu", cadre=[dict(f="poza_HD_5", box=[.0, .08, 1.0, .92])], titluri=[E("2 SCHUKO + USB", "rosu", "Curent"), E("LAN + HDMI", "teal", "HDMI")]),
 dict(tip="card", voce="Gata? *Dispare în blat!*", fond="teal", cadre=[dict(f="poza_HD_4", box=[.1, .4, .95, .75])], titluri=[E("ASCUNSĂ ÎN BLAT", "negru", "Dispare")], efecte=[dict(e="ding", la="blat")]),
 dict(tip="cta", voce=f"Alege priza pop-up cu HDMI pe {DESC}", f="poza_HD_0", box=[.0, .05, 1.0, .95], sus="Alege priza pop-up cu HDMI", jos="pe atentales.ro")],
 "priza-pop-up-in-mobilier-atomkit-2-prize-schuko-usb-a-usb-c-hdmi-si-retea-neagra", "Primul SMS, de pe calculator",
 ["2 prize Schuko 16 A / 250 V", "1 × USB-A, 1 × USB-C", "port LAN și port HDMI (pentru proiector sau monitor)", "apare când o folosești, dispare complet în blat când ai terminat", "neagră"],
 ["npr.org/2017/12/04/568393428 („Engineer Neil Papworth typed 'merry Christmas' on a computer”; Jarvis l-a citit pe un Orbitel 901; „mobile phones couldn't respond to text messages, so Jarvis didn't return the greeting”)",
  "engx.theiet.org/b/blogs/posts/how-a-christmas-greeting-changed-the-world („sent it using a PC”; Richard Jarvis, Vodafone, la o petrecere de Crăciun; telefonul lui „lacked the ability to send a message”)",
  "history.com/this-day-in-history/december-3/first-sms-text-message-sent (3 decembrie 1992; „uses a personal computer”; „Cellphones themselves could not actually send messages in return yet”). Vârsta lui Papworth (22 / aproape 23) diferă între surse → nefolosită."],
 "Primul SMS din lume nu a fost scris pe un telefon 📟\nPe 3 decembrie 1992, inginerul Neil Papworth a tastat „Merry Christmas” pe un calculator și l-a trimis prin rețeaua Vodafone. Richard Jarvis l-a citit pe telefon, la o petrecere de Crăciun. Să răspundă? Imposibil: telefoanele de atunci nu puteau trimite mesaje.\nAzi problema din sala de ședințe e alta: laptopul pe roșu și prelungitorul departe. Priza pop-up ATOMKIT din clip iese din masă cu 2 prize Schuko, USB-A, USB-C, port de rețea și HDMI pentru proiector, apoi dispare complet în blat.",
 "Ghicește pe ce a fost scris primul SMS din lume 📟\n1. Pe un calculator, nu pe telefon: 3 decembrie 1992, „Merry Christmas”.\n2. Destinatarul l-a citit la o petrecere de Crăciun.\n3. Nu a putut răspunde, pentru că telefoanele de atunci nu trimiteau mesaje.\nPentru ședința de azi: priza pop-up ATOMKIT din clip are 2 prize Schuko, USB-A, USB-C, port LAN și HDMI pentru proiector sau monitor și dispare complet în blat când ai terminat.\nTu care a fost primul tău SMS?",
 "Primul SMS din lume, „Merry Christmas”, a fost trimis în 1992 de pe un calculator. Și n-a primit răspuns: telefoanele nu trimiteau mesaje. Voi mai țineți minte primul vostru SMS? 📟",
 ("Primul SMS din lume a fost trimis DE PE UN CALCULATOR", "Pe 3 decembrie 1992, Neil Papworth a scris „Merry Christmas” pe un calculator; destinatarul l-a citit pe telefon și n-a putut răspunde, pentru că telefoanele nu trimiteau mesaje. Priza pop-up ATOMKIT din clip are 2 prize Schuko, USB-A, USB-C, port LAN și HDMI și dispare complet în blat."),
 "Primul SMS, scris pe un calculator în 1992. Azi: priză pop-up cu 2 Schuko, USB-A, USB-C, LAN și HDMI, ascunsă în blat.", "Pe ce crezi că a fost scris primul SMS din lume? 📟",
 TAGS2, "Alege priza pop-up cu HDMI pe atentales.ro.", True)

# 2. ATOMKIT 17:16 — pâinea feliată (Chillicothe, 1928) interzisă în SUA în 1943
spec("AK_20261231_1716_IST12_PaineaInterzisa", D, "priza", ("Bogdan Gamaleț", "NKQBjfoAhInP7Bjx6P7l"), [
 P("În America, pâinea feliată *a fost interzisă!*", fond="galben", marime=[.84, 1.0], titluri=[T("INTERZISĂ?!", "interzisă", px=150)], efecte=[BOOM("interzisă")]),
 P("*Nu glumesc!*", fond="rosu", marime=[1.05, 1.3], rot=5, efecte=[BOOM()]),
 I("Prima, *tăiată la mașină…*", f("img_pai_19282", [.58, .62, .76], [.58, .66, .72]), titluri=[T("1928", "Prima", px=200), E("FELIATĂ!", "teal", "tăiată", y=1270)], efecte=[BOOM("mașină")]),
 I("Brutarii: *se usucă! Se desface!*", f("img_pai_brutari1", [.5, .45, 1], [.45, .4, .8]), titluri=[E("SE DESFACE!", "rosu", "desface", y=1270)], efecte=[BOOM("desface")]),
 I("În război, interzisă. *Pentru hârtia de ambalat!* Uită-te!", f("img_pai_19432", [.5, .45, 1], [.5, .35, .8]), titluri=[T("1943", "război", px=200), E("HÂRTIA!", "negru", "hârtia", y=1270)], efecte=[BOOM("Uită-te")]),
 I("Și tu? Pâine feliată, telefon *mort pe blat!*", f("img_pai_azi1", [.5, .5, 1], [.5, .6, .78]), titluri=[T("MORT!", "mort")], efecte=[BOOM("mort")]),
 dict(tip="card", voce="Telefonul compatibil *se încarcă fără fir!*", fond="albastru", cadre=[dict(f="poza_Q_4", box=[.02, .5, .98, .85])], titluri=[E("WIRELESS QI", "teal", "telefonul")], efecte=[dict(e="sus", la="fir")]),
 dict(tip="card", voce="Espressor, blender? *Două prize!*", fond="rosu", cadre=[dict(f="poza_Q_3", box=[.0, .55, 1.0, .85])], titluri=[E("2 SCHUKO", "rosu", "Două"), E("USB-C + 2 × USB-A", "teal", "prize")]),
 dict(tip="card", voce="Tragi capacul. *Fără praf!*", fond="teal", cadre=[dict(f="poza_Q_2", box=[.05, .45, .98, .78])], titluri=[E("CAPAC GLISANT", "negru", "capacul")], efecte=[dict(e="ding", la="praf")]),
 dict(tip="cta", voce=f"Alege priza wireless de blat pe {DESC}", f="poza_Q_1", box=[.0, .34, 1.0, .64], sus="Alege priza wireless de blat", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-capac", "Pâinea feliată, interzisă",
 ["2 prize Schuko, putere totală 2400 W", "1 × USB-C, 2 × USB-A", "încărcare wireless Qi pentru telefoanele compatibile", "capac glisant care protejează prizele de praf", "cablu 1,8 m, neagră"],
 ["en.wikipedia.org/wiki/Sliced_bread (Otto Rohwedder; primele felii vândute de Chillicothe Baking Company în iulie 1928; interdicția ordonată de Claude R. Wickard, în vigoare din 18.01.1943 — „the ready-sliced loaf must have a heavier wrapping”; anulată pe 8.03.1943)",
  "history.com/articles/who-invented-sliced-bread (prima pâine feliată în iulie 1928, Chillicothe, Missouri; brutarii credeau că feliile „would quickly go stale or fall apart”; interzisă scurt de guvern „to conserve resources, such as the paper used to wrap each loaf”). Ziua (6 / 7 iulie) și anul incendiului (1912 / 1917) diferă → nefolosite."],
 "Știai că în America pâinea feliată a fost interzisă? 🍞\nPrima pâine tăiată la mașină s-a vândut în 1928, în Chillicothe, Missouri. Brutarii nu credeau în ea: ziceau că se usucă repede și că se desface. Apoi, în 1943, în plin război, guvernul a interzis-o, ca să economisească hârtia de ambalat. Interdicția a ținut doar câteva săptămâni.\nAzi pâinea e feliată, dar pe blat stă telefonul descărcat. Priza ATOMKIT din clip se montează în blat: încărcare wireless Qi pentru telefoanele compatibile, 2 prize Schuko, USB-C, 2 USB-A și capac glisant.",
 "Pâinea feliată a fost interzisă în America. Pe bune 🍞\nÎn 1928 s-a vândut prima pâine tăiată la mașină. În ianuarie 1943, în timpul războiului, guvernul american a interzis-o, ca să economisească hârtia de ambalat. Până în martie, interdicția a fost anulată.\nPentru blatul tău de dimineață: priza ATOMKIT din clip are încărcare wireless Qi pentru telefoanele compatibile, 2 prize Schuko pentru espressor sau blender, USB-C, 2 USB-A și un capac glisant care ține praful departe.\nVoi tăiați pâinea acasă sau o luați feliată?",
 "În 1943, America a interzis pâinea feliată, ca să economisească hârtia de ambalat. Voi o luați feliată sau o tăiați acasă? 🍞",
 ("Pâinea feliată a fost INTERZISĂ în America", "Prima pâine tăiată la mașină s-a vândut în 1928, în Chillicothe, Missouri. În 1943, în timpul războiului, guvernul american a interzis-o câteva săptămâni, ca să economisească hârtia de ambalat. Priza încorporabilă în blat ATOMKIT din clip are încărcare wireless Qi pentru telefoanele compatibile, 2 prize Schuko, USB-C, 2 USB-A și capac glisant."),
 "Pâinea feliată, interzisă în SUA în 1943. Azi: priză în blat cu wireless Qi, 2 Schuko, USB-C, 2 USB-A și capac glisant.", "În 1943, pâinea feliată a fost interzisă în America. Știai? 🍞",
 TAGS, "Alege priza wireless de blat pe atentales.ro.", True)
