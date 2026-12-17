"""Specurile din 18.12 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20261218.py → istoria/*.json"""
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
D = "verificari/demo/ist_20261218"
DESC = "{atentales.ro|Atent Ales punct ro}."; KIT = "{ATOMKIT|Atom Kit}"; AA = "{AtentAles.ro|Atent Ales punct ro}."

# 1. Atent Ales 08:22 — demo-ul aprobat, cu voce ElevenLabs
D0 = "verificari/demo/istoria_prizei"
spec("AA_20261218_0822_PrizaDeOSutaDeAni", D0, "priza", ("Daniel Mihai", "0okaJWIq26j9LWMEOE8N"), [
 P("Băi! Priza ta are *o sută de ani!*", fond="rosu", marime=[.86, 1.02], titluri=[T("100 DE ANI", "sută")], efecte=[BOOM("sută")]),
 P("Și tu *habar n-ai!*", fond="galben", marime=[1.1, 1.36], rot=5, efecte=[BOOM()]),
 I("Germania, anii *douăzeci.*", f("img_fier2", [.5, .45, 1], [.5, .45, .88], gri=True), titluri=[T("GERMANIA, 1926", px=110)]),
 I("Scoteai fierul din priză și *te curentai!*", f("img_fier2", [.5, .42, .9], [.42, .42, .68]), titluri=[T("BZZZT!", "curentai", px=200)], efecte=[dict(e="bzz", la="curentai", fulgere=[[190, 830, 760, 620], [190, 830, 640, 1250]])]),
 I("Apare Albert și pune două cleme *de metal.*", f("img_albert1", [.5, .4, 1], [.5, .38, .88]), titluri=[E("ALBERT BÜTTNER", "rosu", "Albert", y=1270)]),
 P("*Uită-te* la ele!", fond="teal", marime=[1, 1.15], titluri=[T("ALEA!", "ele")], efecte=[BOOM()]),
 I("Și tu, după o sută de ani? Te târăști *sub birou!*", f("img_birou1", [.55, .62, .95], [.55, .62, .78]), f("img_birou2", [.5, .4, .95], [.5, .4, .75]), titluri=[T("SERIOS?!", "sub")], efecte=[BOOM("sub")]),
 P("Băi, priza *a evoluat!*", fond="teal", marime=[.95, 1.15], rot=4, efecte=[BOOM("evoluat")]),
 I("Apeși. *Urcă din blat!*", f("poza_1", [.25, .76, .4], [.56, .5, .46], rapid=True), efecte=[dict(e="sus", la="Urcă")]),
 I("Trei prize. {USB.|U-se-be.} Încărcare *fără fir.*", f("poza_2", [.52, .62, .46], [.52, .62, .42]), titluri=[E("3 PRIZE", "rosu", "Trei"), E("USB-A + USB-C", "teal", "U-se-be"), E("WIRELESS 15 W", "negru", "Încărcare")]),
 I("Gata? *Dispare!*", f("poza_1", [.56, .5, .46], [.26, .8, .38], rapid=True), titluri=[T("PUF!", "Dispare")], efecte=[BOOM("Dispare")]),
 dict(tip="cta", voce=f"Alege priza ascunsă pe {AA}", f="poza_1", box=[.236, .164, .893, .757], sus="Alege priza ascunsă", jos="pe AtentAles.ro")],
 "priza-pop-up-incastrabila-5-in-1-atomkit-one-za-3-prize-usb-a-usb-c-wireless-15-w-alba", "Priza ta are 100 de ani", ["3 prize", "USB-A și USB-C", "wireless 15 W", "coboară complet în blat"],
 ["plugsocketmuseum.nl (brevet DRP 489003, Albert Büttner, 1926)", "en.wikipedia.org/wiki/Schuko"],
 "Priza din perete are o poveste de o sută de ani 🔌\nÎn anii '20, când scoteai fierul din priză, te puteai curenta. Un neamț, Albert Büttner, a pus două cleme de metal pentru împământare. Le ai și azi pe perete.\nCapitolul următor urcă din blat: 3 prize, USB-A, USB-C și wireless de 15 W pentru dispozitivele compatibile. Când ai terminat, coboară la loc.",
 "Știai la ce folosesc cele două cleme de metal din priză? 🔌\nSunt împământarea, iar ideea vine din Germania anilor '20, de la Albert Büttner.\nO sută de ani mai târziu, priza stă ascunsă în blat: o apeși și urcă, cu 3 prize, USB-A, USB-C și încărcare wireless de 15 W pentru dispozitivele compatibile.\nTu știai povestea asta?",
 "Cele două cleme de metal din priza voastră au o sută de ani ca idee. Cine știa la ce folosesc? 🔌",
 ("De ce are priza două cleme de metal? Povestea de 100 de ani", "În anii '20, oamenii se puteau curenta când scoteau aparatele din priză. Albert Büttner a brevetat priza cu două cleme de împământare, strămoșul prizei Schuko de azi. Varianta modernă: priză pop-up cu 3 prize, USB-A, USB-C și wireless 15 W, care coboară în blat."),
 "Povestea prizei, de la 1926 la priza care se ascunde în blat: 3 prize, USB-A, USB-C și wireless 15 W.", "Știai la ce folosesc clemele alea două din priză? 🔌", "#istorie #curiozitati #stiaica #prizaincorporabila #atentales", "Alege priza ascunsă pe AtentAles.ro.")

