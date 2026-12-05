"""Campania ATOMKIT (Mădălin, 05.12): 21 de clipuri, 07–13.12, 09:00 / 14:00 / 19:00.
Scrie fișierele compacte în scripts/clipuri_compacte/ și spec-urile prin fac_spec.py.
Uz: python scripts/campanie_atomkit.py [nr ...]   (fără argumente: toate)
Doar pozele de pe site al căror text corespunde fișei (verificate pe planșe, 05.12).
"""
import json, os, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = {
 "Z": "priza-pop-up-incastrabila-5-in-1-atomkit-one-z-3-prize-usb-a-usb-c-wireless-15-w-negru-mat",
 "ZA": "priza-pop-up-incastrabila-5-in-1-atomkit-one-za-3-prize-usb-a-usb-c-wireless-15-w-alba",
 "ONE": "priza-retractabila-atomkit-one-wireless-15-w-3-prize-2-usb-ip65-neagra",
 "ONEA": "priza-retractabila-atomkit-one-wireless-15-w-3-prize-2-usb-ip65-alba",
 "ONOFF": "priza-incorporabila-in-blat-atomkit-2-prize-schuko-2-usb-a-1-usb-c-buton-on-off-neagra",
 "HDMI": "priza-pop-up-in-mobilier-atomkit-2-prize-schuko-usb-a-usb-c-hdmi-si-retea-neagra",
 "CAPAC3": "priza-incorporabila-in-blat-atomkit-3-prize-usb-a-si-usb-c-18-w-capac-de-protectie-neagra",
 "PD": "priza-incastrabila-atomkit-1-priza-usb-c-pd-20-w-si-usb-a-design-etans-neagra",
 "PDG": "priza-incastrabila-atomkit-1-priza-usb-c-pd-20-w-si-usb-a-design-etans-gri",
 "QI": "priza-incorporabila-in-blat-atomkit-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-capac",
 "QIA": "priza-incastrabila-atomkit-incarcare-wireless-qi-2-prize-schuko-2-usb-a-1-usb-c-alba",
 "ARG": "priza-retractabila-in-mobilier-atomkit-1-priza-schuko-usb-a-usb-c-20-w-wireless-15-w",
 "W1": "priza-incorporabila-atomkit-incarcare-wireless-1-priza-schuko-2-usb-a-neagra",
}
# poze permise (text conform fișei)
OK = {"Z": [0, 4, 6, 7], "ZA": [0, 1, 2, 3, 6], "ONE": [0, 2, 3, 5], "ONEA": [0, 2, 3, 5], "ONOFF": [0, 1, 2, 3, 4, 5, 6],
      "HDMI": [0, 2, 3, 4, 5], "CAPAC3": [0, 2, 3, 4, 5], "PD": [0, 1, 3, 6], "PDG": [0, 1, 3, 6],
      "QI": [0, 1, 2, 3, 5, 7], "QIA": [0, 1, 2, 3, 4, 5, 6, 7], "ARG": [0, 1, 2, 3, 5, 7], "W1": [0, 1, 2, 6]}
DATE = ["2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12", "2026-12-13"]
ORE = ["09:00", "14:00", "19:00"]
CTA_VOCE = "Descoperă gama ATOMKIT pe AtentAles.ro."
VOCE = "NKQBjfoAhInP7Bjx6P7l"  # Bogdan Gamaleț
SET = {"elevenlabs_model": "eleven_multilingual_v2", "stabilitate": 0.45, "stil": 0.35, "viteza": 1.0, "similaritate": 0.8}

PAUZE = {13: 0.503, 18: 0.62, 15: 0.403, 20: 0.653, 19: 0.437, 14: 0.703, 10: 0.487, 21: 0.537, 6: 0.603}  # pauze mai lungi ca să ajungă la 25–30 s fără să accelerăm vocea
# scenă: (cheie_produs, poza, fond, ecran, voce, subtitlu|None, eticheta|None)
C = {}
C[1] = dict(p="Z", slug="OneZAscunsaInBlat", hook="stiai_ca", titlu="O priză ascunsă în blat",
 sc=[("Z", 0, "deschis", "O priză\n*ascunsă în blat?*", "Știai că o priză poate sta complet ascunsă în blat?", None, None),
     ("Z", 7, "inchis", "Apeși.\n*Și urcă.*", "Uite: apeși, și urcă.", None, "Pop-up"),
     ("Z", 6, "deschis", "3 prize\n*până la 2500 W*", "ATOMKIT One Z are trei prize de până la două mii cinci sute de wați,", "ATOMKIT One Z are trei prize de până la 2500 W,", None),
     ("Z", 4, "inchis", "USB-A + USB-C\n*+ wireless 15 W*", "un port USB-A, un port USB-C și încărcare wireless de cincisprezece wați pentru telefoanele compatibile.", "un port USB-A, un port USB-C și încărcare wireless de 15 W pentru telefoanele compatibile.", None),
     ("Z", 7, "deschis", "Termini?\n*Coboară în blat.*", "După ce termini, o apeși la loc și coboară complet în blat.", None, None),
     ("Z", 6, "inchis", "Blat liber,\n*fără prelungitor*", "Blatul rămâne liber, fără prelungitoare și fără cabluri pe suprafața de lucru.", None, None)],
 fapte=["3 prize, 2500 W", "USB-A + USB-C", "wireless 15 W"], tags="#prizaincorporabila #atomkit #bucatarie #amenajarebucatarie #prizapopup #atentales")
