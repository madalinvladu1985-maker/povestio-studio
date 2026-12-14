"""Versiunea scurtă DOAR pentru TikTok (Mădălin, 11.12: „da” — test 7 zile, pe Atent Ales și pe ATOMKIT).
De ce: pe TikTok timpul mediu privit e 1–3 s din 25–31 s și aproape nimeni nu vede clipul până la capăt,
așa că TikTok nu-l duce mai departe de grupul de test (ATOMKIT ~700, Atent Ales ~80).
Formatul _TT: 12–18 s · primul cadru = un cadru Pexels în MIȘCARE (cu titlul hook-ului din prima secundă) ·
3 scene cu pozele de pe site (aceleași poze verificate ca în clipul de bază) · CTA doar scris, FĂRĂ voce ·
textul TikTok = o întrebare scurtă, fără „Alege…”. Instagram/Facebook/YouTube/Threads/Pinterest păstrează clipul de bază.
Uz: python scripts/tiktok_scurt.py <id_clip_baza> [...]   → scripts/clipuri_compacte/<id>_TT.py + clipuri/<data>/<id>_TT.json
Programare: postarea TikTok existentă a clipului de bază primește (updateScheduledPost) media = MP4-ul _TT (?v=) și textul _TT.
"""
import json, os, subprocess, sys
from pathlib import Path
REPO = Path(__file__).resolve().parent.parent

# baza → (cadru Pexels pentru hook, scene, CTA). Scene: (url_poză, ecran, voce, subtitlu|None, eticheta|None)
TT = {}
TT["AK_20261211_0830_AKB18_PrizaAlbaBirouAlb"] = dict(
 hook=dict(pexels=6804656, x=0.5, start=2, ecran="Câte cabluri\n*ai sub birou?*", voce="Câte cabluri ai sub birou?", eticheta="BIROU"),
 sc=[(0, "O priză albă,\n*în blat*", "Uite o priză albă, încastrată direct în blat.", None, "ALBĂ"),
     (2, "Telefonul,\n*wireless*", "Telefonul compatibil se încarcă pe zona Qi.", None, "Qi"),
     (3, "2 Schuko\n*+ 3 USB*", "Sub capac: două prize Schuko și trei porturi USB.", "Sub capac: 2 prize Schuko și 3 porturi USB.", "SUB CAPAC")],
 cta_sus="Priză încastrabilă albă", tiktok="Câte cabluri ai tu sub birou? 🔌", hook_tip="numara_cu_mine")
TT["AA_20261211_0900_ATK13_WirelessCompacta"] = dict(
 hook=dict(pexels=10567193, x=0.45, start=0.5, ecran="Încărcătorul,\n*după tine?*", voce="Încă tragi cablul încărcătorului după tine?", eticheta="ACASĂ"),
 # 11.12: pozele de pe site s-au schimbat (rem10-v3-*); doar OK[W1] = 1, 3, 4, 5 (0, 2, 6 = „15W”/„5 V / 2,1 A”, 7 = cote — nu sunt în fișă)
 sc=[("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/rem10-v3-priza-noptiera-telefon.webp?v=1796583176", "Wireless,\n*în mobilier*", "Uite o priză care intră în mobilier. Cu încărcare wireless.", None, "WIRELESS"),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/rem10-v3-priza-vedere-sus-studio.webp?v=1796583176", "1 Schuko\n*+ 2 USB-A*", "Plus o priză Schuko și două porturi USB-A.", "Plus o priză Schuko și 2 porturi USB-A.", None),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/rem10-v3-priza-bucatarie.webp?v=1796583176", "Noptieră, birou\n*sau blat*", "Pe noptieră, pe birou sau în blatul din bucătărie.", None, None)],
 cta_sus="Priză încorporabilă cu wireless", poza=1, tiktok="Unde stă încărcătorul tău acum? 🔌", hook_tip="ce_nu_vezi")
TT["AA_20261211_1400_PerieRotativaDeCe"] = dict(
 hook=dict(pexels=6813255, x=0.5, start=1, ecran="Ghicește\n*ce e în cutie*", voce="Ghicește ce se rotește singur în cutia asta.", eticheta="CADOU DE CRĂCIUN"),
 sc=[(0, "Peria rotativă\n*4 în 1*", "O perie rotativă cu aer cald.", None, None),
     (1, "Usuci și coafezi\n*deodată*", "Usuci și coafezi deodată. Se rotește în ambele direcții.", None, None),
     (2, "4 accesorii,\n*cutie de cadou*", "Are patru accesorii. Și vine în cutie de prezentare.", "Are 4 accesorii. Și vine în cutie de prezentare.", None)],
 cta_sus="Perie rotativă 4 în 1", tiktok="Ai ghicit ce era în cutie? 🎄", hook_tip="ghiceste")
