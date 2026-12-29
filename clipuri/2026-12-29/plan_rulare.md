# Plan rulare 29.12 — „istoria lucrurilor”
Orele 29.12 (`ore_zilnice`): AA 08:10 / 17:02, AK 08:30 / 17:30.

## Rularea de 00:13 (27.12) — Atent Ales 29.12 complet
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok). Metricool: 27–28.12 complete pe Atent Ales, nimic pe 29.12 înainte de rulare.
- Spec: `scripts/istoria_spec_20261229.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261229` (alese: mw_gigant2, mw_carat2, mw_azi2, can_bigudiuri2, can_bigudiuri1, can_azi1; can_somn1/2 au ieșit negre → nefolosite).
- Pozele produselor descărcate acum din CDN au alte variante decât planșa din `catalog/poze` (priza 1 Schuko are acum titluri pe poze: „Priză, USB și încărcare wireless”, „Încarci până la 3 dispozitive deodată”, „Lângă pat, fără prelungitoare” — toate conforme cu fișa; în clip sunt decupate sub titlu).
- Produse respinse: ondulatorul triplu MV85 (toate pozele cu texte promoționale: „Rezultate de salon”, „Premium”, înainte/după), peria rotativă MV88 (la fel).
- Voce: 17:02 v1 „de_ascultat” 0,934 (doar transcriere: „unicile”, „styler ul”). 08:10 v1 respins 0,86 („microondă”) → v2 cu „micro-unde” rostit pe silabe: 0,877, diferențe doar de transcriere („microonde”, „47 340”, „5.000”, „punct”) → acceptat. `compara_voce.py` nu normalizează numeralele (scade scorul la clipurile cu ani/cifre) — de îmbunătățit.
- Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site în 3 scene + CTA.

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | ID-uri Metricool |
|---|---|---|---|---|---|---|
| Atent Ales 8391098 | 08:10 | AA_20261229_0810_CuptorulGigant (v2) | priză încorporabilă ATOMKIT wireless, 1 Schuko + 2 USB-A, neagră (poze 1, 3, 4) | Bogdan Gamaleț | „Primul cuptor cu microunde era cât un frigider!” (Radarange 1947: 340 kg, 5.000 $) | 487409639 (IG/FB/YT/Threads), 487409662 (TikTok), 487409676 (Pinterest) |
| Atent Ales 8391098 | 17:02 | AA_20261229_1702_CutiiDeSuc | styler și uscător 7 în 1 (MV12; poze 0, 2, 1) | Gabriela | „Bunicile își făceau părul cu cutii de suc!” (anii '60) | 487407150, 487407173, 487407205 |

- Surse: history.com/articles/microwave-oven-invention, livescience.com/57405-who-invented-microwave-oven.html, aps.org/apsnews/2015/10/first-patent-for-microwave; mentalfloss.com/article/92787/…, historiola.substack.com/p/the-history-of-orange-juice-can-curlers.
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964, Qi = „ci”, prăjitorul pe o parte, cuptorul cu microunde gigant, bigudiurile din cutii de suc. Nu le repeta.
- Următoarea rulare (05:13): ATOMKIT 29.12 (08:30 și 17:30) — `AK_20261229_<HHMM>_IST07/08_…`, voce masculină diferită (nu Bogdan; Cristi Romana sau Liviu Mihai), povești noi, priză ATOMKIT nefolosită pe 28–29.12 (nu blat Qi capac glisant, nu încastrabila Qi albă, nu blat 3 prize 18 W, nu încorporabila wireless 1 Schuko neagră).

## Rularea de 05:13 (27.12) — ATOMKIT 29.12 complet
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok). Metricool 26–29.12: fără erori de publicare pe ambele branduri (26.12 publicat integral), nimic ATOMKIT pe 29.12 înainte de rulare.
- Spec: `scripts/istoria_spec_20261229_ak.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261229b` (alese: ket_18911, ket_somn1, ket_azi2, mou_lemn2, mou_coada2, mou_azi2; mou_azi1 respinsă — logo pe laptop, mou_lemn1 — cutia nu părea de lemn).
- Produse: blat Qi neagră havana cu capac rabatabil (nefolosită până acum în „istoria”; poze 3, 5, 4, CTA 1; poza 2 are „15W”, absent din fișă) și pop-up HDMI + rețea (ultima oară 27.12 pe Atent Ales, acum pe ATOMKIT; poze 2, 5, 4, CTA 0). Respins: One ZA albă (doar pozele 0 și 1 fără texte ≠ fișă: „QC 3.0”, „Încărcare WIFI”, „ridicare pneumatică”).
- Voce: IST07 v1 „1891” rostit neclar în transcriere → v2 cu anul scris în litere (`{1891.|O mie opt sute nouăzeci și unu.}`): 0,915, diferențe doar de transcriere („1890 și 1”, „abea”, „ati”). IST08 v1: 0,992. Durate reale 21,2 s și 22,6 s. Planșele `cadre.jpg` verificate: zona sigură ok (eticheta „REZISTENȚA SEPARAT” ieșea din cadru în previzualizare → scurtată la „SEPARAT”).

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | ID-uri Metricool |
|---|---|---|---|---|---|---|
| ATOMKIT 8595258 | 08:30 | AK_20261229_0830_IST07_FierbatorulLent (v2) | priză în blat ATOMKIT wireless Qi, 2 Schuko + 2 USB-A + USB-C, capac rabatabil, negru havana | Cristi Romana | „Primul fierbător electric fierbea peste zece minute!” (Carpenter, Chicago 1891, rezistența separat; anii '20 în apă) | 487663768 (TikTok), 487663780 (Facebook) |
| ATOMKIT 8595258 | 17:30 | AK_20261229_1730_IST08_MouseDinLemn | priză pop-up ATOMKIT 2 Schuko + USB-A/C + LAN + HDMI, neagră | Liviu Mihai | „Primul mouse de calculator era din lemn!” (SRI 1964, două rotițe, cablul-coadă) | 487662353 (TikTok), 487662374 (Facebook) |

- Surse: nationalmaglab.org (kettle-1891: Carpenter, Chicago 1891, element separat, „more than 10 minutes”, Swan anii '20), bitesizedbritain.co.uk/electric-kettle1111 („almost twelve minutes”, Swan 1922); ethw.org/Milestones:SRI_Computer_Mouse (bloc de lemn, două rotițe perpendiculare, toamna 1964, „cord … like a tail”), computerhistory.org/revolution/input-output/14/350 (prototipul din lemn, „a mouse with a tail”), sri.com/hoi (prototip 1964).
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964, Qi = „ci”, prăjitorul pe o parte, cuptorul cu microunde gigant, bigudiurile din cutii de suc, fierbătorul lent 1891, mouse-ul din lemn. Nu le repeta.
- 29.12 complet pe ambele branduri. Următoarea rulare (10:13): 30.12 Atent Ales (`python -m povestio.ore_zilnice 2026-12-30`) + metricile 24 h (clipurile istoria din 26.12 și 27.12). Prize ATOMKIT disponibile, nefolosite pe 28–29.12: retractabila 1 Schuko + wireless, blat 2 Schuko ON/OFF (ambele 27.12), restul au poze ≠ fișă.

## Rularea de 00:13 (29.12) — doar verificări, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 28–30.12: 28.12 publicat integral pe ambele branduri (YouTube 08:15 deja repostat la 12:40, 489505738 PUBLISHED). 29.12 și 30.12 programate complet (AA: 2 sloturi × principala/TikTok/Pinterest; AK: 2 sloturi × TikTok/Facebook), toate PENDING, nicio eroare nouă.
- „Mâine” (30.12) e complet pe ambele branduri; producția e făcută până pe 01.01.2027. 02.01 se produce când devine „mâine”.

## Rularea de 05:13 (29.12) — doar verificări, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 29–30.12: AA 4 sloturi (29.12 08:10, 17:02; 30.12 08:30, 17:12) × principala/TikTok/Pinterest și AK 4 sloturi (29.12 08:30, 17:30; 30.12 08:10, 17:22) × TikTok/Facebook, toate PENDING, nicio eroare.
- „Mâine” (30.12) e complet pe ambele branduri; producția e făcută până pe 01.01.2027. 02.01 se produce când devine „mâine”.

## Rularea de 10:13 (29.12) — verificări, reparare erori, metrici; niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Erori de publicare noi: 29.12 08:10 AA (487409639, CuptorulGigant) — YouTube „Quota exceeded … Video Uploads per day” și Threads „Media container not created by unknown cause” (IG/FB/TikTok/Pinterest publicate). Repostat azi la 12:40, separat: YouTube 491622798 (titlul și descrierea din `publicat/`, short, AI bifat), Threads 491622811 (textul de Threads din `publicat/`, AI bifat).
- 30.12 complet pe ambele branduri (AA 08:30, 17:12; AK 08:10, 17:22), toate PENDING. Producția e făcută până pe 01.01.2027.
- Metrici (`performanta/metrici/2026-12-29.json`, 20 de măsurători): 24 h pentru 28.12 — TikTok AK Qi 749 / prăjitorul 699 (timp mediu 7 s / 6 s, For You 97–100 %); TikTok AA telefonul-cărămidă 75 / părul călcat 106; Facebook AA 244 / 200, AK 199 / 201; Instagram AA 161 / 125 (timp mediu ~9,5 s, skip 3 s 43 % / 33 %). 72 h pentru 26.12 — Facebook AK Tesla 1 932 (cel mai bun clip „istoria”), Facebook AA Schuko 652; TikTok AK USB 793 / Tesla 753; TikTok AA 311 / 92.
- Concluzie: TikTok ATOMKIT stă constant la ~700–800, TikTok Atent Ales la 75–110 la clipurile noi (doar Schuko 311). Facebook rămâne rețeaua cu cele mai mari vârfuri (Tesla 1 932, Schuko 652): poveștile cu nume celebru/obiect familiar din casă merg cel mai bine. `studio.py analiza`: țintă 5 000, 0/6.

## Rularea de 15:13 (29.12) — doar verificări, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 29–30.12: repostările de la 12:40 au reușit (YouTube 491622798 și Threads 491622811 PUBLISHED). AK 29.12 08:30 publicat (TikTok + Facebook). AA 29.12 17:02 și AK 17:30, plus 30.12 pe ambele branduri (AA 08:30, 17:12; AK 08:10, 17:22) programate complet, toate PENDING, nicio eroare nouă.
- „Mâine” (30.12) e complet pe ambele branduri; producția e făcută până pe 01.01.2027. 02.01 se produce când devine „mâine”. La 20:13: raportul de seară.

## Rularea de 20:13 (29.12) — reparare eroare Threads + raportul de seară, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Eroare nouă: 29.12 17:02 AA (487407150, CutiiDeSuc) — Threads „Media container not created by unknown cause” (IG/FB/YT/TikTok/Pinterest publicate). Repostat doar pe Threads azi la 20:45 (492611360), cu textul de Threads din `publicat/`, AI bifat. Threads a căzut la 3 din ultimele 4 postări AA (27.12 08:20, 29.12 08:10, 29.12 17:02) → semnalat lui Mădălin.
- AK 29.12 08:30 și 17:30 publicate (TikTok + Facebook). 30.12 complet pe ambele branduri (AA 08:30, 17:12; AK 08:10, 17:22), toate PENDING. Producția e făcută până pe 01.01.2027; 02.01 se produce când devine „mâine”.
- Colecția „Cadouri de Crăciun”: tot absentă din `catalog/atentales.json`. ElevenLabs: sold real necitibil (cheie fără `user_read`); estimarea `studio.py buget` = 39 984, resetare 2027-01-01 → reamintire în raport.
- Raportul de seară trimis lui Mădălin.