C[2] = dict(p="ONOFF", slug="OnOffFaraPrelungitor", hook="vrei_sa", titlu="Fără prelungitor pe birou",
 sc=[("ONOFF", 2, "inchis", "Scapi de\n*prelungitorul de pe birou?*", "Vrei să scapi de prelungitorul de pe birou?", None, None),
     ("ONOFF", 4, "deschis", "Cabluri care atârnă,\n*prize ocupate*", "Problema e simplă: prelungitorul stă pe masă, cablurile atârnă, iar încărcătoarele ocupă prizele.", None, None),
     ("ONOFF", 0, "deschis", "Direct\n*în blat*", "Priza ATOMKIT se montează direct în blat.", None, None),
     ("ONOFF", 1, "inchis", "2 Schuko\n*+ 2 USB-A + 1 USB-C*", "Ai două prize Schuko, două porturi USB-A și un USB-C,", "Ai 2 prize Schuko, 2 porturi USB-A și un USB-C,", None),
     ("ONOFF", 3, "deschis", "Buton\n*ON/OFF*", "plus buton ON OFF, ca să oprești totul dintr-o apăsare. Putere maximă: două mii patru sute de wați.", "plus buton ON/OFF, ca să oprești totul dintr-o apăsare. Putere maximă: 2400 W.", "2400 W"),
     ("ONOFF", 5, "inchis", "Birou curat,\n*totul la îndemână*", "Biroul rămâne curat și totul e la îndemână.", None, None)],
 fapte=["2 Schuko", "2 USB-A + 1 USB-C", "ON/OFF, 2400 W"], tags="#prizaincorporabila #atomkit #birouacasa #organizarebirou #cabluri #atentales")
C[3] = dict(p="ONE", slug="CumAlegiPriza", hook="hai_sa_vedem", titlu="Cum alegi o priză încorporabilă",
 sc=[("ONE", 0, "deschis", "Cum alegi\n*o priză încorporabilă*", "Hai să vedem cum alegi o priză încorporabilă.", None, None),
     ("ONE", 2, "inchis", "1. Prize\n*și putere*", "Unu: câte prize și ce putere. La modelele One ai două mii cinci sute de wați.", "Unu: câte prize și ce putere. La modelele One ai 2500 W.", "1"),
     ("HDMI", 0, "deschis", "2. Porturile\n*USB, wireless, HDMI*", "Doi: porturile. USB-A, USB-C, wireless sau HDMI și rețea.", None, "2"),
     ("ONE", 3, "inchis", "3. Montajul\n*decupaj + grosime*", "Trei: montajul. Verifică decupajul și grosimea blatului.", None, "3"),
     ("ONE", 5, "deschis", "Gaură 125 mm\n*blat 8–60 mm*", "La ATOMKIT One, gaura are o sută douăzeci și cinci de milimetri, pentru blaturi între opt și șaizeci de milimetri.", "La ATOMKIT One, gaura are 125 mm, pentru blaturi între 8 și 60 mm.", None)],
 fapte=["putere", "porturi", "decupaj + blat"], tags="#prizaincorporabila #atomkit #amenajare #bucatarie #sfaturi #atentales")