TT["AK_20261211_1430_AKB19_CeScrieLaUsb"] = dict(
 hook=dict(pexels=3255274, x=0.5, start=1, ecran="Câte telefoane\n*la o ședință?*", voce="Câte telefoane se încarcă la o ședință?", eticheta="ȘEDINȚĂ"),
 sc=[(3, "Priza,\n*direct în masă*", "Uite o priză încastrată direct în masă.", None, None),
     (1, "2 USB-A\n*+ 1 USB-C*", "Are două porturi USB-A și unul USB-C.", "Are 2 porturi USB-A și unul USB-C.", "5 V / 2 A"),
     (2, "+ 2 Schuko,\n*2400 W*", "Plus două prize Schuko, pentru laptopuri.", "Plus 2 prize Schuko, pentru laptopuri.", None)],
 cta_sus="Priză de blat cu USB-C", tiktok="Câte telefoane se încarcă la ședințele voastre? 🔌", hook_tip="numara_cu_mine")
TT["AA_20261211_1900_PlacaPatruCoafuri"] = dict(
 hook=dict(pexels=5745613, x=0.5, start=1, ecran="Câte coafuri\n*într-un cadou?*", voce="Câte coafuri încap într-un singur cadou?", eticheta="CADOU DE CRĂCIUN"),
 sc=[(0, "Drept, bucle,\n*creponat, retro*", "Patru. Drept, bucle, creponat și valuri retro.", None, None),
     (2, "Treci de la una\n*la alta*", "Treci de la una la alta cu mecanismul de conversie.", None, None),
     (3, "12 trepte,\n*120–230 °C*", "Și alegi temperatura pe ecran, din douăsprezece trepte.", "Și alegi temperatura pe ecran, din 12 trepte.", None)],
 cta_sus="Placă și ondulator 4 în 1", tiktok="Tu ce coafură ai alege prima? 🎄", hook_tip="numara_cu_mine")

TT["AK_20261211_2030_AKB20_BlatulLiberDupaGatit"] = dict(
 hook=dict(pexels=3444432, x=0.55, start=1, ecran="Blatul e liber.\n*Unde sunt prizele?*", voce="Blatul e liber. Unde sunt prizele?", eticheta="BUCĂTĂRIE"),
 sc=[(1, "Coborâte\n*în blat*", "Stau coborâte în blat, până ai nevoie de ele.", None, "POP-UP"),
     (2, "Trei prize,\n*2500 W*", "O ridici și ai trei prize.", "O ridici și ai 3 prize.", None),
     (4, "Sus,\n*wireless 15 W*", "Iar sus, telefonul compatibil se încarcă wireless.", None, None)],
 cta_sus="Priză pop-up ATOMKIT One ZA", tiktok="Tu unde ai ascunde prizele din bucătărie? 🔌", hook_tip="ce_nu_vezi")

# 12.12 (rularea 05:13 din 11.12)
TT["AK_20261212_0830_AKB21_TreiIncaperiOPriza"] = dict(
 hook=dict(pexels=3444433, x=0.55, start=1, ecran="Unde pui priza\n*la chiuvetă?*", voce="Unde pui priza lângă chiuvetă?", eticheta="BUCĂTĂRIE"),
 sc=[(2, "În blat,\n*lângă blender*", "În blat. Blenderul are priza lui, telefonul se încarcă wireless.", None, "Qi"),
     (1, "Același model,\n*pe birou*", "Același model merge și pe birou.", None, None),
     (4, "Capacul se trage\n*peste prize*", "Apoi tragi capacul. Rămâne o bandă neagră, la nivelul blatului.", None, "CAPAC")],
 cta_sus="Priză încorporabilă cu wireless Qi", tiktok="Tu unde ai pune priza în bucătărie? 🔌", hook_tip="ghiceste")
TT["AA_20261212_0900_ATK16_OneDisparelnBlat"] = dict(
 hook=dict(pexels=3773488, x=0.3, start=0, ecran="Vezi priza\n*de pe insulă?*", voce="Vezi priza de pe insula asta? Nici noi.", eticheta="BUCĂTĂRIE"),
 # 11.12: pozele ONE albă de pe site arată „6 în 1”, touchscreen, USB-C, 115/250W și „mai modern-mai frumos” (≠ fișă) → doar pozele 0 și 5
 sc=[("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/res_da76c84e99e41a0e858e19c1ebc0fb39.jpg?v=1795130219", "Iese din blat\n*când ai nevoie*", "Iese din blat doar când ai nevoie de ea.", None, "RETRACTABILĂ"),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/res_0e3f3a300adc16d5578defdd2535bc8d.jpg?v=1795130220", "Wireless\n*15 W*", "Sus, telefonul se încarcă wireless.", None, None),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/res_da76c84e99e41a0e858e19c1ebc0fb39.jpg?v=1795130219", "3 prize\n*+ 2 USB*", "Are trei prize și două porturi USB. Apoi coboară la loc.", "Are 3 prize și 2 porturi USB. Apoi coboară la loc.", None)],
 cta_sus="Priză retractabilă ATOMKIT One", tiktok="Ai văzut priza din primul cadru? 🔌", hook_tip="ce_nu_vezi")