# 2. ATOMKIT 08:12 — de ce USB-ul nu intră din prima
spec("AK_20261218_0812_IST01_UsbDinPrima", D, "usb", ("Bogdan Gamaleț", "NKQBjfoAhInP7Bjx6P7l"), [
 P("Știi de ce {USB-ul|u-se-be-ul} nu intră *din prima?*", fond="rosu", marime=[.8, .95], titluri=[T("DE CE?!", "din")], efecte=[BOOM("din")]),
 P("Ca să iasă *ieftin!*", fond="galben", marime=[1, 1.2], rot=5, efecte=[BOOM("ieftin")]),
 I("Anii nouăzeci. Un inginer se satură de imprimanta *de acasă.*", f("img_usb_imprimanta1", [.5, .5, 1], [.6, .55, .8]), titluri=[T("ANII '90", px=150)]),
 I("Și face {USB-ul.|u-se-be-ul.} Dar cu două fețe bune costa *dublu!*", f("img_usb_ingineri2", [.5, .45, 1], [.5, .5, .82]), titluri=[T("DUBLU!", "dublu")], efecte=[BOOM("dublu")]),
 P("Așa că l-au lăsat *așa!*", fond="teal", marime=[1, 1.15], rot=-4, efecte=[BOOM()]),
 I("Și tu îl întorci *de trei ori!*", f("img_usb_azi2", [.5, .45, 1], [.52, .38, .72]), titluri=[T("IAR NU!", "trei")], efecte=[BOOM("trei")]),
 I("Aici ai de toate. Doi vechi, unul nou, care intră *oricum!*", f("poza_CAPAC3_2", [.5, .55, .56], [.55, .55, .46]), f("poza_CAPAC3_3", [.55, .55, .56], [.62, .5, .46]), titluri=[E("2 × USB-A", "albastru", "Doi"), E("1 × USB-C", "rosu", "unul")]),
 I("Plus trei prize. Închizi capacul. *Gata!*", f("poza_CAPAC3_1", [.5, .5, .56], [.5, .5, .56]), f("poza_CAPAC3_7", [.5, .55, .56], [.5, .55, .5]), titluri=[E("3 PRIZE", "negru", "trei")], efecte=[BOOM("Gata")]),
 dict(tip="cta", voce=f"Descoperă gama {KIT} pe {DESC}", f="poza_CAPAC3_0", box=[.03, .12, .97, .85], sus="Descoperă gama ATOMKIT", jos="pe atentales.ro")],
 "priza-incorporabila-in-blat-atomkit-3-prize-usb-a-si-usb-c-18-w-capac-de-protectie-neagra", "De ce nu intră USB-ul din prima?", ["3 prize", "2 × USB-A, 1 × USB-C", "capac de protecție"],
 ["pcworld.com 2015 (Ajay Bhatt: „twice as many wires, that means twice the cost”; imprimanta de acasă)", "NPR 2019"],
 "Îl pui: nu intră. Îl întorci: nu intră. Îl mai întorci o dată: intră 😤\nInginerul care a condus echipa USB a explicat de ce: un conector bun pe ambele părți cerea de două ori mai multe fire și costa dublu.\nÎn priza ATOMKIT din clip ai 2 porturi USB-A, un USB-C (intră pe orice parte) și 3 prize, sub un capac.",
 "De câte ori întorci mufa USB până intră? 😤\nNu e vina ta. Ajay Bhatt, omul care a condus echipa USB la Intel, a spus că varianta cu două fețe ar fi costat dublu.\nPriza de blat ATOMKIT din clip are 2 USB-A, un USB-C care intră pe orice parte și 3 prize sub capac.",
 "De câte ori întoarceți mufa USB până intră? Noi: de trei ori, mereu. 😤",
 ("De ce nu intră USB-ul din prima? Răspunsul inginerului", "Ajay Bhatt, care a condus echipa USB la Intel, a explicat de ce mufa nu e reversibilă: ar fi avut nevoie de două ori mai multe fire și ar fi costat dublu. Priza de blat ATOMKIT din clip are 2 USB-A, 1 USB-C și 3 prize sub un capac."),
 "De ce USB-ul nu intră din prima și ce porturi ai într-o priză de blat: 2 USB-A, 1 USB-C și 3 prize.", "Din câte încercări îți intră USB-ul? 😤", "#stiaica #curiozitati #usb #prizaincorporabila #atomkit", "Descoperă gama ATOMKIT pe atentales.ro.", True)

