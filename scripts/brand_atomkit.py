"""Brandul ATOMKIT din Metricool (blogId 8595258, doar TikTok) — Mădălin, 05.12.
Aceeași structură ca în campania ATOMKIT (scripts/campanie_atomkit.py: hook „Știai că / Vrei să / Hai să vedem /
Uite cum / Avem / Hai să-ți arăt”, voce Bogdan Gamaleț, 25–30 s, CTA „Descoperă gama ATOMKIT pe atentales.ro.”),
dar cu scripturi NOI: alt hook, alt unghi și alte fapte decât ATK01–21 și decât clipurile de prize de pe Atent Ales.
Programul (Mădălin, 05.12 seara): 3 clipuri/zi — primul între 08 și 10, al doilea între 13 și 15, al treilea între 20 și 21 → 08:30 · 14:30 · 20:30
(alte ore decât Atent Ales: 10:00/13:00/18:00 și campania 09/14/19). AKB01 a ieșit pe 05.12 la ~18:00 (ID-ul păstrează 1645). Doar TikTok, brandul ATOMKIT.
Uz: python scripts/brand_atomkit.py [nr ...]   (fără argumente: toate)
Fișierele: clipuri/<data>/AK_<data>_<ora>_AKB<nr>_<slug>.json; programare: python scripts/metricool_postare.py <id> <v>
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from campanie_atomkit import H as _H, OK as _OK, VOCE, SET, CTA_VOCE, REPO

H = dict(_H, QR="priza-incorporabila-in-blat-atomkit-incarcare-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c")
OK = dict(_OK, QR=[0, 1, 3, 4, 5, 6],  # 07.12: poze noi pe site (rem18-*.webp); 2 = „15W” (nu e în fișă), 7 = cote decupaj (nu sunt în fișă) → NU. AKB01 folosea indicii vechi
          ONE=[0, 3, 4],
          W1=[1, 3, 4, 5],  # 07.12: poze noi pe site (rem10-v3-*); 0, 2, 6 = „15W” / „5 V / 2,1 A” (nu sunt în fișă), 7 = cote 195×60 (nu sunt în fișă) → NU; CTA pe poza 1
          HDMI=[0, 1, 2, 3, 4, 5, 6, 7],  # 07.12: planșa nouă (mv25-*): 5 = porturi (în fișă), 6 = ramă 26,6 × 11,8 cm (în fișă), 7 = conținutul pachetului (în fișă)
          ARG=[0, 1, 2, 3, 4, 5, 7],  # 07.12: planșa nouă (mv70-*); 6 = „buton de deschidere” (nu e în fișă) → NU
          ONOFF=[0, 1, 2, 3, 4, 7],  # 07.12: poze noi pe site (rem17-*); 5 = „indicator luminos”, 6 = cote 190×60 / decupaj 160×55 (nu sunt în fișă) → NU
          QI=[0, 1, 2, 3, 4, 5, 6],  # 07.12: poze noi pe site (rem12-*); 7 = 430/280/100 mm + decupaj 267×70 (nu sunt în fișă) → NU
          QIA=[0, 1, 3, 4, 5, 7],
          CAPAC3=[0, 1, 2, 3, 6, 7])  # 08.12: poze noi pe site (mv68-*); 4 = „capac rabatabil … ferite de praf”, 5 = cote 270×70 / 45 mm (nu sunt în fișă) → NU  # 07.12: poze noi (rem114-*); 2 = „15W” (fișa nu dă puterea Qi), 6 = „6 în 1” → NU; 7 = 265×90×60 + decupaj 235×75 (în fișă)  # 06.12: pozele ONE de pe site au fost înlocuite (02-…6-in-1, 05-…control-tactil = NU); 0 produs, 3 home office, 4 masă conferințe
PAUZA = 0.45
# nr → (data, ora); următoarele se adaugă zilnic (vezi docs/AGENT_ZILNIC.md → „Brandul ATOMKIT”).
# Din 14.12 (Mădălin, 12.12): 2 clipuri/zi, ora reală din `python -m povestio.ore_zilnice <data>` → câmpul „atomkit”.
SLOT = {1: ("2026-12-05", "16:45"), 2: ("2026-12-05", "20:30"),
        3: ("2026-12-06", "08:30"), 4: ("2026-12-06", "14:30"), 5: ("2026-12-06", "20:30"),
        6: ("2026-12-07", "08:30"), 7: ("2026-12-07", "14:30"), 8: ("2026-12-07", "20:30"),
        9: ("2026-12-08", "08:30"), 10: ("2026-12-08", "14:30"), 11: ("2026-12-08", "20:30"),
        12: ("2026-12-09", "08:30"), 13: ("2026-12-09", "14:30"), 14: ("2026-12-09", "20:30"),
        15: ("2026-12-10", "08:30"), 16: ("2026-12-10", "14:30"), 17: ("2026-12-10", "20:30"),
        18: ("2026-12-11", "08:30"), 19: ("2026-12-11", "14:30"),
        20: ("2026-12-11", "20:30"), 21: ("2026-12-12", "08:30"),
        22: ("2026-12-12", "14:30"), 23: ("2026-12-12", "20:30"),
        24: ("2026-12-13", "08:30"), 25: ("2026-12-13", "14:30"),
        26: ("2026-12-13", "20:30"),
        27: ("2026-12-14", "08:20"), 28: ("2026-12-14", "17:22"),
        29: ("2026-12-15", "08:35"), 30: ("2026-12-15", "17:55"),
        31: ("2026-12-16", "08:24"), 32: ("2026-12-16", "17:10")}  # 19 adăugat după manifestul lui 18

C = {}
C[1] = dict(p="QR", slug="WirelessSiCapac", hook="stiai_ca", titlu="Wireless și capac, în aceeași priză",
 sc=[("QR", 0, "deschis", "Wireless\n*și capac?*", "Știai că o priză de blat poate avea și încărcare wireless, și capac?", None, None),
     ("QR", 1, "inchis", "Pui telefonul.\n*Se încarcă.*", "Pui telefonul compatibil pe zona dedicată și se încarcă, pe standard Qi.", None, "Qi"),
     ("QR", 7, "deschis", "Capac\n*rabatabil*", "Ridici capacul rabatabil", None, None),
     ("QR", 6, "deschis", "2 Schuko\n*+ 2 USB-A + 1 USB-C*", "și ai două prize Schuko, două porturi USB-A și un port USB-C.", "și ai 2 prize Schuko, 2 porturi USB-A și un port USB-C.", None),
     ("QR", 4, "inchis", "Capacul la loc.\n*Blat ordonat.*", "Cu capacul pus la loc, blatul arată ordonat.", None, None),
     ("QR", 3, "inchis", "Birou, bucătărie,\n*noptieră*", "Se montează în blat sau în mobilier. Șuruburile de montaj sunt în pachet.", None, None)],
 fapte=["wireless Qi", "2 Schuko + 3 USB", "capac rabatabil"],
 tags="#prizaincorporabila #atomkit #incarcarewireless #organizare #amenajare")
C[2] = dict(p="PDG", slug="GriFaraPrizeSubBirou", hook="vrei", titlu="Fără să mai cauți prize sub birou",
 sc=[("PDG", 1, "inchis", "Cauți prize\n*sub birou?*", "Vrei să nu mai cauți prize sub birou?", None, None),
     ("PDG", 0, "deschis", "Un modul rotund,\n*gri*", "Uite un modul rotund, gri, care stă direct în mobilier.", None, None),
     ("PDG", 3, "deschis", "USB-C\n*Power Delivery 20 W*", "Telefonul îl încarci rapid pe USB-C, cu Power Delivery de douăzeci de wați.", "Telefonul îl încarci rapid pe USB-C, cu Power Delivery de 20 W.", "20 W"),
     ("PDG", 3, "inchis", "+ USB-A\n*+ priză cu împământare*", "Pentru al doilea cablu ai un port USB-A. Și ai o priză cu împământare.", None, None),
     ("PDG", 0, "inchis", "Nu-l folosești?\n*Închizi clapeta.*", "Nu-l folosești? Închizi clapeta. Cablul de alimentare vine deja atașat.", None, None)],
 fapte=["USB-C PD 20 W", "USB-A", "finisaj gri"],
 tags="#prizaincorporabila #atomkit #birou #designinterior #usbc")
C[3] = dict(p="ONE", slug="RetractabilaSauPopUp", hook="hai_sa_vedem", titlu="Retractabilă sau pop-up 5 în 1?",
 sc=[("ONE", 0, "deschis", "Retractabilă\n*sau pop-up 5 în 1?*", "Hai să vedem: ATOMKIT One sau ATOMKIT One Z?", None, None),
     ("ONE", 2, "inchis", "One:\n*2 USB de 18 W*", "Ambele au trei prize de două mii cinci sute de wați și wireless de cincisprezece wați. La One ai două porturi USB de optsprezece wați.", "Ambele au 3 prize de 2500 W și wireless de 15 W. La One ai 2 porturi USB de 18 W.", None),
     ("Z", 4, "inchis", "One Z:\n*USB-A + USB-C*", "One Z are un port USB-A și un port USB-C.", None, None),
     ("ONE", 5, "deschis", "One:\n*gaură 125 mm*", "Montajul diferă. One intră într-o gaură de o sută douăzeci și cinci de milimetri.", "Montajul diferă. One intră într-o gaură de 125 mm.", None),
     ("Z", 0, "deschis", "One Z:\n*gaură 120 mm*", "One Z, într-un orificiu de o sută douăzeci de milimetri. Verifică fișa înainte să tai blatul.", "One Z, într-un orificiu de 120 mm. Verifică fișa înainte să tai blatul.", None)],
 fapte=["3 prize, 2500 W", "wireless 15 W", "125 mm / 120 mm"],
 tags="#prizaincorporabila #atomkit #bucatarie #sfaturi #prizapopup")
C[4] = dict(p="ARG", slug="CoboaraIncet", hook="uite_cum", titlu="Priza care coboară încet în masă",
 sc=[("ARG", 0, "deschis", "Coboară încet\n*în masă*", "Uite cum coboară încet o priză în masă.", None, None),
     ("ARG", 2, "inchis", "Revenire\n*lentă*", "Priza retractabilă ATOMKIT are un mecanism cu revenire lentă și se ascunde complet în blat.", None, None),
     ("ARG", 5, "deschis", "Wireless\n*15 W*", "Pe panoul argintiu încarci wireless, cu cincisprezece wați.", "Pe panoul argintiu încarci wireless, cu 15 W.", None),
     ("ARG", 7, "inchis", "1 Schuko\n*+ USB-A + USB-C PD 20 W*", "Când se ridică, ai o priză Schuko, un port USB-A și un USB-C Power Delivery de douăzeci de wați.", "Când se ridică, ai o priză Schuko, un port USB-A și un USB-C Power Delivery de 20 W.", None),
     ("ARG", 1, "deschis", "Birou, masă\n*de conferință*", "Merge pe biroul de acasă, pe masa de conferință sau pe insula din bucătărie.", None, None)],
 fapte=["revenire lentă", "wireless 15 W", "USB-C PD 20 W"],
 tags="#prizaincorporabila #atomkit #prizaretractabila #birou #incarcarewireless")
C[5] = dict(p="HDMI", slug="Deschidere45Grade", hook="avem", titlu="Priza care se deschide la 45 de grade",
 sc=[("HDMI", 2, "deschis", "Se deschide\n*la 45 de grade*", "Avem o priză care se deschide la patruzeci și cinci de grade.", "Avem o priză care se deschide la 45 de grade.", None),
     ("HDMI", 0, "deschis", "Lin\n*și silențios*", "Priza pop-up ATOMKIT pentru mobilier apare cu o mișcare lină și silențioasă.", None, None),
     ("HDMI", 4, "inchis", "HDMI + rețea\n*+ 2 Schuko*", "Înăuntru ai două prize Schuko, USB-A, USB-C, un port HDMI și un port de rețea.", "Înăuntru ai 2 prize Schuko, USB-A, USB-C, un port HDMI și un port de rețea.", None),
     ("HDMI", 3, "inchis", "Orizontal\n*sau vertical*", "O poți monta pe orizontală sau pe verticală, în lemn, MDF sau granit.", None, None),
     ("HDMI", 5, "inchis", "Șablon de decupare\n*în pachet*", "Șablonul de decupare e inclus, iar când termini, priza dispare în blat.", None, "Șablon")],
 fapte=["deschidere la 45°", "HDMI + rețea", "șablon inclus"],
 tags="#prizaincorporabila #atomkit #salasedinte #hdmi #birou")

C[6] = dict(p="ONOFF", slug="ButonCareOpresteTot", hook="hai_sa_iti_arat", titlu="De ce are priza asta un buton",
 sc=[("ONOFF", 0, "deschis", "De ce are\n*un buton?*", "Hai să-ți arăt de ce are priza asta un buton.", None, None),
     ("ONOFF", 3, "inchis", "O apăsare.\n*Alimentarea oprită.*", "Cu butonul ON OFF întrerupi rapid alimentarea. Fără să scoți ștecherele din priză.", None, "ON/OFF"),
     ("ONOFF", 1, "deschis", "2 Schuko\n*până la 2400 W*", "Ai două prize Schuko, până la două mii patru sute de wați.", "Ai 2 prize Schuko, până la 2400 W.", None),
     ("ONOFF", 2, "inchis", "2 USB-A\n*+ 1 USB-C*", "Pentru telefon și tabletă ai două porturi USB-A și un port USB-C.", "Pentru telefon și tabletă ai 2 porturi USB-A și un port USB-C.", None),
     ("ONOFF", 0, "deschis", "Doză inclusă,\n*cablu de 1,8 m*", "În cutie primești și doza de încastrare. Cablul are un metru și optzeci.", "În cutie primești și doza de încastrare. Cablul are 1,8 m.", "Doză inclusă"),
     ("ONOFF", 5, "inchis", "Insulă, birou,\n*atelier*", "Se potrivește pe insula din bucătărie, pe birou sau pe masa din atelier.", None, None)],
 fapte=["buton ON/OFF", "doză inclusă", "cablu 1,8 m"],
 tags="#prizaincorporabila #atomkit #atelier #bucatarie #amenajare")
C[7] = dict(p="CAPAC3", slug="TreiPrizeSubCapac", hook="stiai_ca", titlu="Trei prize sub un singur capac",
 sc=[("CAPAC3", 0, "deschis", "Trei prize\n*sub un capac?*", "Știai că trei prize încap sub un singur capac?", None, None),
     ("CAPAC3", 3, "inchis", "Laptop, lampă,\n*încărcător*", "Laptopul, lampa și încărcătorul au fiecare locul lor, direct în blatul biroului.", None, "3 prize"),
     ("CAPAC3", 5, "deschis", "Capacul jos.\n*Biroul liber.*", "Când nu le folosești, lași capacul jos și priza arată discret.", None, None),
     ("CAPAC3", 4, "deschis", "USB-C + USB-A\n*18 W*", "Pentru telefon ai un port USB-C și unul USB-A, cu încărcare rapidă de optsprezece wați.", "Pentru telefon ai un port USB-C și unul USB-A, cu încărcare rapidă de 18 W.", "18 W"),
     ("CAPAC3", 0, "inchis", "Protecție\n*pentru copii*", "Are protecție pentru copii și se fixează în blat cu șuruburi.", None, None),
     ("CAPAC3", 2, "deschis", "Birou, bucătărie,\n*masă de ședință*", "Merge pe birou, în bucătărie sau pe masa de ședință.", None, None)],
 fapte=["3 prize", "USB-C + USB-A, 18 W", "capac de protecție"],
 tags="#prizaincorporabila #atomkit #birouacasa #organizarebirou #amenajare")
C[8] = dict(p="W1", slug="TelefonCeasTableta", hook="vrei", titlu="Telefon, ceas și tabletă, din același loc",
 sc=[("W1", 0, "deschis", "Telefon, ceas,\n*tabletă?*", "Vrei să încarci telefonul, ceasul și tableta din același loc?", None, None),
     ("W1", 1, "inchis", "Telefonul:\n*îl așezi deasupra*", "Telefonul compatibil stă pe zona dedicată și se încarcă. Fără niciun cablu.", None, "wireless"),
     ("W1", 2, "deschis", "Ceasul și tableta:\n*2 porturi USB-A*", "Pentru ceasul inteligent și tabletă ai două porturi USB-A.", "Pentru ceasul inteligent și tabletă ai 2 porturi USB-A.", None),
     ("W1", 6, "inchis", "Plus o priză\n*Schuko*", "Mai rămâne o priză Schuko, pentru veioză sau pentru laptop.", None, "16 A"),
     ("W1", 0, "inchis", "Lemn, PAL\n*sau MDF*", "Se montează în lemn, PAL sau MDF. În noptieră, în comodă sau în masa de lucru.", None, None)],
 fapte=["wireless", "2 USB-A", "1 Schuko"],
 tags="#prizaincorporabila #atomkit #incarcarewireless #dormitor #organizare")
C[9] = dict(p="ZA", slug="CeIncapeInCilindru", hook="hai_sa_vedem", titlu="Ce ascunde un singur cilindru",
 sc=[("ZA", 0, "deschis", "Ce ascunde\n*un cilindru?*", "Hai să vedem ce ascunde un singur cilindru.", None, None),
     ("ZA", 3, "inchis", "Trei prize\n*până la 2500 W*", "Trei prize, pentru aparate de până la două mii cinci sute de wați.", "Trei prize, pentru aparate de până la 2500 W.", None),
     ("ZA", 2, "deschis", "USB-A 12 W\n*+ USB-C*", "Un port USB-A de doisprezece wați și un port USB-C.", "Un port USB-A de 12 W și un port USB-C.", None),
     ("ZA", 6, "inchis", "Și încărcare\n*wireless 15 W*", "Și încarci telefonul wireless, cu cincisprezece wați.", "Și încarci telefonul wireless, cu 15 W.", None),
     ("ZA", 1, "deschis", "Aluminiu și ABS,\n*cablu de 1,5 m*", "Corpul e din aluminiu și ABS. Cablul are un metru și jumătate. Apoi cilindrul coboară la loc, în blat.", "Corpul e din aluminiu și ABS. Cablul are 1,5 m. Apoi cilindrul coboară la loc, în blat.", None)],
 fapte=["3 prize, 2500 W", "USB-A + USB-C", "wireless 15 W"],
 tags="#prizaincorporabila #atomkit #prizapopup #bucatarie #insulabucatarie")

C[10] = dict(p="QIA", slug="CapaculRamaneJos", hook="uite_cum", titlu="Încarci telefonul cu capacul lăsat jos",
 sc=[("QIA", 4, "deschis", "Încarci telefonul\n*cu capacul jos*", "Uite cum încarci telefonul fără să ridici capacul.", None, None),
     ("QIA", 1, "inchis", "Zona Qi\n*rămâne deasupra*", "Zona de încărcare wireless Qi rămâne accesibilă și când capacul e lăsat jos.", None, "Qi"),
     ("QIA", 7, "deschis", "Ridici capacul\n*doar pentru prize*", "Capacul rabatabil îl ridici doar când ai nevoie de prize și de porturi.", None, None),
     ("QIA", 6, "inchis", "2 Schuko · 2 USB-A\n*+ 1 USB-C*", "Dedesubt: două Schuko, două USB-A și un USB-C.", "Dedesubt: 2 Schuko, 2 USB-A și un USB-C.", None),
     ("QIA", 3, "inchis", "Cablu de 1,8 m,\n*ștecher european*", "Cablul are un metru și optzeci, cu ștecher european. Merge pe noptieră, pe birou sau pe blatul din bucătărie.", "Cablul are 1,8 m, cu ștecher european. Merge pe noptieră, pe birou sau pe blatul din bucătărie.", "1,8 m")],
 fapte=["Qi cu capacul jos", "2 Schuko + 3 USB", "cablu 1,8 m"],
 tags="#prizaincorporabila #atomkit #incarcarewireless #noptiera #mobilieralb")
C[11] = dict(p="ONE", slug="BlatGrosSauSubtire", hook="avem", titlu="Priza pentru blat gros sau subțire",
 sc=[("ONE", 0, "deschis", "Blat gros\n*sau subțire?*", "Avem o priză care intră și în blat gros, și în blat subțire.", None, None),
     ("ONE", 4, "inchis", "Grosimea blatului:\n*8–60 mm*", "ATOMKIT One se montează în blaturi de la opt până la șaizeci de milimetri.", "ATOMKIT One se montează în blaturi de la 8 până la 60 mm.", "8–60 mm"),
     ("ONE", 3, "deschis", "O gaură rotundă\n*+ inelul de prindere*", "Îți trebuie o gaură rotundă de o sută douăzeci și cinci de milimetri. Inelul de prindere e în pachet.", "Îți trebuie o gaură rotundă de 125 mm. Inelul de prindere e în pachet.", None),
     ("ONE", 0, "inchis", "USB: 5 / 9 / 12 V\n*până la 18 W*", "Porturile USB lucrează pe cinci, nouă sau doisprezece volți. Până la optsprezece wați.", "Porturile USB lucrează pe 5, 9 sau 12 V. Până la 18 W.", None),
     ("ONE", 4, "deschis", "Cablu de 1,5 m.\n*Apoi dispare.*", "Cablul are un metru și jumătate. Iar când nu-ți mai trebuie, priza se retrage complet în blat.", "Cablul are 1,5 m. Iar când nu-ți mai trebuie, priza se retrage complet în blat.", None)],
 fapte=["blat 8–60 mm", "gaură 125 mm", "USB până la 18 W"],
 tags="#prizaincorporabila #atomkit #blatbucatarie #prizaretractabila #amenajare")

C[12] = dict(p="QI", slug="PrizaLangaEspressor", hook="hai_sa_iti_arat", titlu="Priza de lângă espressor",
 sc=[("QI", 0, "deschis", "Priza de lângă\n*espressor*", "Hai să-ți arăt priza care stă lângă espressor.", None, None),
     ("QI", 3, "inchis", "Capac\n*glisant*", "Are un capac glisant. Capacul alunecă într-o parte și prizele apar.", None, "glisant"),
     ("QI", 0, "deschis", "Ferite\n*de praf*", "Când nu le folosești, capacul le ferește de praf.", None, None),
     ("QI", 1, "inchis", "2 Schuko\n*2400 W în total*", "Ai două prize Schuko, cu o putere totală de două mii patru sute de wați.", "Ai 2 prize Schuko, cu o putere totală de 2400 W.", None),
     ("QI", 0, "inchis", "Telefonul\n*pe zona Qi*", "Cât se face cafeaua, telefonul compatibil se încarcă wireless, pe standard Qi.", None, "Qi"),
     ("QI", 3, "deschis", "USB-C + 2 USB-A,\n*cablu de 1,8 m*", "Ai și un port USB-C, două porturi USB-A și un cablu de un metru și optzeci.", "Ai și un port USB-C, 2 porturi USB-A și un cablu de 1,8 m.", None)],
 fapte=["capac glisant", "2 Schuko, 2400 W", "wireless Qi"],
 tags="#prizaincorporabila #atomkit #bucatarie #espressor #organizarebucatarie")
C[13] = dict(p="ARG", slug="PanouDeTreiMilimetri", hook="stiai_ca", titlu="Un panou de doar 3 mm deasupra blatului",
 sc=[("ARG", 0, "deschis", "Panoul are\n*doar 3 mm*", "Știai că panoul acestei prize are doar trei milimetri?", "Știai că panoul acestei prize are doar 3 mm?", None),
     ("ARG", 2, "inchis", "Corpul stă\n*sub blat*", "Corpul stă sub blat. Deasupra rămâne panoul din aliaj de aluminiu.", None, None),
     ("ARG", 3, "deschis", "Sub blat:\n*7 cm adâncime*", "Sub blat îți trebuie șapte centimetri liberi, pentru carcasa de jos.", "Sub blat îți trebuie 7 cm liberi, pentru carcasa de jos.", "70 mm"),
     ("ARG", 7, "deschis", "Telefonul,\n*direct pe panou*", "Telefonul compatibil se încarcă direct pe panou, wireless. Priza și porturile USB stau ascunse până se deschide.", None, "15 W"),
     ("ARG", 0, "inchis", "Cablu de 1,8 m.\n*Apoi se ascunde.*", "Cablul are un metru și optzeci. Apoi priza se ascunde complet în blat.", "Cablul are 1,8 m. Apoi priza se ascunde complet în blat.", None)],
 fapte=["panou 3 mm", "7 cm sub blat", "wireless 15 W"],
 tags="#prizaincorporabila #atomkit #prizaretractabila #montaj #birou")

C[14] = dict(p="Z", slug="TreiLaptopuriLaMasa", hook="vrei", titlu="Trei laptopuri la aceeași masă",
 sc=[("Z", 4, "deschis", "Trei laptopuri\n*la aceeași masă?*", "Vrei ca trei colegi să lucreze la aceeași masă, fără prelungitor?", None, None),
     ("Z", 6, "inchis", "Trei prize,\n*fiecare cu locul ei*", "În mijlocul mesei urcă un cilindru cu trei prize. Câte una pentru fiecare laptop.", None, "3 prize"),
     ("Z", 0, "deschis", "Telefonul?\n*Stă deasupra.*", "Telefonul compatibil stă deasupra și se încarcă wireless, cu cincisprezece wați.", "Telefonul compatibil stă deasupra și se încarcă wireless, cu 15 W.", "15 W"),
     ("Z", 6, "deschis", "USB-A + USB-C\n*pentru restul*", "Pentru căști sau tabletă mai ai un port USB-A și un port USB-C.", None, None),
     ("Z", 7, "inchis", "Gata lucrul?\n*Masa rămâne goală.*", "La final, cilindrul coboară, iar masa rămâne goală, gata de cafea.", None, "pop-up")],
 fapte=["3 prize", "USB-A + USB-C", "wireless 15 W"],
 tags="#prizaincorporabila #atomkit #masadeconferinta #birou #prizapopup")
C[15] = dict(p="HDMI", slug="BirouCuMonitorExtern", hook="hai_sa_vedem", titlu="Ce trebuie la un birou cu monitor extern",
 sc=[("HDMI", 0, "deschis", "Birou cu\n*monitor extern?*", "Hai să vedem ce trebuie la un birou cu monitor extern.", None, None),
     ("HDMI", 3, "inchis", "HDMI\n*direct din blat*", "Un port HDMI, pentru monitor, direct din blat.", None, "HDMI"),
     ("HDMI", 4, "inchis", "Internet\n*prin cablu*", "Un port LAN, ca laptopul să aibă internet prin cablu.", None, "LAN"),
     ("HDMI", 0, "deschis", "2 Schuko\n*+ USB-A + USB-C*", "Două prize Schuko, pentru laptop și lampă. Plus USB-A și USB-C, pentru telefon.", "2 prize Schuko, pentru laptop și lampă. Plus USB-A și USB-C, pentru telefon.", None),
     ("HDMI", 2, "deschis", "Seara,\n*dispare în blat*", "Seara apeși capacul, iar priza dispare în blat. Cablul are un metru și optzeci.", "Seara apeși capacul, iar priza dispare în blat. Cablul are 1,8 m.", "1,8 m")],
 fapte=["HDMI + LAN", "2 Schuko + 2 USB", "cablu 1,8 m"],
 tags="#prizaincorporabila #atomkit #birouacasa #monitor #hdmi")

C[16] = dict(p="QR", slug="SaseConexiuniOBanda", hook="uite_cum", titlu="Șase conexiuni într-o singură bandă",
 sc=[("QR", 0, "deschis", "Șase conexiuni,\n*o singură bandă*", "Uite cum stau șase conexiuni într-o singură bandă.", None, None),
     ("QR", 1, "inchis", "Corpul:\n*aprox. 26,5 cm*", "Corpul are în jur de douăzeci și șase de centimetri și jumătate.", "Corpul are în jur de 26,5 cm.", "26,5 cm"),
     ("QR", 3, "deschis", "2 Schuko\n*laptop + monitor*", "Două prize Schuko: una pentru laptop, una pentru monitor.", "2 prize Schuko: una pentru laptop, una pentru monitor.", None),
     ("QR", 4, "inchis", "Telefonul\n*pe cercul Qi*", "Telefonul compatibil îl pui pe cerc și se încarcă wireless.", None, "Qi"),
     ("QR", 6, "deschis", "2 USB-A\n*+ 1 USB-C*", "Căștile și ceasul au două porturi USB-A și unul USB-C.", "Căștile și ceasul au 2 porturi USB-A și unul USB-C.", None),
     ("QR", 5, "inchis", "Capac rabatabil,\n*cablu de 1,8 m*", "Capacul rabatabil acoperă prizele când nu-ți trebuie. Lungimea cablului: un metru și optzeci.", "Capacul rabatabil acoperă prizele când nu-ți trebuie. Lungimea cablului: 1,8 m.", "1,8 m")],
 fapte=["corp aprox. 26,5 cm", "2 Schuko + 3 USB", "wireless Qi"],
 tags="#prizaincorporabila #atomkit #birouacasa #incarcarewireless #setupbirou")
C[17] = dict(p="CAPAC3", slug="TreiPrizeInInsula", hook="avem", titlu="Trei prize pentru insula din bucătărie",
 sc=[("CAPAC3", 0, "deschis", "Trei prize\n*pentru insulă*", "Avem trei prize pentru insula din bucătărie.", None, None),
     ("CAPAC3", 2, "inchis", "Tableta cu rețeta,\n*la îndemână*", "Tableta cu rețeta stă lângă tine, conectată la portul USB.", None, "USB"),
     ("CAPAC3", 5, "deschis", "Pentru aparate\n*și electrocasnice mici*", "Cele trei prize sunt pentru aparate electrice și electrocasnice mici.", "Cele 3 prize sunt pentru aparate electrice și electrocasnice mici.", None),
     ("CAPAC3", 4, "deschis", "USB-C + USB-A\n*încărcare de 18 W*", "Telefonul se încarcă rapid, cu optsprezece wați, pe USB-C sau USB-A.", "Telefonul se încarcă rapid, cu 18 W, pe USB-C sau USB-A.", "18 W"),
     ("CAPAC3", 5, "inchis", "Gata gătitul?\n*Capacul la loc.*", "Gata gătitul? Capacul se lasă la loc, peste prize.", None, None),
     ("CAPAC3", 0, "inchis", "16 A,\n*protecție pentru copii*", "Are curent nominal de șaisprezece amperi și protecție pentru copii. Manualul de instalare e în cutie.", "Are curent nominal de 16 A și protecție pentru copii. Manualul de instalare e în cutie.", "16 A")],
 fapte=["3 prize, 16 A", "USB-C + USB-A, 18 W", "capac de protecție"],
 tags="#prizaincorporabila #atomkit #insulabucatarie #bucatarie #organizarebucatarie")

C[18] = dict(p="QIA", slug="PrizaAlbaBirouAlb", hook="hai_sa_iti_arat", titlu="O priză albă pentru un birou alb",
 sc=[("QIA", 3, "deschis", "Pentru un\n*birou alb*", "Hai să-ți arăt o priză albă, pentru un birou alb.", None, None),
     ("QIA", 1, "inchis", "Stă în blat,\n*nu pe blat*", "Stă încastrată în blat. Iar spațiul de pe birou rămâne liber.", None, "încastrată"),
     ("QIA", 0, "deschis", "Telefonul\n*direct pe priză*", "Telefonul compatibil îl lași pe zona Qi și se încarcă wireless.", None, "Qi"),
     ("QIA", 5, "inchis", "2 Schuko · 2 USB-A\n*+ 1 USB-C*", "Ridici capacul. Dedesubt stau două prize Schuko și trei porturi USB. Două de tip A, unul de tip C.", "Ridici capacul. Dedesubt stau 2 prize Schuko și 3 porturi USB. 2 de tip A, unul de tip C.", None),
     ("QIA", 7, "deschis", "Corpul:\n*265 × 90 mm*", "Corpul are douăzeci și șase de centimetri și jumătate, pe nouă centimetri.", "Corpul are 26,5 cm, pe 9 cm.", "265 × 90 mm"),
     ("QIA", 4, "inchis", "Birou, bucătărie,\n*living*", "Se potrivește pe birou, în bucătăria albă sau în mobilierul din living.", None, None)],
 fapte=["finisaj alb", "wireless Qi", "2 Schuko + 3 USB"],
 tags="#prizaincorporabila #atomkit #biroualb #incarcarewireless #designinterior")
C[19] = dict(p="ONOFF", slug="CeScrieLaUsb", hook="stiai_ca", titlu="Ce scrie la USB pe o priză de blat",
 sc=[("ONOFF", 0, "deschis", "Ce scrie\n*la USB?*", "Știai că la o priză de blat contează și ce scrie la USB?", None, None),
     ("ONOFF", 1, "deschis", "USB-A:\n*5 V / 2 A*", "Porturile USB-A de la priza asta? Doi amperi.", "Porturile USB-A de la priza asta? 2 A, la 5 V.", "5 V / 2 A"),
     ("ONOFF", 2, "inchis", "+ 1 port\n*USB-C*", "Mai ai și un port USB-C, pentru al treilea cablu.", None, None),
     ("ONOFF", 4, "inchis", "2 Schuko,\n*până la 2400 W*", "Laptopul și monitorul merg pe cele două Schuko. Puterea maximă: două mii patru sute de wați. Curentul maxim: șaisprezece amperi.", "Laptopul și monitorul merg pe cele 2 Schuko. Puterea maximă: 2400 W. Curentul maxim: 16 A.", "16 A"),
     ("ONOFF", 3, "deschis", "În blat\n*sau în mobilier*", "Corpul e din plastic negru și se montează încastrat, în blat sau în mobilier.", None, None),
     ("ONOFF", 7, "inchis", "Doză inclusă,\n*cablu de 1,8 m*", "Priza vine cu doză de încastrare. Iar cablul are un metru și optzeci.", "Priza vine cu doză de încastrare. Iar cablul are 1,8 m.", None)],
 fapte=["USB-A 5 V / 2 A", "2 Schuko, 2400 W", "16 A"],
 tags="#prizaincorporabila #atomkit #usbc #birou #amenajare")
C[20] = dict(p="ZA", slug="BlatulLiberDupaGatit", hook="vrei", titlu="Blatul liber după gătit",
 sc=[("ZA", 1, "deschis", "Blatul liber\n*după gătit?*", "Vrei ca blatul să rămână liber după gătit?", None, None),
     ("ZA", 3, "deschis", "Coborâtă în blat,\n*cât nu-ți trebuie*", "Cât timp nu-ți trebuie, ATOMKIT One ZA rămâne coborâtă în blat.", None, "pop-up"),
     ("ZA", 2, "inchis", "Trei prize\n*pentru blat*", "Când o ridici, ai trei prize. Până la două mii cinci sute de wați.", "Când o ridici, ai 3 prize. Până la 2500 W.", "2500 W"),
     ("ZA", 6, "inchis", "Protecție\n*la suprasarcină*", "Are protecție la suprasarcină și termosiguranță.", None, "16 A, 250 V"),
     ("ZA", 0, "deschis", "Telefonul,\n*wireless 15 W*", "Sus, telefonul compatibil se încarcă wireless, cu cincisprezece wați.", "Sus, telefonul compatibil se încarcă wireless, cu 15 W.", None),
     ("ZA", 3, "inchis", "Orificiu\n*de 120 mm*", "Se montează într-un orificiu de o sută douăzeci de milimetri.", "Se montează într-un orificiu de 120 mm.", "120 mm")],
 fapte=["3 prize, 16 A", "protecție la suprasarcină", "orificiu 120 mm"],
 tags="#prizaincorporabila #atomkit #prizapopup #insulabucatarie #bucatariealba")
C[21] = dict(p="QI", slug="TreiIncaperiOPriza", hook="hai_sa_vedem", titlu="Aceeași priză, în trei încăperi",
 sc=[("QI", 1, "deschis", "Aceeași priză,\n*trei încăperi*", "Hai să vedem aceeași priză în trei încăperi.", None, None),
     ("QI", 3, "deschis", "Biroul\n*de acasă*", "Pe biroul de acasă, laptopul stă pe o priză Schuko. Monitorul, pe a doua.", None, "2 Schuko"),
     ("QI", 4, "inchis", "Blatul\n*din bucătărie*", "Pe blatul din bucătărie, blenderul are priza lui. Telefonul se încarcă wireless, pe standard Qi.", None, "Qi"),
     ("QI", 5, "deschis", "Masa\n*de ședințe*", "La masa de ședințe, colegii au un port USB-C și două porturi USB-A.", "La masa de ședințe, colegii au un port USB-C și 2 porturi USB-A.", None),
     ("QI", 2, "inchis", "Capacul glisant,\n*peste prize*", "Apoi tragi capacul glisant peste prize. Rămâne o bandă neagră, la nivelul blatului.", None, "glisant"),
     ("QI", 6, "deschis", "2400 W în total,\n*cablu de 1,8 m*", "Putere totală: două mii patru sute de wați. Cablul are un metru și optzeci.", "Putere totală: 2400 W. Cablul are 1,8 m.", None)],
 fapte=["birou, bucătărie, ședințe", "wireless Qi", "USB-C + 2 USB-A"],
 tags="#prizaincorporabila #atomkit #birouacasa #bucatarie #salasedinte")

C[22] = dict(p="W1", slug="LocPeNoptiera", hook="uite_cum", titlu="Loc liber pe noptieră", p0=1,
 sc=[("W1", 4, "deschis", "Loc liber\n*pe noptieră*", "Uite cum faci loc pe noptieră.", None, None),
     ("W1", 1, "deschis", "Trei lucruri,\n*o singură piesă*", "Priza intră în noptieră. Și adună trei lucruri într-o singură piesă.", None, "încastrată"),
     ("W1", 4, "inchis", "Veioza\n*pe priza Schuko*", "Veioza merge pe priza Schuko, de șaisprezece amperi.", "Veioza merge pe priza Schuko, de 16 A.", "16 A"),
     ("W1", 3, "deschis", "Telefonul,\n*fără cablu*", "Telefonul compatibil îl lași deasupra, pe zona wireless. Și se încarcă.", None, "wireless"),
     ("W1", 5, "inchis", "Ceasul și căștile:\n*2 porturi USB-A*", "Ceasul și căștile au două porturi USB-A.", "Ceasul și căștile au 2 porturi USB-A.", None),
     ("W1", 1, "inchis", "Protecție\n*pentru copii*", "Are protecție pentru copii. Și se prinde în mobilier cu șuruburi.", None, None)],
 fapte=["1 Schuko, 16 A", "2 USB-A", "wireless"],
 tags="#prizaincorporabila #atomkit #noptiera #dormitor #incarcarewireless")
C[23] = dict(p="HDMI", slug="PrizaPentruReceptie", hook="avem", titlu="O priză pentru biroul de la recepție",
 sc=[("HDMI", 2, "deschis", "O priză\n*pentru recepție*", "Avem o priză pentru biroul de la recepție.", None, None),
     ("HDMI", 1, "deschis", "Ramă din\n*aluminiu*", "Rama e din aluminiu, iar partea de jos, din plastic. Cântărește cam un kilogram.", "Rama e din aluminiu, iar partea de jos, din plastic. Cântărește aprox. 1 kg.", "aprox. 1 kg"),
     ("HDMI", 5, "deschis", "Curent, internet\n*și imagine*", "Două prize Schuko, un port de rețea și HDMI. Plus USB-A și USB-C, pentru telefon.", "2 prize Schuko, un port de rețea și HDMI. Plus USB-A și USB-C, pentru telefon.", None),
     ("HDMI", 4, "inchis", "Protecție\n*la supratensiune*", "Are protecție la supratensiune. Iar peste prize stă un capac.", None, "16 A / 250 V"),
     ("HDMI", 7, "deschis", "În cutie:\n*șablon + instrucțiuni*", "În cutie găsești priza, șablonul pentru decupare și instrucțiunile de montaj.", None, None)],
 fapte=["ramă din aluminiu", "HDMI + LAN", "protecție la supratensiune"],
 tags="#prizaincorporabila #atomkit #receptie #birou #hdmi")
C[24] = dict(p="ARG", slug="PatruConexiuniOPriza", hook="hai_sa_iti_arat", titlu="O priză, patru conexiuni",
 sc=[("ARG", 0, "deschis", "O priză,\n*patru conexiuni*", "Hai să-ți arăt o priză cu patru conexiuni.", "Hai să-ți arăt o priză cu 4 conexiuni.", None),
     ("ARG", 2, "inchis", "Unu:\n*telefonul, fără cablu*", "Prima e chiar pe panou. Telefonul compatibil se încarcă wireless, cu cincisprezece wați.", "Prima e chiar pe panou. Telefonul compatibil se încarcă wireless, cu 15 W.", "15 W"),
     ("ARG", 5, "deschis", "Doi:\n*o priză Schuko*", "A doua e o priză Schuko, pentru laptop sau pentru lampă.", None, "16 A"),
     ("ARG", 3, "inchis", "Trei și patru:\n*USB-A + USB-C PD 20 W*", "Apoi un port USB-A și un port USB-C, cu Power Delivery de douăzeci de wați.", "Apoi un port USB-A și un port USB-C, cu Power Delivery de 20 W.", None),
     ("ARG", 1, "deschis", "Gata?\n*Rămâne doar panoul*", "La final, priza coboară. Pe birou rămâne doar un panou argintiu, din aluminiu.", None, "aluminiu")],
 fapte=["wireless 15 W", "1 Schuko, 16 A", "USB-C PD 20 W"],
 tags="#prizaincorporabila #atomkit #prizaretractabila #birouacasa #setupbirou")
C[25] = dict(p="QR", slug="TelefonPeBlatulDinBucatarie", hook="stiai_ca", titlu="Telefonul, încărcat pe blatul din bucătărie",
 sc=[("QR", 4, "deschis", "Telefonul,\n*pe blatul din bucătărie?*", "Știai că telefonul se poate încărca direct pe blatul din bucătărie?", None, None),
     ("QR", 1, "deschis", "Cercul Qi,\n*la nivelul blatului*", "Pe cercul din stânga, telefonul compatibil se încarcă wireless.", None, "Qi"),
     ("QR", 3, "inchis", "Ridici capacul:\n*2 prize Schuko*", "Sub capacul rabatabil, mixerul și fierbătorul au două prize Schuko.", "Sub capacul rabatabil, mixerul și fierbătorul au 2 prize Schuko.", None),
     ("QR", 6, "deschis", "+ 2 USB-A\n*+ 1 USB-C*", "Tableta cu rețete are două porturi USB-A și unul USB-C.", "Tableta cu rețete are 2 porturi USB-A și unul USB-C.", None),
     ("QR", 5, "inchis", "Negru havana,\n*16 A*", "Finisajul e negru havana. Curentul nominal: șaisprezece amperi.", "Finisajul e negru havana. Curentul nominal: 16 A.", "16 A"),
     ("QR", 1, "inchis", "Legarea la rețea:\n*electrician autorizat*", "Pentru legarea la rețea, recomandăm un electrician autorizat.", None, None)],
 fapte=["wireless Qi", "2 Schuko + 3 USB", "negru havana"],
 tags="#prizaincorporabila #atomkit #bucatarie #incarcarewireless #blatbucatarie")
C[26] = dict(p="CAPAC3", slug="PrizeleSubCapacDupaProgram", hook="vrei", titlu="Prizele, sub capac după program",
 sc=[("CAPAC3", 7, "deschis", "Prizele, sub capac\n*după program?*", "Vrei ca prizele să stea sub capac după program?", None, None),
     ("CAPAC3", 3, "inchis", "Ziua,\n*ridici capacul*", "Ziua, ridici capacul. Și totul e direct în blat.", None, None),
     ("CAPAC3", 1, "deschis", "Trei prize,\n*protecție pentru copii*", "Sunt trei prize, pentru laptop, monitor și lampă. Cu protecție pentru copii.", "Sunt 3 prize, pentru laptop, monitor și lampă. Cu protecție pentru copii.", "3 prize"),
     ("CAPAC3", 0, "deschis", "2 USB-A + 1 USB-C\n*încărcare de 18 W*", "Plus două porturi USB-A și unul USB-C, cu încărcare rapidă de optsprezece wați.", "Plus 2 porturi USB-A și unul USB-C, cu încărcare rapidă de 18 W.", "18 W"),
     ("CAPAC3", 2, "inchis", "Seara,\n*capacul coboară*", "Seara, capacul coboară peste prize. Și masa arată din nou ordonată.", None, None),
     ("CAPAC3", 6, "deschis", "În cutie:\n*priza + manualul*", "În cutie găsești priza și manualul de instalare.", None, None)],
 fapte=["3 prize", "2 USB-A + 1 USB-C, 18 W", "capac de protecție"],
 tags="#prizaincorporabila #atomkit #birou #organizarebirou #dupaprogram")

C[27] = dict(p="Z", slug="CeTrebuieLaMontaj", hook="hai_sa_vedem", titlu="De ce ai nevoie la montajul în blat",
 sc=[("Z", 0, "deschis", "De ce ai nevoie\n*la montaj?*", "Hai să vedem de ce ai nevoie la montajul prizei în blat.", None, None),
     ("Z", 7, "inchis", "Un orificiu\n*de 120 mm*", "Întâi, un orificiu rotund de o sută douăzeci de milimetri.", "Întâi, un orificiu rotund de 120 mm.", "120 mm"),
     ("Z", 6, "deschis", "Se prinde\n*cu șuruburi*", "Se prinde în orificiu cu șuruburi, după instrucțiunile din pachet.", None, None),
     ("Z", 4, "inchis", "Aluminiu și ABS,\n*cablu de 1,5 m*", "Materialul: aluminiu și ABS. Iar cablul măsoară un metru și jumătate.", "Materialul: aluminiu și ABS. Iar cablul măsoară 1,5 m.", "1,5 m"),
     ("Z", 0, "inchis", "3 prize, USB-A, USB-C\n*+ wireless 15 W*", "Odată montată, primești trei prize, USB-A, USB-C și încărcare fără fir.", "Odată montată, primești 3 prize, USB-A, USB-C și încărcare fără fir.", "15 W"),
     ("Z", 7, "deschis", "Conectarea la curent:\n*electrician autorizat*", "Conectarea la curent? Pentru ea, recomandăm un electrician autorizat.", None, None)],
 fapte=["orificiu 120 mm", "fixare cu șuruburi", "3 prize + USB + wireless"],
 tags="#prizaincorporabila #atomkit #prizapopup #montaj #blatbucatarie")
C[28] = dict(p="QIA", slug="MasoriBlatulInainte", hook="uite_cum", titlu="Măsori blatul înainte să comanzi priza",
 sc=[("QIA", 4, "deschis", "Măsori blatul\n*înainte să comanzi*", "Uite cum măsori blatul înainte să comanzi priza.", None, None),
     ("QIA", 7, "deschis", "Decupaj:\n*235 × 75 mm*", "Decupajul are două sute treizeci și cinci pe șaptezeci și cinci de milimetri.", "Decupajul are 235 × 75 mm.", "decupaj"),
     ("QIA", 7, "inchis", "Rama:\n*265 × 90 mm*", "Rama de deasupra e mai mare: douăzeci și șase și jumătate pe nouă centimetri.", "Rama de deasupra e mai mare: 26,5 × 9 cm.", None),
     ("QIA", 1, "deschis", "Sub blat:\n*6 cm*", "Sub blat, corpul coboară șase centimetri.", "Sub blat, corpul coboară 6 cm.", "60 mm"),
     ("QIA", 5, "inchis", "Cablu de 1,8 m,\n*șuruburi în pachet*", "Cablul are un metru și optzeci. Iar șuruburile de montaj vin în pachet.", "Cablul are 1,8 m. Iar șuruburile de montaj vin în pachet.", "1,8 m"),
     ("QIA", 3, "deschis", "Montată:\n*Qi + 2 Schuko + 3 USB*", "Gata montată, ai wireless Qi, două prize Schuko și trei porturi USB, sub capac.", "Gata montată, ai wireless Qi, 2 prize Schuko și 3 porturi USB, sub capac.", None)],
 fapte=["decupaj 235 × 75 mm", "cablu 1,8 m", "Qi + 2 Schuko + 3 USB"],
 tags="#prizaincorporabila #atomkit #montaj #bucatariealba #incarcarewireless")
# 13.12 (15:13): planșa ONE s-a schimbat din nou (4 = „touchscreen”, 5 = „majoritatea telefoanelor”, 7 = „2.1A”) → ONE are doar 0 și 3 bune; nu-l folosi până nu are 3 poze bune.
C[29] = dict(p="QI", slug="CeInseamnaQi", hook="avem", titlu="Ce înseamnă Qi pe o priză de blat",
 sc=[("QI", 0, "deschis", "Ce înseamnă\n*Qi?*", "Avem o priză pe care scrie Qi. Ce înseamnă?", None, None),
     ("QI", 6, "deschis", "Qi = încărcare\n*fără fir*", "Qi e standardul de încărcare fără fir. Telefonul compatibil se încarcă pe zona marcată.", None, "Qi"),
     ("QI", 2, "inchis", "Prizele sub capac,\n*zona Qi liberă*", "Capacul glisant acoperă prizele. Zona wireless rămâne liberă.", None, "glisant"),
     ("QI", 3, "deschis", "Tragi capacul:\n*2 Schuko*", "Tragi capacul și apar două prize Schuko. În total, două mii patru sute de wați.", "Tragi capacul și apar 2 prize Schuko. În total, 2400 W.", "2400 W"),
     ("QI", 4, "inchis", "+ USB-C\n*+ 2 USB-A*", "Plus un port USB-C și două porturi USB-A.", "Plus un port USB-C și 2 porturi USB-A.", None),
     ("QI", 5, "deschis", "Fără prelungitor\n*pe masă*", "Totul stă la nivelul blatului. Fără prelungitor pe masă.", None, None)],
 fapte=["standard Qi", "USB-C + 2 USB-A", "la nivelul blatului"],
 tags="#prizaincorporabila #atomkit #incarcarewireless #qi #blatbucatarie")
C[30] = dict(p="W1", slug="PatruAparateDeodata", hook="hai_sa_iti_arat", titlu="Patru aparate, de pe o singură priză", p0=1,
 sc=[("W1", 3, "deschis", "Câte aparate\n*deodată?*", "Hai să-ți arăt câte aparate pui deodată pe priza asta.", None, None),
     ("W1", 1, "deschis", "Unu:\n*priza Schuko*", "Unu. Priza Schuko, pentru fierbătorul de pe blat.", None, "Schuko"),
     ("W1", 3, "inchis", "Doi și trei:\n*2 porturi USB-A*", "Doi și trei. Două porturi USB-A, pentru tabletă și ceasul inteligent.", "Doi și trei. 2 porturi USB-A, pentru tabletă și ceasul inteligent.", "2 × USB-A"),
     ("W1", 4, "deschis", "Patru:\n*telefonul, fără cablu*", "Patru. Telefonul compatibil îl lași pe zona wireless.", None, "wireless"),
     ("W1", 5, "inchis", "Lemn, PAL\n*sau MDF*", "Se prinde cu șuruburi în lemn, PAL sau MDF.", None, None),
     ("W1", 1, "inchis", "16 A,\n*protecție pentru copii*", "Curentul nominal e de șaisprezece amperi. Și are protecție pentru copii.", "Curentul nominal e de 16 A. Și are protecție pentru copii.", "16 A")],
 fapte=["Schuko + 2 USB-A", "wireless", "protecție copii"],
 tags="#prizaincorporabila #atomkit #bucatarie #incarcarewireless #organizare")

C[31] = dict(p="ONOFF", slug="CinciConexiuniInsula", hook="stiai_ca", titlu="Cinci conexiuni pe insula din bucătărie",
 sc=[("ONOFF", 3, "deschis", "Cinci conexiuni\n*într-o ramă?*", "Știai că pe insula din bucătărie încap cinci conexiuni într-o ramă?", None, None),
     ("ONOFF", 1, "deschis", "Unu și doi:\n*prize Schuko*", "Unu și doi. Două prize Schuko, pentru mixer și fierbător.", "Unu și doi. 2 prize Schuko, pentru mixer și fierbător.", "2400 W"),
     ("ONOFF", 2, "inchis", "Trei și patru:\n*2 porturi USB-A*", "Trei și patru. Două porturi USB-A, pentru telefon.", "Trei și patru. 2 porturi USB-A, pentru telefon.", "5 V / 2 A"),
     ("ONOFF", 0, "deschis", "Cinci:\n*un port USB-C*", "Cinci. Un port USB-C. Iar butonul ON OFF întrerupe alimentarea.", "Cinci. Un port USB-C. Iar butonul ON/OFF întrerupe alimentarea.", "ON/OFF"),
     ("ONOFF", 4, "inchis", "Plastic negru,\n*aprox. 600 g*", "Corpul, din plastic, are cam șase sute de grame.", "Corpul, din plastic, are aprox. 600 g.", None),
     ("ONOFF", 7, "deschis", "Doză inclusă,\n*electrician autorizat*", "Doza pentru montaj e în cutie. Pentru legarea la rețea, recomandăm un electrician autorizat.", None, "Doză inclusă")],
 fapte=["2 Schuko + 3 USB", "buton ON/OFF", "doză inclusă"],
 tags="#prizaincorporabila #atomkit #insulabucatarie #bucatarie #amenajare")
C[32] = dict(p="HDMI", slug="OpenSpaceFaraCabluri", hook="vrei", titlu="Open space fără cabluri pe birouri",
 sc=[("HDMI", 2, "deschis", "Open space\n*fără cabluri pe birou?*", "Vrei ca birourile din open space să rămână fără cabluri pe ele?", None, None),
     ("HDMI", 0, "deschis", "Apare doar\n*când ai nevoie*", "Apare lin și se deschide la patruzeci și cinci de grade.", "Apare lin și se deschide la 45 de grade.", "45°"),
     ("HDMI", 5, "inchis", "Curent, USB,\n*LAN și HDMI*", "Fiecare coleg are două prize Schuko, USB, rețea și HDMI.", "Fiecare coleg are 2 prize Schuko, USB, rețea și HDMI.", None),
     ("HDMI", 6, "deschis", "Lemn, MDF\n*sau granit*", "Se fixează cu șuruburi, în blat din lemn, MDF sau granit.", None, "șablon inclus"),
     ("HDMI", 3, "inchis", "Protecție\n*la supratensiune*", "Are protecție la supratensiune și cablu de un metru și optzeci.", "Are protecție la supratensiune și cablu de 1,8 m.", "1,8 m"),
     ("HDMI", 4, "deschis", "Seara,\n*dispare în blat*", "Seara o închizi. Și dispare complet în blat.", None, None)],
 fapte=["HDMI + LAN", "deschidere la 45°", "protecție la supratensiune"],
 tags="#prizaincorporabila #atomkit #openspace #birou #hdmi")

def compact(nr):
    c = C[nr]; data, ora = SLOT[nr]
    cid = f"AK_{data.replace('-', '')}_{ora.replace(':', '')}_AKB{nr:02d}_{c['slug']}"
    scene = []
    for i, (k, poza, fond, ecran, voce, sub, et) in enumerate(c["sc"]):
        assert poza in OK[k], (nr, k, poza)
        s = {"tip": "hook" if i == 0 else "fapt", "poza": poza, "fond": fond, "ecran": ecran, "voce": voce, "pauza": PAUZA}
        if k != c["p"]: s["handle"] = H[k]
        if sub: s["subtitlu"] = sub
        if et: s["eticheta"] = et
        scene.append(s)
    hook = c["sc"][0][4] if not c["sc"][0][5] else c["sc"][0][5]
    cta = CTA_VOCE.replace("AtentAles.ro", "atentales.ro")
    text = f"{hook} 🔌\n" + "\n".join(f"✅ {f}" for f in c["fapte"]) + f"\n{cta}"
    return cid, {
     'motor': 5, 'campanie': 'atomkit_brand', 'id': cid, 'data': data, 'ora': ora, 'handle': H[c['p']], 'poza': c.get('p0', 0),
     'categorie': 'casa-bucatarie-prize', 'categorie_titlu': 'Prize încorporabile',
     'unghi': f"brandul ATOMKIT #{nr}: {c['titlu']}", 'avatar': 'cine își amenajează bucătăria, biroul sau livingul',
     'stare_txt': 'curiozitate, apoi încredere', 'stare': 'curiozitate', 'registru': 'brand_atomkit', 'hook_tip': c['hook'],
     'tinta': 560, 'voce_id': VOCE, 'voce_setari': SET, 'fapte': c['fapte'], 'scene': scene,
     'cta': {'poza': c.get('p0', 0), 'ecran': 'Descoperă gama ATOMKIT\npe *atentales.ro*', 'voce': CTA_VOCE,
             'fapte': c['fapte'], 'buton': 'atentales.ro'},
     'text': text,
     'texte': {'tiktok': f"{hook} 🔌\n" + " · ".join(c["fapte"]) + f"\n{cta}"},
     'hashtaguri': c['tags'], 'text_pin': f"{c['titlu']}. {CTA_VOCE}",
     'titlu': c['titlu'], 'titlu_yt': f"{c['titlu']} | ATOMKIT"[:100],
     'comentariu': ''}


if __name__ == "__main__":
    nrs = [int(x) for x in sys.argv[1:]] or sorted(C)
    for nr in nrs:
        cid, d = compact(nr)
        f = f"{REPO}/scripts/clipuri_compacte/{cid}.py"
        open(f, "w").write(f"# Brandul ATOMKIT #{nr} (generat de scripts/brand_atomkit.py)\nCLIP = {d!r}\n")
        subprocess.run([sys.executable, f"{REPO}/scripts/fac_spec.py", f], check=True)