TT["AA_20261212_1400_PlacaCeNuVeziInPoza"] = dict(
 hook=dict(pexels=3402213, x=0.5, start=1, ecran="Numără ce e\n*în cadoul ei*", voce="Numără cu mine ce e în cadoul ei.", eticheta="CADOU DE CRĂCIUN"),
 sc=[(0, "1. Placa\n*cu ecran LCD*", "Unu. Placa de păr cu ecran.", "1. Placa de păr cu ecran.", None),
     (1, "Plăci late\n*de 10 cm*", "Cu plăci late, de zece centimetri.", "Cu plăci late, de 10 centimetri.", None),
     (2, "2, 3, 4: husă,\n*clame, elastic*", "Doi, trei, patru. Husă din catifea, clame și un elastic.", "2, 3, 4. Husă din catifea, clame și un elastic.", "SET CADOU")],
 cta_sus="Placă de păr cu set cadou", tiktok="Câte lucruri ai numărat în cutie? 🎄", hook_tip="numara_cu_mine")
TT["AK_20261212_1430_AKB22_LocPeNoptiera"] = dict(
 hook=dict(pexels=10567193, x=0.45, start=3, ecran="Câte cabluri\n*pe noptieră?*", voce="Câte cabluri ai pe noptieră în seara asta?", eticheta="DORMITOR"),
 sc=[(0, "Priza intră\n*în noptieră*", "Priza intră direct în noptieră.", None, None),
     (1, "1 Schuko\n*+ 2 USB-A*", "Veioza pe priza Schuko. Ceasul pe USB-A.", None, "16 A"),
     (3, "Telefonul,\n*wireless*", "Iar telefonul compatibil se încarcă deasupra, wireless.", None, "WIRELESS")],
 cta_sus="Priză încorporabilă cu wireless", poza=1, tiktok="Câte cabluri ai tu pe noptieră? 🔌", hook_tip="numara_cu_mine")
TT["AA_20261212_1900_StylerGhicestePeria"] = dict(
 hook=dict(pexels=34848391, x=0.5, start=1, ecran="Trei aparate\n*sub brad?*", voce="Trei aparate de păr sub brad? Sau unul singur?", eticheta="CADOU DE CRĂCIUN"),
 sc=[(0, "Un styler,\n*7 accesorii*", "Unul singur. Un styler cu șapte accesorii.", "Unul singur. Un styler cu 7 accesorii.", None),
     (1, "Rotundă: volum.\n*Plată: drept*", "Peria rotundă face volum. Cea plată usucă și îndreaptă.", None, None),
     (2, "3 trepte\n*de căldură*", "Și reglezi trei trepte de căldură.", "Și reglezi 3 trepte de căldură.", None)],
 cta_sus="Styler și uscător 7 în 1", tiktok="Unu sau trei aparate sub brad? 🎄", hook_tip="doi_intr_unul")
TT["AK_20261212_2030_AKB23_PrizaPentruReceptie"] = dict(
 hook=dict(pexels=6804656, x=0.5, start=6, ecran="Cabluri\n*sub recepție?*", voce="Și sub biroul tău arată așa?", eticheta="RECEPȚIE"),
 sc=[(1, "HDMI + rețea\n*în blat*", "Uite o priză care iese din blat. Cu HDMI și rețea.", None, "POP-UP"),
     (2, "2 Schuko,\n*USB-A + USB-C*", "Plus două prize Schuko, USB-A și USB-C.", "Plus 2 prize Schuko, USB-A și USB-C.", None),
     (3, "Capac\n*peste prize*", "Iar peste prize stă un capac.", None, None)],
 cta_sus="Priză pop-up cu HDMI și rețea", tiktok="Cum arată cablurile sub biroul vostru? 🔌", hook_tip="ce_nu_vezi")

# 13.12 (rularea 10:13 din 11.12)
TT["AA_20261213_0900_ATK19_UsbAsauUsbC"] = dict(
 hook=dict(pexels=10567193, x=0.45, start=1, ecran="Mufă mică\n*sau mufă lată?*", voce="Vrei să știi ce mufă are încărcătorul tău?", eticheta="BIROU"),
 # 11.12: pozele de pe site s-au schimbat (mv73-*); fără poza 5 (cote/decupaj, nu sunt în fișă); forma modulului nu se menționează (fișa spune „rotund”, pozele arată o cutie cu clapetă)
 sc=[("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/mv73-priza-incastrabila-neagra-detaliu-porturi.webp?v=1796571609", "USB-C PD\n*20 W*", "Mică și ovală? E USB-C. Aici, cu încărcare rapidă.", None, "USB-C"),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/mv73-priza-incastrabila-neagra-incarcare-telefon-birou.webp?v=1796571609", "Lată?\n*E USB-A*", "Lată? E USB-A. Îl găsești chiar lângă.", None, "USB-A"),
     ("https://cdn.shopify.com/s/files/1/1124/6495/3734/files/mv73-priza-incastrabila-neagra-noptiera.webp?v=1796571609", "+ o priză\n*cu împământare*", "Plus o priză cu împământare. Pe birou sau pe noptieră.", None, None)],
 cta_sus="Priză încastrabilă cu USB-C PD", tiktok="Mică sau lată: ce mufă are încărcătorul tău? 🔌", hook_tip="vrei_sa_stii")