C[4] = dict(p="ONE", slug="OneWirelessFaraCablu", hook="avem", titlu="Priza care încarcă fără cablu",
 sc=[("ONE", 0, "deschis", "Încarcă telefonul\n*fără cablu*", "Avem o priză care încarcă telefonul fără cablu.", None, None),
     ("ONE", 5, "inchis", "Wireless\n*15 W*", "ATOMKIT One se ridică din blat și are, sus, încărcare wireless de cincisprezece wați pentru telefoanele compatibile.", "ATOMKIT One se ridică din blat și are, sus, încărcare wireless de 15 W pentru telefoanele compatibile.", "telefoane compatibile"),
     ("ONE", 2, "deschis", "Pui telefonul.\n*Se încarcă.*", "Pui telefonul și se încarcă.", None, None),
     ("ONE", 3, "inchis", "3 prize · 2500 W\n*2 USB · 18 W*", "Pe laterale ai trei prize de două mii cinci sute de wați și două porturi USB de optsprezece wați.", "Pe laterale ai 3 prize de 2500 W și 2 porturi USB de 18 W.", None),
     ("ONE", 0, "deschis", "Protecție la suprasarcină\n*și pentru copii*", "Are protecție la suprasarcină și protecție pentru copii. Când nu-ți trebuie, coboară în blat.", None, None)],
 fapte=["wireless 15 W", "3 prize, 2500 W", "2 USB, 18 W"], tags="#prizaincorporabila #atomkit #incarcarewireless #bucatarie #atentales")
C[5] = dict(p="HDMI", slug="HdmiSalaSedinte", hook="uite_cum", titlu="Sala de ședințe fără cabluri",
 sc=[("HDMI", 4, "inchis", "Ședință fără\n*cabluri pe masă*", "Uite cum arată o sală de ședințe fără cabluri pe masă.", None, None),
     ("HDMI", 2, "deschis", "Ascunsă\n*în blat*", "Priza pop-up ATOMKIT se montează în blat și ascunde tot ce îți trebuie la o prezentare:", None, None),
     ("HDMI", 0, "deschis", "2 Schuko · USB-A · USB-C\n*HDMI · rețea*", "două prize Schuko, USB-A, USB-C, port HDMI și port de rețea.", "2 prize Schuko, USB-A, USB-C, port HDMI și port de rețea.", None),
     ("HDMI", 3, "inchis", "Proiector și internet\n*direct din masă*", "Conectezi laptopul la proiector și la internet direct din masă.", None, None),
     ("HDMI", 5, "deschis", "Protecție la supratensiune\n*și capac*", "Are protecție la supratensiune și capac. Se montează în lemn, MDF sau granit.", None, "lemn · MDF · granit")],
 fapte=["HDMI + rețea", "2 Schuko", "USB-A + USB-C"], tags="#prizaincorporabila #atomkit #birou #salasedinte #hdmi #atentales")
C[6] = dict(p="CAPAC3", slug="CapacTreiPrize", hook="stiai_ca", titlu="Priza din blat cu capac",
 sc=[("CAPAC3", 5, "deschis", "Priza din blat\n*poate avea capac?*", "Știai că priza din blat poate avea capac?", None, None),
     ("CAPAC3", 3, "inchis", "Firimituri\n*și praf, peste tot*", "Când gătești, firimiturile și praful ajung peste tot.", None, None),
     ("CAPAC3", 0, "deschis", "Capac de protecție\n*+ protecție copii*", "Priza ATOMKIT cu trei prize are capac de protecție și protecție pentru copii.", None, None),
     ("CAPAC3", 2, "inchis", "3 prize\n*+ USB-A + USB-C*", "Ridici capacul și ai trei prize standard, plus un port USB-A și unul USB-C, de optsprezece wați.", "Ridici capacul și ai 3 prize standard, plus un port USB-A și unul USB-C, de 18 W.", None),
     ("CAPAC3", 5, "deschis", "Închizi capacul.\n*Blat curat.*", "Închizi capacul și suprafața rămâne curată.", None, None)],
 fapte=["cu capac", "3 prize", "USB-A + USB-C, 18 W"], tags="#prizaincorporabila #atomkit #bucatarie #curatenie #amenajare #atentales")
C[7] = dict(p="PD", slug="PdNoptieraBirou", hook="vrei", titlu="O priză discretă pentru noptieră",
 sc=[("PD", 0, "deschis", "O priză discretă\n*pentru noptieră?*", "Vrei o priză discretă pentru noptieră sau birou?", None, None),
     ("PD", 1, "inchis", "Nu-ți trebuie\n*mereu trei prize*", "Nu ai nevoie mereu de trei prize.", None, None),
     ("PD", 3, "deschis", "USB-C PD 20 W\n*+ USB-A*", "Priza încastrabilă ATOMKIT are o priză cu împământare, un port USB-C PD de douăzeci de wați și un port USB-A.", "Priza încastrabilă ATOMKIT are o priză cu împământare, un port USB-C PD de 20 W și un port USB-A.", None),
     ("PDG", 0, "inchis", "Clapetă\n*+ inel de etanșare*", "Clapeta și inelul de etanșare protejează contactele, iar panoul e din aliaj de aluminiu.", None, None),
     ("PD", 6, "deschis", "Gri\n*sau negru*", "Se montează direct în mobilier, cu șuruburi. O găsești în gri sau în negru.", None, None)],
 fapte=["1 priză", "USB-C PD 20 W + USB-A", "gri / negru"], tags="#prizaincorporabila #atomkit #dormitor #birouacasa #usbc #atentales")
