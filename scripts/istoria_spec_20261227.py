"""Specurile pentru 27.12 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261227.py → istoria/*.json"""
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
def spec(id, dir, pers, voce, sc, handle, scurt, fapte, surse, ig, fb, th, yt, pin, tik, tags, cta, atom=False):
    u = f"https://atentales.ro/products/{handle}"; L = lambda r: f"{u}?utm_source={r}&utm_medium=short&utm_campaign=povestio&utm_content={id}"; d = id.split("_")
    pl = {"tiktok": {"text": f"{tik}\n{AI}\n{tags}"}, "instagram": {"text": f"{ig}\n{cta}\n{AI}\n{tags}"}, "facebook": {"text": f"{fb}\n{cta[:-1]}: {L('facebook')}\n{AI}\n{tags}"},
          "threads": {"text": f"{th}\n{AI}"}, "youtube": {"titlu": yt[0], "descriere": f"{yt[1]} {cta[:-1]}: {L('youtube')}\n{AI}"}, "pinterest": {"text": f"{pin} {cta} {AI}", "link": L("pinterest")}, "first_comment": ""}
    s = dict(id=id, v=1, dir=dir, personaj=pers, voce_nume=voce[0], voce_id=voce[1], titlu_scurt=scurt, programare=dict(data=f"{d[1][:4]}-{d[1][4:6]}-{d[1][6:]}", ora=f"{d[2][:2]}:{d[2][2:]}"),
             campanie="atomkit_brand" if atom else "istoria", scene=sc, platforme=pl, produs=dict(handle=handle, url=u, fapte_din_fisa=fapte), surse_istorice=surse)
    (RAD / "istoria").mkdir(exist_ok=True); (RAD / "istoria" / f"{id}.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
D = "verificari/demo/ist_20261227"
DESC = "{atentales.ro|Atent Ales punct ro}."; KIT = "{ATOMKIT|Atom Kit}"; AA = "{AtentAles.ro|Atent Ales punct ro}."


# 1. Atent Ales 08:20 — priză: Ethernet are numele unui lucru care nu există
spec("AA_20261227_0820_EterulDinCablu", D, "priza", ("Liviu Mihai", "Q1khAM9K4Mi6p5TK0ueC"), [
 P("Cablul de internet are nume de *ceva care nu există!*", fond="rosu", marime=[.84, 1.0], titluri=[T("NU EXISTĂ?!", "există", px=150)], efecte=[BOOM("există")]),
 P("*Habar n-ai!*", fond="galben", marime=[1.1, 1.36], rot=5, efecte=[BOOM()]),
 I("Fizicienii căutau *eterul.* N-au găsit *nimic!*", f("img_eth_fizicieni2", [.5, .45, 1], [.5, .4, .82], gri=True), titluri=[T("ETERUL", "eterul", px=170), T("NIMIC!", "nimic")], efecte=[BOOM("nimic")]),
 I("{1973.|Șaptezeci și trei.} Bob Metcalfe botează rețeaua *Ethernet!*", f("img_eth_parc1", [.5, .45, 1], [.5, .38, .85]), titluri=[T("1973", px=210), E("ETHER-NET", "rosu", "Ethernet", y=1270)], efecte=[BOOM("Ethernet")]),
 P("De la eter! *Uită-te!*", fond="teal", marime=[1, 1.15], rot=-4, titluri=[T("FANTOMA!", "Uită-te")], efecte=[BOOM()]),
 I("Și tu? *Sub birou,* după cablu!", f("img_eth_azi2", [.5, .5, 1], [.45, .55, .75]), titluri=[T("SERIOS?!", "Sub")], efecte=[BOOM("Sub")]),
 I("Apeși. *Iese din masă!*", f("poza_HD_3", [.5, .5, .56], [.5, .55, .44], rapid=True), efecte=[dict(e="sus", la="Iese")]),
 I("Două prize. {USB.|U-se-be.} Rețea. *HDMI!*", f("poza_HD_1", [.55, .5, .56], [.6, .5, .48]), titluri=[E("2 PRIZE", "rosu", "Două"), E("USB-A + USB-C", "teal", "U-se-be"), E("LAN + HDMI", "negru", "Rețea")]),
 I("Gata? *Dispare!*", f("poza_HD_2", [.5, .65, .56], [.5, .72, .44], rapid=True), titluri=[T("PUF!", "Dispare")], efecte=[BOOM("Dispare")]),
 dict(tip="cta", voce=f"Alege priza cu rețea pe {AA}", f="poza_HD_1", box=[.15, .25, .99, .78], sus="Alege priza cu rețea", jos="pe AtentAles.ro")],
 "priza-pop-up-in-mobilier-atomkit-2-prize-schuko-usb-a-usb-c-hdmi-si-retea-neagra", "Cablul cu nume de fantomă", ["2 prize Schuko 16 A", "USB-A și USB-C", "port LAN", "port HDMI", "dispare complet în blat"],
 ["spectrum.ieee.org/ethernet-ieee-milestone (memo Metcalfe, Xerox PARC, 1973; „captive ether”)", "resources.telegeography.com (luminiferous ether, 22.05.1973)"],
 "Fiecare cablu de rețea poartă numele unui lucru care nu există 👻\nÎn secolul al XIX-lea, fizicienii credeau că lumina călătorește printr-un „eter”. Nu l-au găsit. În 1973, Bob Metcalfe a botezat după el rețeaua pe care o folosești și azi: Ethernet.\nCapitolul de azi stă în masă: priza pop-up ATOMKIT cu 2 prize Schuko, USB-A, USB-C, port LAN și HDMI. Când ai terminat, dispare complet în blat.",
 "Adevărat sau fals: Ethernet vine de la un lucru inventat de fizicieni, care nu există? 👻\nAdevărat. „Eterul” era mediul prin care se credea că se propagă lumina. Bob Metcalfe, la Xerox PARC, a numit așa rețeaua lui, în 1973.\nPentru masa de ședințe sau biroul de acasă: priza pop-up ATOMKIT cu 2 prize, USB-A, USB-C, rețea și HDMI, care dispare în blat când nu o folosești.\nTu știai de unde vine numele?",
 "Cablul vostru de internet are numele unui lucru care nu există: eterul. Mai știți vreun nume de-ăsta ciudat? 👻",
 ("De ce se numește Ethernet? Cablul cu nume de fantomă", "Fizicienii secolului al XIX-lea credeau că lumina se propagă prin „eter”. În 1973, la Xerox PARC, Bob Metcalfe a botezat după el rețeaua Ethernet. Varianta pentru birou: priză pop-up ATOMKIT cu 2 prize Schuko, USB-A, USB-C, LAN și HDMI, care dispare în blat."),
 "De la eterul fizicienilor la priza din masă cu 2 prize Schuko, USB-A, USB-C, LAN și HDMI.", "Știai de unde vine numele „Ethernet”? 👻", "#stiaica #curiozitati #ethernet #prizaincorporabila #atentales", "Alege priza cu rețea pe AtentAles.ro.")

# 2. Atent Ales 17:01 — cadou: valurile Marcel, cleștele încins pe flacără
spec("AA_20261227_1701_ValulMarcel", D, "uscator", ("Andreea", "QtObtrglHRaER8xlDZsr"), [
 P("Străbunica se ondula cu un clește *încins pe flacără!*", fond="roz", marime=[.82, .97], titluri=[T("PE FLACĂRĂ?!", "flacără", px=150)], efecte=[BOOM("flacără")]),
 I("Paris. Coaforul *Marcel.*", f("img_par_paris1", [.5, .45, 1], [.45, .5, .8], gri=True), titluri=[T("PARIS, 1872", px=130)]),
 I("Îl încinge și… *direct pe păr!*", f("img_par_fum1", [.5, .45, .95], [.5, .4, .72]), titluri=[T("FSSS!", "direct", px=200)], efecte=[dict(e="bzz", la="direct")]),
 I("Valurile Marcel. *Anii douăzeci le adoră!*", f("img_par_anii202", [.5, .5, 1], [.5, .42, .8]), titluri=[T("ANII '20", px=150)], efecte=[BOOM("adoră")]),
 I("Și azi? Patru aparate. *Niciun loc!*", f("img_par_azi1", [.5, .5, 1], [.5, .55, .75]), titluri=[T("PATRU?!", "Patru")], efecte=[BOOM("Niciun")]),
 dict(tip="card", voce="Asta face tot: drept, bucle, creponat, *valuri retro!*", fond="mov", cadre=[dict(f="poza_PL_1", box=[.0, .0, .5, .52])], titluri=[E("4 STILURI", "rosu", "tot")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Douăsprezece trepte, *pe ecran!*", fond="roz", cadre=[dict(f="poza_PL_7", box=[.3, .72, 1.0, .98])], titluri=[E("120–230 °C", "negru", "Douăsprezece")]),
 dict(tip="card", voce="Vine în cutie. *Gata de dăruit!*", fond="galben", cadre=[dict(f="poza_PL_0", box=[.02, .4, .99, .99])], titluri=[T("CADOU!", "cutie", y=420)], efecte=[dict(e="ding", la="cutie")]),
 dict(tip="cta", voce=f"Alege placa 4 în 1 pe {AA}", fond="roz", f="poza_PL_0", box=[.02, .4, .99, .99], sus="Alege placa 4 în 1", jos="pe AtentAles.ro")],
 "placa-si-ondulator-de-par-4-in-1-cilindru-36-mm", "Bucle cu cleștele pe flacără", ["4 stiluri: îndreptare, ondulare, creponare, valuri retro", "12 trepte, 120–230 °C", "afișaj LED", "livrat în cutia originală"],
 ["en.wikipedia.org/wiki/Marcelling (Marcel Grateau, anii 1870; populare în anii '20)", "hji.co.uk/hairdressing-icons-marcel-grateau (1872, Paris, clești încălziți pe arzătoare cu gaz)"],
 "Acum 150 de ani, la Paris, un coafor pe nume Marcel încingea cleștele pe flacără și făcea valuri în păr 🔥\nÎn anii '20, „valurile Marcel” erau peste tot.\nAzi le faci cu un singur aparat: placa și ondulatorul 4 în 1 trece de la păr drept la bucle, creponat și valuri retro, cu 12 trepte de temperatură între 120 și 230 °C. Vine în cutia originală, potrivită pentru cadou 🎁",
 "Știi de unde vin valurile retro? 🔥\nDe la Marcel Grateau, coafor din Paris, care în 1872 lucra cu clești încălziți pe flacăra de gaz. În anii '20, coafura lui era la modă.\nPentru cine are patru aparate pe raft: placa și ondulatorul 4 în 1 face îndreptare, ondulare, creponare și valuri retro, cu afișaj LED și 12 trepte de temperatură. Livrată în cutia originală, e o idee bună de cadou 🎁",
 "Străbunicele noastre se ondulau cu cleștele încins pe flacără. Voi cu ce vă faceți buclele? 🔥",
 ("Bucle cu cleștele pe FLACĂRĂ? Povestea valurilor Marcel", "În 1872, la Paris, coaforul Marcel Grateau făcea valuri cu clești încălziți pe flacără; în anii '20, „valurile Marcel” erau la modă. Azi: placa și ondulatorul 4 în 1, cu îndreptare, ondulare, creponare și valuri retro, 12 trepte între 120 și 230 °C, afișaj LED, în cutia originală."),
 "Idee de cadou pentru ea 🎁 Placă și ondulator 4 în 1: drept, bucle, creponat și valuri retro, 12 trepte de temperatură, în cutia originală.", "Tu ai fi încercat cleștele pe flacără? 🔥", "#curiozitati #stiaica #ideicadou #valuriretro #atentales", "Alege placa 4 în 1 pe AtentAles.ro.")