TT["AK_20261213_0830_AKB24_PatruConexiuniOPriza"] = dict(
 hook=dict(pexels=3255274, x=0.5, start=3, ecran="O priză.\n*Câte conexiuni?*", voce="O singură priză. Câte conexiuni are?", eticheta="ȘEDINȚĂ"),
 sc=[(1, "Unu: telefonul,\n*wireless 15 W*", "Unu. Telefonul compatibil se încarcă wireless.", "1. Telefonul compatibil se încarcă wireless.", None),
     (2, "Doi: Schuko,\n*pentru laptop*", "Doi. Priza Schuko, pentru laptop.", "2. Priza Schuko, pentru laptop.", "16 A"),
     (0, "Trei și patru:\n*USB-A + USB-C*", "Trei și patru. USB-A și USB-C, cu Power Delivery.", "3 și 4. USB-A și USB-C, cu Power Delivery.", None)],
 cta_sus="Priză retractabilă cu wireless", tiktok="Câte conexiuni ai ghicit? 🔌", hook_tip="ghiceste")
TT["AA_20261213_1400_PlacaNumaraAparatele"] = dict(
 hook=dict(pexels=6813255, x=0.5, start=2, ecran="Ce nu vezi\n*în cutia asta?*", voce="Ce nu vezi în cutia asta? Patru coafuri.", eticheta="CADOU DE CRĂCIUN"),
 sc=[(1, "Drept, bucle,\n*creponat, valuri*", "Drept, bucle, creponat și valuri retro.", None, None),
     (2, "Un singur\n*aparat*", "Toate dintr-un singur aparat.", None, "4 ÎN 1"),
     (3, "12 trepte,\n*120–230 °C*", "Și are douăsprezece trepte de temperatură.", "Și are 12 trepte de temperatură.", None)],
 cta_sus="Placă și ondulator 4 în 1", tiktok="Drept sau bucle: ce i-ai alege tu? 🎄", hook_tip="ce_nu_vezi")
TT["AK_20261213_1430_AKB25_TelefonPeBlatulDinBucatarie"] = dict(
 hook=dict(pexels=3444432, x=0.55, start=4, ecran="Telefonul pe blat.\n*Fără cablu?*", voce="Telefonul stă pe blat. Și nu vezi niciun cablu.", eticheta="BUCĂTĂRIE"),
 sc=[(0, "Cercul din stânga:\n*wireless Qi*", "Uite cercul din stânga. Acolo se încarcă telefonul compatibil.", None, "Qi"),
     (1, "Sub capac:\n*2 Schuko*", "Sub capac, două prize Schuko. Pentru mixer și fierbător.", "Sub capac, 2 prize Schuko. Pentru mixer și fierbător.", None),
     (2, "+ 2 USB-A\n*+ 1 USB-C*", "Plus două porturi USB-A și unul USB-C.", "Plus 2 porturi USB-A și unul USB-C.", None)],
 cta_sus="Priză de blat cu wireless Qi", tiktok="Pe ce parte a blatului ai pune-o? 🔌", hook_tip="uite")
TT["AA_20261213_1900_PerieCaldRece"] = dict(
 hook=dict(pexels=5745613, x=0.5, start=2, ecran="Usucă și coafează\n*deodată?*", voce="Știai că o perie poate usca și coafa în același timp?", eticheta="CADOU DE CRĂCIUN"),
 sc=[(0, "Peria rotativă\n*cu aer cald*", "Asta e. O perie rotativă, cu aer cald.", None, None),
     (1, "Spre stânga\n*sau spre dreapta*", "Se rotește singură, spre stânga sau spre dreapta.", None, "ROTAȚIE"),
     (2, "4 accesorii\n*+ săculeț*", "Are patru accesorii și un săculeț pentru depozitare.", "Are 4 accesorii și un săculeț pentru depozitare.", None)],
 cta_sus="Perie rotativă 4 în 1", tiktok="Tu ce i-ai pune ei sub brad? 🎄", hook_tip="stiai_ca")
TT["AK_20261213_2030_AKB26_PrizeleSubCapacDupaProgram"] = dict(
 hook=dict(pexels=6804656, x=0.5, start=9, ecran="Ziua: prize.\n*Seara: capac.*", voce="Ziua, prize. Seara, un capac.", eticheta="BIROU"),
 sc=[(1, "3 prize\n*în blat*", "Ziua ai trei prize direct în blat.", "Ziua ai 3 prize direct în blat.", None),
     (2, "2 USB-A\n*+ 1 USB-C, 18 W*", "Pentru telefoane, două USB-A și un USB-C, de optsprezece wați.", "Pentru telefoane, 2 USB-A și un USB-C, de 18 wați.", None),
     (0, "Seara,\n*capacul jos*", "Seara, capacul coboară. Și masa arată din nou ordonată.", None, "CAPAC")],
 cta_sus="Priză de blat cu capac", tiktok="Cum arată masa ta după program? 🔌", hook_tip="doi_intr_unul")

