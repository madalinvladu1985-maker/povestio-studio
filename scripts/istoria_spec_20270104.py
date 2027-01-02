"""Specurile pentru 04.01.2027 pentru formatul „istoria lucrurilor”. Uz: python scripts/istoria_spec_20270103.py → istoria/*.json"""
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
D = "verificari/demo/ist_20270104"
AA = "{AtentAles.ro|Atent Ales punct ro}."
LM = ("Liviu Mihai", "Q1khAM9K4Mi6p5TK0ueC"); AN = ("Antonia", "3z9q8Y7plHbvhDZehEII")

# 1. Atent Ales 08:09 — priză: primul filtru de cafea (Melitta Bentz, Dresda, 1908), din sugativa din caietul fiului
spec("AA_20270104_0809_FiltrulDinCaiet", D, "priza", LM, [
 P("Primul filtru de cafea *era o foaie de caiet!*", fond="galben", marime=[.84, 1.0], titluri=[T("DE CAIET?!", "caiet", px=160)], efecte=[BOOM("caiet")]),
 I("{1908.|O mie nouă sute opt.} Cafeaua? *Amară și cu zaț!*", f("img_caf_19081", [.5, .45, 1], [.5, .4, .8]), titluri=[T("1908", px=210)], efecte=[dict(e="bzz", la="zaț")]),
 I("Rupe o foaie *din caietul fiului!*", f("img_caf_caiet2", [.55, .5, .85], [.55, .45, .74]), titluri=[T("CAIETUL?!", "fiului", px=160)], efecte=[BOOM("fiului")]),
 I("Găurește un vas. *Gata filtrul!*", f("img_caf_gauri1", [.5, .5, .9], [.5, .55, .76]), titluri=[T("GATA!", "filtrul", px=190)], efecte=[dict(e="ding", la="filtrul")]),
 P("Uită-te! *Și-a făcut firmă!*", fond="mov", marime=[1.05, 1.3], rot=5, titluri=[T("FIRMĂ!", "firmă", px=190)], efecte=[BOOM("firmă")]),
 I("Și tu? Cafetiera și fierbătorul, *pe o priză!*", f("img_caf_azi2", [.5, .5, 1], [.45, .55, .78]), titluri=[T("O PRIZĂ?!", "priză", px=150)], efecte=[BOOM("priză")]),
 dict(tip="card", voce="Priza, *direct în blat!*", fond="albastru", cadre=[dict(f="poza_O_2", box=[.02, .45, .98, .82])], titluri=[E("ÎN BLAT", "negru", "blat")], efecte=[dict(e="sus", la="blat")]),
 dict(tip="card", voce="Două Schuko. *Plus trei {USB!|u-se-be!}*", fond="rosu", cadre=[dict(f="poza_O_5", box=[.02, .28, .98, .72])], titluri=[E("2 SCHUKO", "rosu", "Două"), E("USB-C + 2 × USB-A", "teal", "trei")]),
 dict(tip="card", voce="Și buton *de oprire!*", fond="teal", cadre=[dict(f="poza_O_4", box=[.05, .72, .95, .96])], titluri=[E("BUTON ON/OFF", "negru", "buton")], efecte=[dict(e="ding", la="oprire")]),
 dict(tip="cta", voce="Alege priza cu buton pe " + AA, fond="galben", f="poza_O_1", box=[.0, .3, 1.0, .7], sus="Alege priza cu buton", jos="pe AtentAles.ro")],
 "priza-incorporabila-in-blat-atomkit-2-prize-schuko-2-usb-a-1-usb-c-buton-on-off-neagra", "Filtrul din caiet", ["2 prize Schuko, până la 2400 W", "2 × USB-A 5 V / 2 A, 1 × USB-C", "buton ON/OFF pentru întreruperea alimentării", "doză de încastrare inclusă, cablu 1,8 m, ștecher european", "neagră"],
 ["europeana.eu/en/stories/melitta-bentz-the-woman-who-invented-the-coffee-filter (Dresda; cafeaua îi lăsa „a bitter taste on her lips. Or with grounds in her mouth”; „blotting paper from her eldest son's school notebook”; „pierced holes in the bottom of a brass pot”; protecție 20 iunie 1908; capital 72 de pfenigi)", "dpma.de/english/our_office/publications/ingeniouswomen/110jahrekaffeefilter/index.html („blotting paper from her son's exercise book”, înregistrat pe 20 iunie 1908)", "dpma.de/english/our_office/publications/ingeniouswomen/melittabentz/index.html („a roughly perforated brass cup as a sieve”; firma a început într-o cameră din apartamentul familiei din Dresda; 72 Reichspfennig)"],
 "Primul filtru de cafea a fost o foaie din caietul unui copil ☕ În 1908, la Dresda, Melitta Bentz s-a săturat de cafeaua amară și plină de zaț. A rupt sugativa din caietul de școală al fiului ei, a găurit fundul unui vas de alamă și a pus foaia deasupra. Firma a pornit dintr-o cameră a apartamentului.\nAzi dimineața e altă problemă: cafetiera și fierbătorul se ceartă pe aceeași priză. Priza ATOMKIT se montează direct în blat: 2 prize Schuko, 2 USB-A, un USB-C și buton ON/OFF pentru întreruperea alimentării.",
 "Cum s-a născut filtrul de cafea? ☕\n1. Dresda, 1908: Melitta Bentz bea în fiecare dimineață o cafea amară, cu zaț.\n2. Ia sugativa din caietul de școală al fiului ei și găurește fundul unui vas de alamă.\n3. Pe 20 iunie 1908 primește protecția pentru filtru, iar firma pornește dintr-o cameră de acasă, cu 72 de pfenigi.\nPentru bucătăria de azi: priza ATOMKIT se încorporează în blat, cu 2 prize Schuko, 2 USB-A, un USB-C și buton ON/OFF pentru întreruperea alimentării.\nVoi cum vă faceți cafeaua dimineața: la filtru sau espresso?",
 "În 1908, primul filtru de cafea a fost o foaie de sugativă ruptă din caietul de școală al unui copil, pusă peste un vas de alamă găurit. Voi cum beți cafeaua dimineața? ☕",
 ("Primul FILTRU de cafea era o foaie de CAIET (Dresda, 1908)", "1908, Dresda: Melitta Bentz rupe sugativa din caietul fiului ei și găurește un vas de alamă. Așa apare filtrul de cafea. Azi: priza ATOMKIT din blat, cu 2 prize Schuko, 2 USB-A, un USB-C și buton ON/OFF pentru întreruperea alimentării."),
 "De la filtrul de cafea din caietul unui copil (1908) la priza din blatul de azi: priza ATOMKIT cu 2 Schuko, 2 USB-A, USB-C și buton ON/OFF.", "Ai fi băut cafea prin foaia de caiet? ☕", "#stiaica #curiozitati #istorie #prizaincorporabila #atentales", "Alege priza cu buton pe AtentAles.ro.")