C[8] = dict(p="ONE", slug="CeInseamnaIP65", hook="hai_sa_vedem", titlu="Ce înseamnă IP65 pe o priză",
 sc=[("ONE", 0, "deschis", "Ce înseamnă\n*IP65?*", "Hai să vedem ce înseamnă IP65 pe o priză.", "Hai să vedem ce înseamnă IP65 pe o priză.", None),
     ("ONE", 2, "inchis", "6 = praf\n*5 = jeturi de apă*", "Prima cifră, șase, se referă la praf. A doua, cinci, la jeturile de apă.", "Prima cifră, 6, se referă la praf. A doua, 5, la jeturile de apă.", None),
     ("ONE", 3, "deschis", "Nu o scufunzi.\n*Nu e pentru afară.*", "Nu înseamnă că o poți scufunda sau folosi afară.", None, None),
     ("ONE", 5, "inchis", "IP65 declarat\n*pentru interior*", "ATOMKIT One are clasa de protecție declarată IP65 și e făcută pentru interior: bucătărie, insulă sau birou.", None, None),
     ("ONE", 0, "deschis", "3 prize · 2 USB\n*wireless 15 W*", "Are trei prize, două porturi USB și wireless de cincisprezece wați.", "Are 3 prize, 2 porturi USB și wireless de 15 W.", None)],
 fapte=["IP65 declarat", "3 prize, 2 USB", "wireless 15 W"], tags="#prizaincorporabila #atomkit #ip65 #bucatarie #sfaturi #atentales")
C[9] = dict(p="ZA", slug="OneZAAlba", hook="avem", titlu="Priza pentru blatul alb",
 sc=[("ZA", 0, "deschis", "Pentru\n*blatul alb*", "Avem o priză care se potrivește cu blatul alb.", None, None),
     ("ZA", 2, "deschis", "One ZA:\n*pop-up 5 în 1*", "ATOMKIT One ZA e varianta albă a prizei pop-up cinci în unu:", "ATOMKIT One ZA e varianta albă a prizei pop-up 5 în 1:", None),
     ("ZA", 3, "inchis", "3 prize · 2500 W\n*USB-A + USB-C*", "trei prize de până la două mii cinci sute de wați, USB-A, USB-C", "3 prize de până la 2500 W, USB-A, USB-C", None),
     ("ZA", 6, "deschis", "Wireless 15 W\n*+ termosiguranță*", "și încărcare wireless de cincisprezece wați. Are protecție la suprasarcină și termosiguranță.", "și încărcare wireless de 15 W. Are protecție la suprasarcină și termosiguranță.", None),
     ("ZA", 1, "inchis", "Gaură\n*de 120 mm*", "Se montează într-o gaură de o sută douăzeci de milimetri.", "Se montează într-o gaură de 120 mm.", None),
     ("Z", 0, "deschis", "Blat închis?\n*One Z, negru mat*", "Pentru un blat închis la culoare, există One Z, în negru mat.", None, None)],
 fapte=["albă", "3 prize, 2500 W", "wireless 15 W"], tags="#prizaincorporabila #atomkit #bucatariealba #prizapopup #amenajare #atentales")
C[10] = dict(p="QI", slug="QiCapacGlisant", hook="uite_cum", titlu="Încarci telefonul direct pe blat",
 sc=[("QI", 0, "deschis", "Încarci telefonul\n*direct pe blat*", "Uite cum încarci telefonul direct pe blat.", None, None),
     ("QI", 2, "inchis", "Wireless\n*standard Qi*", "Priza ATOMKIT are încărcare wireless standard Qi: pui telefonul compatibil pe ea și se încarcă.", None, "telefoane compatibile"),
     ("QI", 3, "deschis", "Tragi\n*capacul glisant*", "Tragi capacul glisant și apar două prize Schuko, două porturi USB-A și unul USB-C.", "Tragi capacul glisant și apar 2 prize Schuko, 2 porturi USB-A și unul USB-C.", None),
     ("QI", 1, "inchis", "Putere totală\n*2400 W*", "Putere totală: două mii patru sute de wați.", "Putere totală: 2400 W.", None),
     ("QI", 5, "deschis", "Capacul închis.\n*Blat ordonat.*", "Închizi capacul și blatul arată ordonat.", None, None)],
 fapte=["wireless Qi", "capac glisant", "2 Schuko + 3 USB"], tags="#prizaincorporabila #atomkit #incarcarewireless #bucatarie #organizare #atentales")