# 14.12 (rularea 00:13 din 13.12) — programul nou: Atent Ales 08:00 priză + 17:53 cadou, ambele cu TikTok
TT["AA_20261214_0800_PrizaButonulNuEDecor"] = dict(
 hook=dict(pexels=3444432, x=0.55, start=2, ecran="Câte aparate\n*oprești cu un buton?*", voce="Câte aparate oprești cu un singur buton?", eticheta="BUCĂTĂRIE"),
 sc=[(1, "2 Schuko\n*+ 3 USB*", "Pe priza asta, cinci. Două prize și trei porturi USB.", "Pe priza asta, 5. 2 prize și 3 porturi USB.", None),
     (3, "Încastrată\n*în blat*", "Stă încastrată în blat. Pe insulă sau pe birou.", None, None),
     (0, "O apăsare,\n*alimentarea oprită*", "O apăsare pe buton și alimentarea se oprește.", None, "ON/OFF")],
 cta_sus="Priză de blat cu buton ON/OFF", tiktok="Tu câte ștechere scoți seara din priză? 🔌", hook_tip="numara_cu_mine")
TT["AA_20261214_1753_OndulatorDeCeTreiTuburi"] = dict(
 hook=dict(pexels=3402213, x=0.5, start=1, ecran="Ghicește la ce\n*folosesc trei tuburi*", voce="Ghicește la ce folosesc trei tuburi.", eticheta="CADOU DE CRĂCIUN"),
 # pozele bune ale ondulatorului triplu sunt doar 0 și 4 (în clipul de bază: indicii 0 și 1)
 sc=[(0, "Valuri ample,\n*o șuviță mare*", "La valuri ample. Modelează o șuviță mare, deodată.", None, "3 × 25 MM"),
     (1, "5 trepte\n*pe ecran*", "Temperatura se alege pe ecran, din cinci trepte.", "Temperatura se alege pe ecran, din 5 trepte.", None),
     (0, "Husă roz\n*în cutie*", "Și în cutie vine cu o husă roz.", None, None)],
 cta_sus="Ondulator triplu", tiktok="Ai ghicit pentru ce sunt cele trei tuburi? 🎄", hook_tip="ghiceste")

# 14.12 (rularea 05:13 din 13.12) — ATOMKIT 08:20 + 17:22
TT["AK_20261214_0820_AKB27_CeTrebuieLaMontaj"] = dict(
 hook=dict(pexels=3444432, x=0.55, start=6, ecran="Cât de mare\n*e gaura?*", voce="Cât de mare crezi că e gaura pentru priza asta?", eticheta="BUCĂTĂRIE"),
 sc=[(1, "120 mm,\n*un cerc*", "O sută douăzeci de milimetri. Atât.", "120 mm. Atât.", "120 mm"),
     (0, "Urcă din blat:\n*3 prize + USB*", "Din ea urcă trei prize, USB-A și USB-C.", "Din ea urcă 3 prize, USB-A și USB-C.", None),
     (2, "Deasupra:\n*wireless 15 W*", "Iar deasupra, telefonul se încarcă wireless.", None, "15 W")],
 cta_sus="Priză pop-up One Z", tiktok="Tu ai fi ghicit 120 mm? 🔌", hook_tip="ghiceste")
TT["AK_20261214_1722_AKB28_MasoriBlatulInainte"] = dict(
 hook=dict(pexels=6804656, x=0.5, start=3, ecran="O priză în blat?\n*Întâi, măsurile*", voce="Vrei o priză în blat? Întâi iei măsurile.", eticheta="BIROU"),
 sc=[(1, "Decupaj:\n*235 × 75 mm*", "Pe blat tai un dreptunghi. Măsurile sunt pe ecran.", None, "decupaj"),
     (3, "Sub blat:\n*6 cm*", "Sub blat, corpul coboară șase centimetri.", "Sub blat, corpul coboară 6 cm.", "60 mm"),
     (5, "Montată:\n*Qi + 2 Schuko + 3 USB*", "Apoi ai wireless Qi, două prize și trei porturi USB.", "Apoi ai wireless Qi, 2 prize și 3 porturi USB.", None)],
 cta_sus="Priză încastrabilă albă cu Qi", tiktok="Tu măsori de două ori sau tai o dată? 🔌", hook_tip="intrebare")