# 3. Atent Ales 17:06 — cadou: părul uscat cu aspiratorul
spec("AA_20261218_1706_ParulCuAspiratorul", D, "uscator", ("Gabriela", "kZXTQfulCLOSFsxuZQHx"), [
 P("Stai! Femeile își uscau părul cu *aspiratorul!*", fond="roz", marime=[.8, .95], titluri=[T("CUUUM?!", "aspiratorul")], efecte=[BOOM("aspiratorul")]),
 I("Nu râde. *Pe bune!*", f("img_par_aspirator2", [.5, .4, 1], [.55, .3, .7], rapid=True), efecte=[BOOM("bune")]),
 I("Anii douăzeci. O revistă te învăța *cum să pui furtunul!*", f("img_par_revista2", [.5, .45, 1], [.5, .35, .75]), titluri=[T("ANII '20", px=150)]),
 P("Uscătoarele aveau vreo *sută de wați!*", fond="mov", marime=[.9, 1], titluri=[T("100 W", "sută")], efecte=[BOOM("sută")]),
 I("Și azi? Uscătorul într-o mână, peria în cealaltă. *Circ!*", f("img_par_azi2", [.5, .45, 1], [.5, .35, .72]), titluri=[T("CIRC!", "Circ")], efecte=[BOOM("Circ")]),
 dict(tip="card", voce="Asta usucă și coafează *deodată!*", fond="teal", cadre=[dict(f="poza_PERIE_0", box=[.04, .63, .99, .96])], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Se rotește singură. Are patru accesorii.", fond="roz", y=950, cadre=[dict(f="poza_PERIE_0", box=[.04, .63, .99, .96]), dict(f="poza_PERIE_2", box=[.03, .535, .98, .99])], titluri=[E("ROTAȚIE AUTOMATĂ", "mov", "rotește"), E("4 ACCESORII", "rosu", "patru")]),
 dict(tip="card", voce="Și vine în *cutie de cadou!*", fond="galben", cadre=[dict(f="poza_PERIE_0", box=[.55, .2, .995, .6])], titluri=[T("CADOU!", "cutie", y=420)], efecte=[dict(e="ding", la="cutie")]),
 dict(tip="cta", voce=f"Alege peria rotativă pe {AA}", fond="roz", f="poza_PERIE_0", box=[.04, .6, .99, .97], sus="Alege peria rotativă", jos="pe AtentAles.ro")],
 "perie-rotativa-4-in-1-cu-aer-cald-1200-w", "Își uscau părul cu aspiratorul", ["usucă și coafează în același timp", "rotație automată", "4 accesorii", "cutie de prezentare"],
 ["vintagehairstyling.com (Popular Mechanics, anii '20: furtun la evacuarea aspiratorului)", "vintageinn.ca (aspiratorul; uscătoare din anii '20 de ~100 W)"],
 "Acum o sută de ani, revistele te învățau să-ți usuci părul cu furtunul aspiratorului 😳\nAzi e mai simplu: peria rotativă 4 în 1 usucă și coafează în același timp, se rotește automat în ambele direcții și are 4 accesorii. Vine în cutie de prezentare, gata de pus sub brad 🎄",
 "Adevărat sau fals: în anii '20, femeile își uscau părul cu aspiratorul? 😳\nAdevărat. O revistă a vremii explica cum legi furtunul la evacuarea aspiratorului.\nPentru cine ține azi uscătorul într-o mână și peria în cealaltă: peria rotativă 4 în 1 le face pe amândouă deodată, se rotește singură și vine cu 4 accesorii, în cutie de cadou 🎄",
 "Bunica bunicii voastre își usca părul cu aspiratorul. Serios. Voi ce ați folosit în lipsă de uscător? 😳",
 ("Își uscau părul cu ASPIRATORUL? Povestea uscătorului de păr", "În anii '20, revistele explicau cum îți usuci părul cu furtunul legat la aspirator, iar primele uscătoare aveau în jur de 100 W. Azi, peria rotativă 4 în 1 de 1200 W usucă și coafează în același timp, cu rotație automată și 4 accesorii, în cutie de prezentare."),
 "Cadou de Crăciun pentru ea 🎄 Perie rotativă 4 în 1 cu aer cald: usucă și coafează în același timp, 4 accesorii, cutie de prezentare.", "Tu ai fi încercat cu aspiratorul? 😳", "#curiozitati #stiaica #cadouridecraciun #cadoupentruea #atentales", "Alege peria rotativă pe AtentAles.ro.")

# 4. ATOMKIT 17:20 — Tesla și lumina fără fir
spec("AK_20261218_1720_IST02_TeslaFaraFir", D, "bec", ("Cristi Romana", "sGcPNcpR5PikknzyXcy7"), [
 P("Curentul fără fir e mai bătrân ca *străbunica ta!*", fond="albastru", marime=[.8, .95], titluri=[T("FĂRĂ FIR?!", "fără", px=170)], efecte=[BOOM("străbunica")]),
 P("*Nu crezi?* Ascultă!", fond="rosu", marime=[1, 1.2], rot=-5, efecte=[BOOM()]),
 I("New York, {1891.|o mie opt sute nouăzeci și unu.} Nikola Tesla, *pe scenă.*", f("img_tesla_tuburi2", [.5, .5, 1], [.5, .42, .9], gri=True), titluri=[T("1891", px=210)]),
 I("Ia în mâini două tuburi de sticlă. *Se aprind!*", f("img_tesla_tuburi2", [.5, .42, .95], [.55, .33, .72]), titluri=[T("ZZZAP!", "aprind")], efecte=[dict(e="bzz", la="aprind", fulgere=[[260, 560, 820, 620]])]),
 I("Fără *niciun fir!* Lumea, *cu gura căscată!*", f("img_tesla_public1", [.5, .6, 1], [.5, .62, .8]), efecte=[BOOM("niciun")]),
 I("Și tu? Te lupți *cu cablurile!*", f("img_tesla_azi1", [.46, .5, .95], [.46, .42, .66]), titluri=[T("SERIOS?!", "cablurile")], efecte=[BOOM("cablurile")]),
 I("Pui telefonul. *Se încarcă!*", f("poza_W1_1", [.33, .7, .46], [.36, .72, .4]), titluri=[E("WIRELESS", "teal", "Se"), E("telefoane compatibile", "negru", "încarcă", px=52)], efecte=[dict(e="ding", la="încarcă")]),
 I("Plus două {USB-uri|u-se-be-uri} și o priză, *direct în mobilă!*", f("poza_W1_4", [.5, .75, .46], [.55, .75, .42]), titluri=[E("2 × USB-A", "albastru", "două"), E("1 SCHUKO", "rosu", "priză")]),
 dict(tip="cta", voce=f"Descoperă gama {KIT} pe {DESC}", f="poza_W1_0", box=[.02, .07, .99, .95], sus="Descoperă gama ATOMKIT", jos="pe atentales.ro")],
 "priza-incorporabila-atomkit-incarcare-wireless-1-priza-schuko-2-usb-a-neagra", "Curent fără fir în 1891", ["încărcare wireless pentru telefoane compatibile", "2 × USB-A", "1 × Schuko", "montaj încastrat în mobilier"],
 ["gothamcenter.org (W. B. Carlson: Columbia, mai 1891, câte un tub în fiecare mână, între două plăci)", "sfu.ca/~ljilja (prelegerile lui Tesla, 1891 și 1893)"],
 "1891, New York: Nikola Tesla ține în mâini două tuburi de sticlă și ele se aprind, fără niciun fir legat de ele ⚡\nAzi pui telefonul compatibil pe priză și se încarcă. În același loc ai și 2 porturi USB-A, și o priză Schuko, montate direct în mobilă.",
 "Ce s-a întâmplat în 1891 la New York, în fața unei săli întregi? ⚡\nNikola Tesla a ținut câte un tub de sticlă în fiecare mână, între două plăci legate la curent. Tuburile s-au aprins fără fir.\nPriza ATOMKIT din clip încarcă wireless telefoanele compatibile și mai are 2 USB-A și o priză Schuko.",
 "Tesla aprindea lumini fără fir în 1891. Voi câte cabluri aveți acum pe birou? ⚡",
 ("Tesla aprindea lumina FĂRĂ FIR în 1891", "În mai 1891, la Columbia, Nikola Tesla a ținut în mâini două tuburi care s-au aprins fără să fie legate la vreun fir. Priza încorporabilă ATOMKIT din clip are încărcare wireless pentru telefoane compatibile, 2 USB-A și o priză Schuko."),
 "De la demonstrația lui Tesla din 1891 la încărcarea wireless din birou.", "Câte cabluri ai acum pe birou? ⚡", "#tesla #istorie #stiaica #incarcarewireless #atomkit", "Descoperă gama ATOMKIT pe atentales.ro.", True)