C[11] = dict(p="ARG", slug="ArgintieMobilier", hook="stiai_ca", titlu="Priza la nivelul mesei",
 sc=[("ARG", 0, "deschis", "La nivelul mesei,\n*aproape invizibilă*", "Știai că o priză poate sta la nivelul mesei, aproape invizibilă?", None, None),
     ("ARG", 2, "inchis", "Panou argintiu\n*din aluminiu*", "Priza retractabilă ATOMKIT pentru mobilier are panou argintiu din aliaj de aluminiu.", None, None),
     ("ARG", 5, "deschis", "Wireless\n*15 W*", "Pe el încarci wireless, cu cincisprezece wați.", "Pe el încarci wireless, cu 15 W.", None),
     ("ARG", 7, "inchis", "1 Schuko\n*+ USB-A + USB-C PD 20 W*", "Dedesubt ai o priză Schuko, un port USB-A și unul USB-C PD de douăzeci de wați.", "Dedesubt ai o priză Schuko, un port USB-A și unul USB-C PD de 20 W.", None),
     ("ARG", 3, "deschis", "Decupaj\n*225 × 106 mm*", "Pentru montaj ai nevoie de un decupaj de două sute douăzeci și cinci pe o sută șase milimetri.", "Pentru montaj ai nevoie de un decupaj de 225 × 106 mm.", None)],
 fapte=["wireless 15 W", "USB-C PD 20 W", "aluminiu"], tags="#prizaincorporabila #atomkit #mobilier #birou #incarcarewireless #atentales")
C[12] = dict(p="ONE", slug="GreseliMontaj", hook="hai_sa_vedem", titlu="3 greșeli la montajul prizei în blat",
 sc=[("ONE", 0, "deschis", "3 greșeli\n*la montaj*", "Hai să vedem trei greșeli la montajul unei prize în blat.", None, None),
     ("HDMI", 2, "inchis", "1. Gaura\n*tăiată după ochi*", "Unu: tai gaura după ochi. Verifică decupajul din fișa produsului; unele modele vin cu șablon.", None, "1"),
     ("ONE", 3, "deschis", "2. Grosimea\n*blatului*", "Doi: uiți grosimea blatului. La ATOMKIT One, blatul trebuie să aibă între opt și șaizeci de milimetri.", "Doi: uiți grosimea blatului. La ATOMKIT One, blatul trebuie să aibă între 8 și 60 mm.", "2"),
     ("ONE", 2, "inchis", "3. Conexiunea\n*o face electricianul*", "Trei: conectezi singur la rețea. Pentru asta, cheamă un electrician autorizat.", None, "3")],
 fapte=["decupaj corect", "blat 8–60 mm", "electrician autorizat"], tags="#prizaincorporabila #atomkit #montaj #amenajare #sfaturi #atentales")
C[13] = dict(p="W1", slug="WirelessCompacta", hook="vrei", titlu="Wireless pe blat, într-o priză compactă",
 sc=[("W1", 0, "deschis", "Wireless pe blat,\n*într-o priză compactă*", "Vrei încărcare wireless pe blat, într-o priză compactă?", None, None),
     ("W1", 1, "inchis", "1 Schuko\n*+ 2 USB-A + wireless*", "Priza încorporabilă ATOMKIT are o priză Schuko, două porturi USB-A și încărcare wireless pentru telefoanele compatibile.", "Priza încorporabilă ATOMKIT are o priză Schuko, 2 porturi USB-A și încărcare wireless pentru telefoanele compatibile.", None),
     ("W1", 2, "deschis", "Protecție\n*pentru copii*", "Are protecție pentru copii și se montează în mobilier, cu șuruburi.", None, None),
     ("W1", 6, "inchis", "Lângă cafetieră\n*sau pe noptieră*", "E potrivită lângă cafetieră sau pe noptieră, acolo unde îți lași mereu telefonul.", None, None)],
 fapte=["wireless", "1 Schuko", "2 USB-A"], tags="#prizaincorporabila #atomkit #incarcarewireless #noptiera #bucatarie #atentales")