TT["AA_20261215_0856_PrizaAlbaSubCapac"] = dict(
 hook=dict(pexels=3444432, x=0.55, start=2, ecran="Câte prize\n*vezi aici?*", voce="Câte prize vezi pe blatul ăsta?", eticheta="BUCĂTĂRIE"),
 # baza v5: poze = [cat0, cat1, cat3, cat2, cat6] (ZA, planșa verificată 15.12)
 sc=[(1, "Niciuna.\n*Stau sub capac.*", "Niciuna. Stau sub un capac alb, în blat.", None, None),
     (2, "Apeși:\n*3 prize*", "O apăsare și urcă. Trei prize, plus USB-A și USB-C.", "O apăsare și urcă. 3 prize, plus USB-A și USB-C.", None),
     (0, "Pe capac,\n*wireless*", "Iar pe capac se încarcă telefonul.", None, "15 W")],
 cta_sus="Priză pop-up albă 5 în 1", tiktok="Câte prize ai văzut din prima? 🔌", hook_tip="ce_nu_vezi")
TT["AA_20261215_1721_StylerBucleCuAer"] = dict(
 hook=dict(pexels=34848391, x=0.5, start=1, ecran="Bucle, volum,\n*păr drept?*", voce="Bucle, volum sau păr drept? Toate într-un cadou.", eticheta="CADOU DE CRĂCIUN"),
 # baza: poze = [cat5 bucle cu aer, cat3 accesorii, cat6 volum/netezire]
 sc=[(0, "Bucle\n*cu aer*", "Bucle cu aer. Două capete, spre stânga și spre dreapta.", None, None),
     (2, "Volum sau\n*păr drept*", "O perie rotundă pentru volum. Una plată pentru păr drept.", None, None),
     (1, "7 piese,\n*o cutie*", "Șapte piese, în aceeași cutie.", "7 piese, în aceeași cutie.", None)],
 cta_sus="Styler și uscător 7 în 1", tiktok="Bucle, volum sau păr drept: ea ce alege? 🎄", hook_tip="intrebare")

# 15.12 (rularea 15:13 din 13.12) — ATOMKIT 08:35 + 17:55
TT["AK_20261215_0835_AKB29_CeInseamnaQi"] = dict(
 hook=dict(pexels=3255274, x=0.5, start=2, ecran="Telefoanele de pe masă,\n*fără fir?*", voce="Telefoanele de pe masă se pot încărca fără fir?", eticheta="ȘEDINȚĂ"),
 # baza: poze = [QI0, QI6, QI2, QI3, QI4, QI5]
 sc=[(1, "Da,\n*pe zona Qi*", "Da. Pe zona wireless, dacă telefonul e compatibil.", None, "Qi"),
     (3, "Sub capac:\n*2 Schuko*", "Sub capacul glisant, două prize Schuko.", "Sub capacul glisant, 2 prize Schuko.", None),
     (5, "+ USB-C\n*+ 2 USB-A*", "Plus USB-C și două USB-A, la nivelul blatului.", "Plus USB-C și 2 USB-A, la nivelul blatului.", None)],
 cta_sus="Priză de blat cu Qi", tiktok="Câte telefoane are masa voastră de ședință? 🔌", hook_tip="intrebare")
TT["AK_20261215_1755_AKB30_PatruAparateDeodata"] = dict(
 hook=dict(pexels=10567193, x=0.45, start=2, ecran="Unde lași\n*telefonul seara?*", voce="Unde îți lași telefonul seara?", eticheta="ACASĂ"),
 # baza: poze = [W1-3, W1-1, W1-3, W1-4, W1-5, W1-1]
 sc=[(3, "Lângă pat,\n*wireless*", "Lângă pat. Telefonul compatibil se încarcă wireless.", None, "wireless"),
     (2, "Ceasul și tableta:\n*2 USB-A*", "Ceasul și tableta merg pe două porturi USB-A.", "Ceasul și tableta merg pe 2 porturi USB-A.", None),
     (1, "Lampa:\n*priza Schuko*", "Iar lampa merge pe priza Schuko.", None, "16 A")],
 cta_sus="Priză încorporabilă cu wireless", poza=1, tiktok="Unde stă telefonul tău noaptea? 🔌", hook_tip="ce_nu_vezi")

# 16.12 (rularea 20:13 din 13.12) — Atent Ales 08:46 + 17:52
TT["AA_20261216_0846_PrizaOVeziPeBirou"] = dict(
 hook=dict(pexels=6804656, x=0.5, start=2, ecran="Câte cabluri\n*ai pe birou?*", voce="Câte cabluri ai pe birou chiar acum?", eticheta="BIROU"),
 # baza v5: poze = [cat7, cat1, cat3, cat2, cat6] (CAPAC3, planșa mv68 verificată 13.12)
 sc=[(0, "Aici, priza\n*stă sub capac*", "Aici, priza stă sub un capac, în blat.", None, None),
     (1, "Ridici capacul:\n*3 prize*", "Ridici capacul. Trei prize.", "Ridici capacul. 3 prize.", None),
     (2, "+ 2 USB-A\n*+ 1 USB-C*", "Plus două porturi USB-A și unul USB-C.", "Plus 2 porturi USB-A și 1 USB-C.", "18 W")],
 cta_sus="Priză în blat cu capac", tiktok="Câte cabluri vezi tu acum pe birou? 🔌", hook_tip="intrebare")