# 2. Atent Ales 17:19 — cadou: „șamponul” era la început un masaj (Sake Dean Mahomed, Brighton, „shampooing surgeon” al regelui)
spec("AA_20270104_1719_SamponulFaraPar", D, "uscator", AN, [
 P("Primul șampon *nu avea legătură cu părul!*", fond="roz", marime=[.82, .97], titluri=[T("FĂRĂ PĂR?!", "părul", px=160)], efecte=[BOOM("părul")]),
 I("Anglia, acum {200|două sute} de ani. *Baie cu aburi!*", f("img_sam_brighton2", [.5, .45, 1], [.5, .38, .8]), titluri=[T("BAIE CU ABURI", "aburi", px=120)], efecte=[dict(e="ding", la="aburi")]),
 I("Te băga într-un cort. *Și te masa prin mâneci!*", f("img_sam_cort1", [.5, .4, 1], [.48, .35, .82]), titluri=[T("PRIN MÂNECI?!", "mâneci", px=130)], efecte=[BOOM("mâneci")]),
 P("Asta era *șamponul!* Un masaj!", fond="mov", marime=[1, 1.15], rot=-4, titluri=[T("UN MASAJ!", "masaj")], efecte=[BOOM("masaj")]),
 I("Pe pereți? *Cârje lăsate de clienți!*", f("img_sam_carje1", [.5, .45, .9], [.5, .4, .78]), titluri=[T("CÂRJE!", "clienți", px=180)], efecte=[dict(e="bzz", la="clienți")]),
 I("Și tu? Părul spălat, *iar timpul, zero!*", f("img_sam_azi1", [.5, .45, 1], [.45, .4, .78]), titluri=[T("ZERO TIMP!", "zero")], efecte=[BOOM("zero")]),
 dict(tip="card", voce="Usuci și coafezi *cu același aparat!*", fond="mov", cadre=[dict(f="poza_R_6", box=[.0, .3, .62, 1.0])], titluri=[E("1200 W", "rosu", "Usuci")], efecte=[dict(e="sus")]),
 dict(tip="card", voce="Se rotește singură. *Patru accesorii!*", fond="roz", cadre=[dict(f="poza_R_2", box=[.0, .35, 1.0, 1.0])], titluri=[E("ROTAȚIE AUTOMATĂ", "rosu", "rotește"), E("4 ACCESORII", "negru", "patru", y=1270)]),
 dict(tip="card", voce="Și vine *în cutie de prezentare!*", fond="galben", cadre=[dict(f="poza_R_0", box=[.02, .05, .98, .98])], titluri=[T("DE DĂRUIT!", "cutie", y=420)], efecte=[dict(e="ding", la="cutie")]),
 dict(tip="cta", voce="Alege peria cu aer cald pe " + AA, fond="roz", f="poza_R_0", box=[.02, .05, .98, .98], sus="Alege peria cu aer cald", jos="pe AtentAles.ro")],
 "perie-rotativa-4-in-1-cu-aer-cald-1200-w", "Șamponul fără păr", ["usucă și coafează în același timp", "rotație automată în ambele direcții", "1200 W, 2 trepte de căldură și aer rece", "4 accesorii: duză concentratoare, perie de îndreptare, perie de volum, perie rotundă", "cutie de prezentare și săculeț de depozitare"],
 ["aramcoworld.com/articles/2018/the-shampooing-surgeon-of-brighton (cuvântul hindi „chámpná” = „to knead or vigorously massage”; „Only later did 'shampoo' come to mean hair-washing”; baie cu aburi, apoi clientul într-un „flannel tent with sleeves protruding inwards”; la intrare „abandoned crutches”; „shampooing surgeon” al regelui George al IV-lea)", "rcseng.ac.uk/library-and-publications/library/blog/sake-dean-mahomed-and-the-benefits-of-shampooing („'Shampooing', which was actually an invigorating massage”; „Shampooing Surgeon to the King”)", "brightonmuseums.org.uk/discovery/history-stories/sake-dean-mahomed-a-well-dressed-shampooer-in-our-jane-austen-display/ (Mahomed's Baths, Brighton; „shampooing surgeon” pentru George al IV-lea și William al IV-lea). Anul deschiderii: 1812 vs 1820 în surse → clipul spune „acum peste 200 de ani”."],
 "Primul „șampon” nu avea nicio legătură cu părul 😳 Acum peste 200 de ani, în Brighton, Anglia, Sake Dean Mahomed a deschis o baie cu aburi. Clientul stătea într-un cort de flanelă, iar maseurul îl masa prin niște mâneci cusute în pereții cortului. Asta se numea „shampooing”, de la un cuvânt hindi pentru masaj. Regele l-a numit „chirurgul lui de șampon”.\nAzi, șamponul e pentru păr, iar după el vine partea grea: uscatul. Peria rotativă 4 în 1 usucă și coafează în același timp, se rotește singură și are 4 accesorii. Vine în cutie de prezentare 🎁",
 "Știai că la început „șamponul” era un masaj? 😳\nCuvântul vine din hindi și însemna „a frământa, a masa”. Acum peste 200 de ani, Sake Dean Mahomed a adus obiceiul în Brighton, Anglia: întâi o baie cu aburi și uleiuri, apoi clientul stătea într-un cort de flanelă și era masat prin mâneci cusute în cort. La intrare atârnau cârjele lăsate de clienți, iar regele George al IV-lea l-a numit „shampooing surgeon”. Abia mai târziu cuvântul a ajuns să însemne spălatul părului.\nPentru după duș: peria rotativă 4 în 1 cu aer cald usucă și coafează în același timp. Rotație automată în ambele direcții, 1200 W, 2 trepte de căldură și aer rece, 4 accesorii (duză, perie de îndreptare, perie de volum, perie rotundă). Vine în cutie de prezentare, cu săculeț de depozitare.\nVoi cât timp stați cu uscătorul dimineața?",
 "La început, „shampooing” însemna masaj: clientul stătea într-un cort de flanelă și era masat prin mâneci cusute în cort. Cuvântul a ajuns abia mai târziu la spălatul părului. Voi știați? 😳",
 ("Primul ȘAMPON era un MASAJ într-un cort de flanelă", "Acum peste 200 de ani, în Brighton, „shampooing” însemna masaj: clientul stătea într-un cort de flanelă și era masat prin mâneci. Azi: peria rotativă 4 în 1, care usucă și coafează în același timp, cu 4 accesorii, în cutie de prezentare."),
 "Idee de cadou pentru ea 🎁 Perie rotativă 4 în 1 cu aer cald: usucă și coafează în același timp, rotație automată, 1200 W, 4 accesorii, cutie de prezentare.", "Ai fi intrat în cortul de șampon? 😳", "#curiozitati #stiaica #ideicadou #cadoupentruea #atentales", "Alege peria cu aer cald pe AtentAles.ro.")