C[14] = dict(p="Z", slug="CumAlegiModelul", hook="uite_cum", titlu="Cum alegi între modelele ATOMKIT",
 sc=[("Z", 0, "deschis", "Cum alegi\n*modelul ATOMKIT*", "Uite cum alegi între modelele ATOMKIT.", None, None),
     ("Z", 7, "inchis", "Să dispară?\n*Retractabilă.*", "Vrei să dispară complet? Alegi o priză retractabilă, care urcă din blat.", None, None),
     ("QIA", 7, "deschis", "La nivelul blatului?\n*Cu capac.*", "Vrei să rămână la nivelul blatului? Alegi una cu capac.", None, None),
     ("HDMI", 4, "inchis", "Sală de ședințe?\n*HDMI + rețea.*", "Ai o sală de ședințe? Alegi modelul cu HDMI și rețea.", None, None),
     ("PD", 0, "deschis", "Pe noptieră?\n*Încastrabila mică.*", "Ai nevoie de puțin, pe o noptieră? O priză încastrabilă cu USB-C e suficientă.", None, None)],
 fapte=["retractabilă", "cu capac", "HDMI + rețea"], tags="#prizaincorporabila #atomkit #amenajare #birou #bucatarie #atentales")
C[15] = dict(p="Z", slug="OneZInainteDupa", hook="stiai_ca", titlu="Blatul fără prelungitor",
 sc=[("Z", 6, "deschis", "Blat fără prelungitor,\n*mult mai aerisit*", "Știai că un blat fără prelungitor arată mult mai aerisit?", None, None),
     ("ONOFF", 4, "inchis", "Înainte:\n*cabluri peste tot*", "Înainte: prelungitor, încărcătoare și cabluri.", None, "ÎNAINTE"),
     ("Z", 7, "deschis", "După:\n*o singură priză*", "După: o singură priză care urcă din blat când ai nevoie.", None, "DUPĂ"),
     ("Z", 4, "inchis", "3 prize · USB-A + USB-C\n*wireless 15 W*", "ATOMKIT One Z are trei prize, USB-A, USB-C și wireless de cincisprezece wați, și coboară complet după ce termini.", "ATOMKIT One Z are 3 prize, USB-A, USB-C și wireless de 15 W, și coboară complet după ce termini.", None),
     ("Z", 0, "deschis", "Mai mult loc\n*pentru gătit*", "Mai mult loc pentru gătit și mai puține cabluri.", None, None)],
 fapte=["3 prize", "USB-A + USB-C", "wireless 15 W"], tags="#prizaincorporabila #atomkit #bucatarie #inaintesidupa #organizare #atentales")
C[16] = dict(p="ONEA", slug="OneDisparelnBlat", hook="hai_sa_iti_arat", titlu="Cum dispare o priză în blat",
 sc=[("ONEA", 0, "deschis", "Cum dispare\n*o priză în blat*", "Hai să-ți arăt cum dispare o priză în blat.", None, None),
     ("ONEA", 3, "inchis", "Când ai nevoie,\n*se ridică*", "Când ai nevoie, priza se ridică.", None, None),
     ("ONEA", 2, "deschis", "3 prize · 2500 W\n*2 USB · 18 W*", "ATOMKIT One are trei prize de două mii cinci sute de wați, două porturi USB de optsprezece wați", "ATOMKIT One are 3 prize de 2500 W, 2 porturi USB de 18 W", None),
     ("ONEA", 5, "inchis", "Wireless\n*15 W*", "și încărcare wireless de cincisprezece wați.", "și încărcare wireless de 15 W.", None),
     ("ONEA", 0, "deschis", "Gaură 125 mm\n*blat 8–60 mm*", "Se montează într-o gaură de o sută douăzeci și cinci de milimetri, în blaturi de opt până la șaizeci de milimetri. După ce termini, coboară la loc.", "Se montează într-o gaură de 125 mm, în blaturi de 8 până la 60 mm. După ce termini, coboară la loc.", None)],
 fapte=["3 prize, 2500 W", "2 USB, 18 W", "wireless 15 W"], tags="#prizaincorporabila #atomkit #bucatarie #prizaretractabila #amenajare #atentales")
C[17] = dict(p="QIA", slug="QiAlbaPanou", hook="hai_sa_iti_arat", titlu="Ce se ascunde sub panoul alb",
 sc=[("QIA", 4, "deschis", "Ce se ascunde\n*sub panoul alb?*", "Hai să-ți arăt ce se ascunde sub panoul ăsta alb.", None, None),
     ("QIA", 1, "inchis", "Deasupra:\n*wireless Qi*", "Deasupra încarci telefonul wireless, pe standard Qi.", None, "telefoane compatibile"),
     ("QIA", 7, "deschis", "Dedesubt:\n*2 Schuko + 3 USB*", "Dedesubt ai două prize Schuko, două porturi USB-A și unul USB-C.", "Dedesubt ai 2 prize Schuko, 2 porturi USB-A și unul USB-C.", None),
     ("QIA", 3, "inchis", "Pentru blaturi\n*deschise la culoare*", "Priza ATOMKIT se potrivește pe blaturi deschise la culoare", None, None),
     ("QIA", 6, "deschis", "Decupaj\n*235 × 75 mm*", "și are nevoie de un decupaj de două sute treizeci și cinci pe șaptezeci și cinci de milimetri. În pachet primești și șuruburile de montaj.", "și are nevoie de un decupaj de 235 × 75 mm. În pachet primești și șuruburile de montaj.", None)],
 fapte=["wireless Qi", "2 Schuko + 3 USB", "albă"], tags="#prizaincorporabila #atomkit #incarcarewireless #birou #bucatarie #atentales")