TT["AA_20261216_1752_PlacaAndreiIoana"] = dict(
 hook=dict(pexels=3402213, x=0.5, start=1, ecran="Are părul\n*lung și des?*", voce="Are părul lung și des? Atunci cutia asta e pentru ea.", eticheta="CADOU DE CRĂCIUN"),
 # baza: poze = [cat0 set, cat3 detalii, cat6 afișaj, cat0 set]
 sc=[(1, "Extra-lată:\n*100 × 45 mm*", "O placă extra-lată, pentru șuvițe mari.", None, "aluminiu"),
     (2, "Cablu de 2,5 m,\n*rotativ*", "Cablul are doi metri și jumătate și se rotește.", "Cablul are 2,5 metri și se rotește.", None),
     (3, "Se închide.\n*Intră în husă.*", "Se închide cu un buton. Și intră în husa din catifea.", None, "set cadou")],
 cta_sus="Placă de păr cu set cadou", tiktok="Cui i-ai lua cutia asta de Crăciun? 🎄", hook_tip="intrebare")

# 16.12 (rularea 00:13 din 14.12) — ATOMKIT 08:24 + 17:10
TT["AK_20261216_0824_AKB31_CinciConexiuniInsula"] = dict(
 hook=dict(pexels=3444432, x=0.5, start=2, ecran="Câte aparate\n*ai pe blat?*", voce="Câte aparate ai pe blatul din bucătărie?", eticheta="BUCĂTĂRIE"),
 # baza: poze = [ONOFF3, ONOFF1, ONOFF2, ONOFF0, ONOFF4, ONOFF7]
 sc=[(1, "Două prize\n*Schuko*", "Mixerul și fierbătorul merg pe două prize Schuko.", "Mixerul și fierbătorul merg pe 2 prize Schuko.", "2400 W"),
     (2, "+ 2 USB-A\n*+ 1 USB-C*", "Telefonul și tableta, pe porturile USB.", None, None),
     (3, "Un buton\n*ON/OFF*", "Iar butonul ON OFF întrerupe alimentarea.", "Iar butonul ON/OFF întrerupe alimentarea.", "ON/OFF")],
 cta_sus="Priză de blat cu buton ON/OFF", tiktok="Câte aparate stau pe blatul tău? 🔌", hook_tip="intrebare")
TT["AK_20261216_1710_AKB32_OpenSpaceFaraCabluri"] = dict(
 hook=dict(pexels=3255274, x=0.5, start=2, ecran="Laptop la monitor,\n*în open space?*", voce="Cum legi laptopul la monitor, în open space?", eticheta="OPEN SPACE"),
 # baza: poze = [HDMI2, HDMI0, HDMI5, HDMI6, HDMI3, HDMI4]
 sc=[(1, "Din blat:\n*port HDMI*", "Direct din blat. Priza are port HDMI.", None, "HDMI"),
     (2, "+ LAN\n*+ 2 Schuko*", "Plus internet prin cablu și două prize Schuko.", "Plus internet prin cablu și 2 prize Schuko.", None),
     (5, "Seara,\n*dispare în blat*", "Seara o închizi și dispare în blat.", None, None)],
 cta_sus="Priză pop-up cu HDMI și LAN", tiktok="Voi ce cabluri aveți pe birou la serviciu? 🔌", hook_tip="intrebare")

# 17.12 (rularea 05:13 din 14.12) — Atent Ales 08:16 + 17:35
TT["AA_20261217_0816_PrizaPatruFunctiiSedinta"] = dict(
 hook=dict(pexels=10567193, x=0.5, start=2, ecran="Câte încărcătoare\n*stau pe masă?*", voce="Câte încărcătoare stau pe masa de ședință?", eticheta="ȘEDINȚĂ"),
 # baza v5: poze = [ARG1 închisă, ARG5 ședință, ARG0, ARG2 birou, ARG1]
 sc=[(1, "Priza stă în masă.\n*Și se ridică.*", "Aici, priza stă în masă și se ridică.", None, "16 A"),
     (2, "USB-A\n*+ USB-C*", "Are un port USB-A și unul USB-C.", None, "USB-C PD 20 W"),
     (3, "Telefonul,\n*fără fir*", "Iar telefonul se încarcă fără fir, pe cerc.", None, "wireless 15 W")],
 cta_sus="Priză retractabilă în mobilier", tiktok="Câte cabluri ai lăsa pe masa de ședință? 🔌", hook_tip="intrebare")