C[18] = dict(p="HDMI", slug="HdmiLaptopProiector", hook="hai_sa_iti_arat", titlu="Laptopul la proiector, fără prelungitor",
 sc=[("HDMI", 3, "deschis", "Laptopul conectat,\n*fără prelungitor*", "Hai să-ți arăt cum conectezi laptopul fără niciun prelungitor pe masă.", None, None),
     ("HDMI", 2, "inchis", "Priza iese\n*din blat*", "Priza pop-up ATOMKIT iese din blat.", None, None),
     ("HDMI", 4, "deschis", "HDMI → proiector\n*rețea → internet*", "Cablul HDMI merge la proiector, cablul de rețea la internet, iar laptopul în una dintre cele două prize Schuko.", None, None),
     ("HDMI", 0, "inchis", "Telefonul\n*pe USB-A sau USB-C*", "Telefonul se încarcă pe USB-A sau USB-C.", None, None),
     ("HDMI", 2, "deschis", "Gata?\n*Masa rămâne liberă.*", "La final, priza se ascunde la loc și masa rămâne liberă.", None, None)],
 fapte=["HDMI + rețea", "2 Schuko", "USB-A + USB-C"], tags="#prizaincorporabila #atomkit #salasedinte #hdmi #birou #atentales")
C[19] = dict(p="PD", slug="UsbAsauUsbC", hook="hai_sa_vedem", titlu="USB-A sau USB-C pe o priză?",
 sc=[("PD", 3, "deschis", "USB-A\n*sau USB-C?*", "Hai să vedem care e diferența dintre USB-A și USB-C pe o priză.", None, None),
     ("ONOFF", 1, "inchis", "USB-A:\n*portul clasic*", "USB-A e portul dreptunghiular, clasic.", None, None),
     ("PD", 0, "deschis", "USB-C:\n*intră în orice sens*", "USB-C e mai mic, ovalizat, și intră în orice sens.", None, None),
     ("PDG", 3, "inchis", "USB-C PD\n*20 W*", "Unele prize ATOMKIT au USB-C PD de douăzeci de wați, ca modelul încastrabil cu o singură priză.", "Unele prize ATOMKIT au USB-C PD de 20 W, ca modelul încastrabil cu o singură priză.", None),
     ("PD", 6, "deschis", "Verifică\n*porturile și puterea*", "Înainte să alegi, verifică în fișă ce porturi și ce putere ai.", None, None)],
 fapte=["USB-A", "USB-C", "USB-C PD 20 W"], tags="#prizaincorporabila #atomkit #usbc #sfaturi #birou #atentales")
C[20] = dict(p="HDMI", slug="CeGasestiInCutie", hook="hai_sa_vedem", titlu="Ce găsești în cutia unei prize ATOMKIT",
 sc=[("HDMI", 0, "deschis", "Ce găsești\n*în cutie?*", "Hai să vedem ce găsești în cutia unei prize ATOMKIT.", None, None),
     ("HDMI", 5, "inchis", "Priza cu HDMI:\n*șablon + instrucțiuni*", "La priza pop-up cu HDMI primești un șablon pentru decupare și instrucțiunile de montaj.", None, None),
     ("ONEA", 0, "deschis", "ATOMKIT One albă:\n*inel de prindere*", "La ATOMKIT One albă primești inelul de prindere.", None, None),
     ("QIA", 0, "inchis", "Priza albă cu Qi:\n*șuruburi de montaj*", "La priza încastrabilă albă cu wireless Qi primești șuruburile de montaj.", None, None),
     ("QIA", 6, "deschis", "Verifică\n*ce conține pachetul*", "Verifică în fișă ce conține pachetul înainte să comanzi.", None, None)],
 fapte=["șablon", "inel de prindere", "șuruburi"], tags="#prizaincorporabila #atomkit #montaj #unboxing #sfaturi #atentales")