TT["AA_20261217_1735_PlacaGhicesteRaftul"] = dict(
 hook=dict(pexels=5745613, x=0.5, start=2, ecran="Are pe raft\n*patru aparate?*", voce="Are pe raft patru aparate de păr? Uite cutia care face loc.", eticheta="CADOU DE CRĂCIUN"),
 # baza: poze = [fișier 1 aparat + cutie, 4 creponat, 6 valuri, 8 afișaj LED]
 sc=[(1, "Creponat\n*și valuri retro*", "Face creponat și valuri retro.", None, "4 în 1"),
     (2, "Bucle pe tubul\n*de 36 mm*", "Buclele, pe tubul de treizeci și șase de milimetri.", "Buclele, pe tubul de 36 de milimetri.", None),
     (3, "Și drept,\n*12 trepte*", "Și drept, cu douăsprezece trepte pe ecran.", "Și drept, cu 12 trepte pe ecran.", "afișaj LED")],
 cta_sus="Placă și ondulator 4 în 1", tiktok="Un aparat sau patru: tu ce i-ai pune sub brad? 🎄", hook_tip="intrebare")

def baza(cid):
    return json.load(open(next(REPO.glob(f"clipuri/*/{cid}.json"))))


def compact(cid):
    b = baza(cid); t = TT[cid]
    poze = [s["imagine"]["url"] for s in b["scene"] if s.get("tip") != "cta" and s.get("imagine", {}).get("url")]
    h = t["hook"]
    scene = [{"tip": "hook", "video": {"pexels": h["pexels"], "x": h["x"], "start": h["start"]},
              "camera": {"de": [0.5, 0.5, 1.0], "la": [0.5, 0.52, 1.08]},
              "eticheta": h["eticheta"], "culoare_eticheta": "coral", "ecran": h["ecran"], "marime_ecran": 92,
              "titlu_instant": True, "voce": h["voce"], "pauza": 0.1}]
    for i, (k, ecran, voce, sub, et) in enumerate(t["sc"]):
        s = {"tip": "explica", "imagine": {"url": k if isinstance(k, str) else poze[k], "intreaga": True}, "ecran": ecran, "marime_ecran": 92,
             "voce": voce, "pauza": 0.1, "culoare_eticheta": ["teal", "albastru", "coral"][i % 3]}
        if sub: s["subtitlu"] = sub
        if et: s["eticheta"] = et
        scene.append(s)
    cta = b["scene"][-1]
    fapte = (cta.get("studio") or {}).get("fapte") or b["produs"].get("fapte_din_fisa", [])[:3]
    tags = " ".join([w for w in b["platforme"]["tiktok"]["text"].split() if w.startswith("#")][:5])
    ecran_cta = cta.get("ecran", "")
    if "ATOMKIT" not in ecran_cta and "AtentAles" not in ecran_cta:  # CTA-ul scris al clipului de bază („Alege … pe AtentAles.ro.”)
        ecran_cta = b["scene"][-1].get("voce", ecran_cta).replace(" pe AtentAles.ro.", "\npe *AtentAles.ro*")
    v = b.get("varianta", {})
    return {
     "id": cid + "_TT", "data": b["programare"]["data"], "ora": b["programare"]["ora"],
     "format_tiktok": True, "versiune_de": cid,
     "handle": b["produs"]["handle"], "poza": t.get("poza", 0), "poza_cta": t.get("poza", 0), "categorie": v.get("categorie", "casa-bucatarie-prize"),
     "categorie_titlu": b["cta"].get("categorie", ""),
     "unghi": f"TikTok scurt (test 11–17.12) pentru {cid}", "avatar": v.get("avatar", ""),
     "stare_txt": "curiozitate", "stare": "curiozitate", "registru": v.get("registru", ""), "hook_tip": t["hook_tip"],
     "tinta": 190, "voce_id": b["voce_id"], "voce_setari": b.get("voce_setari", {"elevenlabs_model": "eleven_multilingual_v2"}),
     "aspect": {"titlu_cutie": True, "pasi_y": 1120},
     "fapte": b["produs"].get("fapte_din_fisa", []), "scene": scene,
     "cta_sus": t["cta_sus"], "cta_ecran": ecran_cta, "cta_voce": "", "subtitlu_cta": "", "cta_durata_min": 2.6,
     "cta_eticheta": "Produsul din clip", "fapte_scurte": fapte[:3],
     "cta_buton": "atentales.ro" if cid.startswith("AK_") or "_ATK" in cid else "Pe AtentAles.ro",
     "text": t["tiktok"], "texte": {"tiktok": t["tiktok"]}, "hashtaguri": tags,
     "text_pin": t["tiktok"], "titlu": b.get("titlu_scurt", "")[:90], "titlu_yt": b.get("titlu_scurt", "")[:90],
     "cadre_refolosite_motiv": "Versiunea scurtă TikTok (test 11–17.12): cadru Pexels verificat, în mișcare, ales pentru hook; nu există încă alt cadru verificat pe aceeași temă.",
     "comentariu": ""}


if __name__ == "__main__":
    for cid in sys.argv[1:] or sorted(TT):
        d = compact(cid)
        f = REPO / "scripts" / "clipuri_compacte" / f"{d['id']}.py"
        f.write_text(f"# TikTok scurt pentru {cid} (generat de scripts/tiktok_scurt.py)\nCLIP = {d!r}\n")
        subprocess.run([sys.executable, str(REPO / "scripts" / "fac_spec.py"), str(f)], check=True)