C[21] = dict(p="Z", slug="DinCeSuntFacute", hook="hai_sa_vedem", titlu="Din ce sunt făcute prizele ATOMKIT",
 sc=[("Z", 0, "deschis", "Din ce\n*sunt făcute?*", "Hai să vedem din ce sunt făcute prizele ATOMKIT.", None, None),
     ("ZA", 0, "inchis", "One Z și One ZA:\n*aluminiu + ABS*", "One Z și One ZA au corpul din aluminiu și ABS.", None, None),
     ("PDG", 0, "deschis", "Aliaj de aluminiu\n*+ PC ignifug*", "Încastrabilele cu USB-C PD au panou din aliaj de aluminiu și doză din policarbonat ignifug.", None, None),
     ("HDMI", 0, "inchis", "Priza cu HDMI:\n*aluminiu + plastic*", "Priza cu HDMI e din aluminiu, cu partea de jos din plastic.", None, None),
     ("Z", 6, "deschis", "Contează\n*și la aspect*", "Materialul contează la aspect și la cum se potrivește cu blatul tău.", None, None)],
 fapte=["aluminiu + ABS", "aliaj de aluminiu", "PC ignifug"], tags="#prizaincorporabila #atomkit #materiale #designinterior #amenajare #atentales")


def compact(nr):
    c = C[nr]; zi, slot = divmod(nr - 1, 3)
    data, ora = DATE[zi], ORE[slot]
    cid = f"AA_{data.replace('-', '')}_{ora.replace(':', '')}_ATK{nr:02d}_{c['slug']}"
    for (k, poza, *_r) in c["sc"]:
        assert poza in OK[k], (nr, k, poza)
    scene = []
    for i, (k, poza, fond, ecran, voce, sub, et) in enumerate(c["sc"]):
        s = {"tip": "hook" if i == 0 else "fapt", "poza": poza, "fond": fond, "ecran": ecran, "voce": voce, "pauza": PAUZE.get(nr, 0.12)}
        if k != c["p"]: s["handle"] = H[k]
        if sub: s["subtitlu"] = sub
        if et: s["eticheta"] = et
        scene.append(s)
    corp_voce = " ".join(x[4] for x in c["sc"])
    hook = c["sc"][0][4]
    text = f"{hook} 🔌\n" + "\n".join(f"✅ {f}" for f in c["fapte"]) + f"\n{CTA_VOCE.replace('AtentAles.ro', 'atentales.ro')} https://atentales.ro/collections/casa-bucatarie-prize"
    return cid, {
     'motor': 5, 'campanie': 'atomkit', 'id': cid, 'data': data, 'ora': ora, 'handle': H[c['p']], 'poza': 0,
     'categorie': 'casa-bucatarie-prize', 'categorie_titlu': 'Prize încorporabile',
     'unghi': f"campania ATOMKIT #{nr}: {c['titlu']}", 'avatar': 'cine își amenajează bucătăria sau biroul',
     'stare_txt': 'curiozitate, apoi încredere', 'stare': 'curiozitate', 'registru': 'campanie_atomkit', 'hook_tip': c['hook'],
     'tinta': 560, 'voce_id': VOCE, 'voce_setari': SET, 'fapte': c['fapte'], 'scene': scene,
     'cta': {'poza': 0, 'ecran': 'Descoperă gama ATOMKIT\npe *atentales.ro*', 'voce': CTA_VOCE,
             'fapte': c['fapte'], 'buton': 'atentales.ro'},
     'text': text,
     'texte': {'tiktok': f"{hook} 🔌 {CTA_VOCE.replace('AtentAles.ro', 'atentales.ro')}",
               'youtube': f"{c['titlu']}. {corp_voce} {CTA_VOCE.replace('AtentAles.ro', 'atentales.ro')}"},
     'hashtaguri': c['tags'], 'text_pin': f"{c['titlu']}. {CTA_VOCE}",
     'titlu': c['titlu'], 'titlu_yt': f"{c['titlu']} | ATOMKIT"[:100],
     'comentariu': 'Ai întrebări despre montaj sau despre model? Scrie-ne aici. 🔌'}


if __name__ == "__main__":
    nrs = [int(x) for x in sys.argv[1:]] or sorted(C)
    for nr in nrs:
        cid, d = compact(nr)
        f = f"{REPO}/scripts/clipuri_compacte/{cid}.py"
        open(f, "w").write(f"# Campania ATOMKIT #{nr} (generat de scripts/campanie_atomkit.py)\nCLIP = {d!r}\n")
        subprocess.run([sys.executable, f"{REPO}/scripts/fac_spec.py", f], check=True)
