# Plan rulare 30.12 — „istoria lucrurilor”
Orele 30.12 (`ore_zilnice`): AA 08:30 / 17:12, AK 08:10 / 17:22.

## Rularea de 10:13 (27.12) — Atent Ales 30.12
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok). Metricool 27–29.12: complet pe ambele branduri.
- Eroare de publicare: 27.12 08:20 AA (EterulDinCablu) — Threads „Media container not created by unknown cause” (IG/FB/YT/TikTok/Pinterest publicate). Republicat doar pe Threads la 27.12 12:40 (ID 487872524), cu textul de Threads din spec.
- Spec: `scripts/istoria_spec_20261230.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261230` (alese: ala_17871, ala_41, ala_azi1, perm_masina1, perm_fum1, perm_azi1; toate fără text/logo).
- Voce: 08:30 v1 0,967 (doar transcriere: „opt zeci”). 17:12 v1 respins 0,865 („tije” → „tige”, „patru în unu” → „noua”) → v2 cu „clești” și CTA „placa 4 în 1”: 0,912, dar „unu” cu încredere mică („Niu”) → v3 cu CTA „Alege placa cu 4 stiluri pe AtentAles.ro.”.

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | ID-uri Metricool |
|---|---|---|---|---|---|---|
| Atent Ales 8391098 | 08:30 | AA_20261230_0830_DesteptatorulDeLa4 (v1) | priză retractabilă ATOMKIT 1 Schuko + USB-A + USB-C PD 20 W + wireless 15 W (poze 5, 4, 3, CTA 1) | Daniel Mihai | „Deșteptătorul ăsta suna mereu la patru dimineața!” (Levi Hutchins, Concord 1787) | 487881591 (IG/FB/YT/Threads), 487881601 (TikTok), 487881613 (Pinterest) |
| Atent Ales 8391098 | 17:12 | AA_20261230_1712_PrimulPermanent (v3) | placă și ondulator 4 în 1, 36 mm (MV86, pool cadouri; poze 1, 4, 0) | Stela | „Inventatorul permanentului l-a testat pe soție!” (Karl Nessler, Katharina Laible, reușit la a treia încercare) | 487888234, 487888247, 487888259 |

- v3: potrivire 0,877 („respins” automat), dar diferențele sunt doar de transcriere: „Carl Nesler”, „încinși” → „în cinci/5” (omofon), „cutie/cutia”, „atentls” → acceptat după ce am citit transcrierea. Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site în 3 scene + CTA. Pozele MV86 2, 3, 5, 6 au texte promoționale („în doar câteva minute”, „reduce arderea”, „efect glamour”) → nefolosite.
- Surse: en.wikipedia.org/wiki/Levi_Hutchins + history.com/news/who-invented-alarm-clock (1787, Concord, clopoțel la 4 dimineața, nepatentat); en.wikipedia.org/wiki/Karl_Nessler + en.wikipedia.org/wiki/Perm_(hairstyle) (prima testare pe Katharina Laible, arsuri/bășici pe scalp la primele încercări, reușit la a treia; cele două surse se contrazic la anul demonstrației 1905/1906 și la „părul ars complet” → nefolosite).
- Analiza 10:13: metrici 24 h înregistrate (`performanta/metrici/2026-12-27.json`, primele clipuri istoria din 26.12). ATOMKIT TikTok: USB 771 / Tesla 729 vizualizări (peste mediana `brand_atomkit` 631), timp mediu 9 s / 6 s, For You 97 %. Atent Ales: Facebook priză 609 (FB e tot rețeaua cea mai bună pe AA), TikTok 310 / 89, Instagram 144–149 cu skip 40–44 %. Clipul de cadou are TikTok slab (89) → la cadouri, hook mai scurt și cifra/obiectul-șoc din prima secundă.
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964, Qi = „ci”, prăjitorul pe o parte, cuptorul cu microunde gigant, bigudiurile din cutii de suc, fierbătorul lent 1891, mouse-ul din lemn, deșteptătorul de la 4 (1787), primul permanent (Nessler). Nu le repeta.
- Următoarea rulare (15:13): ATOMKIT 30.12 (08:10 și 17:22) — `AK_20261230_<HHMM>_IST09/10_…`, voce masculină diferită (nu Daniel Mihai; Bogdan Gamaleț sau Liviu Mihai), povești noi, priză ATOMKIT nefolosită pe 29–30.12 (nu retractabila 1 Schuko + wireless, nu blat Qi havana, nu pop-up HDMI; ex. blat 2 Schuko ON/OFF, blat Qi capac glisant).

## Rularea de 15:13 (27.12) — ATOMKIT 30.12 complet
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok). Metricool 26–30.12: fără erori noi de publicare pe ambele branduri (Threads 27.12 08:20 deja republicat la 12:40), nimic ATOMKIT pe 30.12 înainte de rulare.
- Spec: `scripts/istoria_spec_20261230_ak.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261230b` (alese: dw_ciob2, dw_sarma1, dw_jet2, dw_azi1, cof_scara2, cof_gol2, cof_cam2, cof_azi2; fără text/logo).
- Produse: blat 2 Schuko + buton ON/OFF (ultima oară 27.12; poze 3, 1, 2, CTA 0; poza 5 scrie „cu indicator luminos”, absent din fișă → nefolosită) și blat 3 prize + USB-C 18 W cu capac (ultima oară 28.12 AK; poze 2, 3, 7, CTA 1). Respinsă: încastrabila 1 priză USB-C PD 20 W „design etanș” (neagră/gri) — fișa spune „modul rotund”, pozele arată o cutie pop-up dreptunghiulară cu capac → nu o folosi până la corectare. Blat Qi capac glisant: indisponibil.
- Voce: IST09 v1 0,97 (doar transcriere „vas se-a”); IST10 v1 0,978 („închis/închizi”). Durate reale 19,8 s și 20,6 s. Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site în 3 scene + CTA.

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | ID-uri Metricool |
|---|---|---|---|---|---|---|
| ATOMKIT 8595258 | 08:10 | AK_20261230_0810_IST09_FarfuriileCiobite | priză în blat ATOMKIT 2 Schuko + 2 USB-A + USB-C, buton ON/OFF, neagră | Bogdan Gamaleț | „Mașina de spălat vase a apărut din cauza unor farfurii ciobite!” (Josephine Cochrane, brevet 1886, coșuri din sârmă, apă cu jet) | 488180297 (TikTok), 488180321 (Facebook) |
| ATOMKIT 8595258 | 17:22 | AK_20261230_1722_IST10_CafetieraDePeWeb | priză în blat ATOMKIT 3 prize + 2 USB-A + USB-C 18 W, capac de protecție, neagră | Cristi Romana | „Prima cameră web din lume filma o cafetieră!” (Trojan Room, Cambridge 1991, pe web din 1993) | 488184887 (TikTok), 488184905 (Facebook) |

- Surse: lemelson.mit.edu/resources/josephine-cochrane + en.wikipedia.org/wiki/Josephine_Cochrane (porțelanul se ciobea la spălat; brevet 1886; compartimente din sârmă pe măsura vaselor; apă sub presiune în loc de perii); en.wikipedia.org/wiki/Trojan_Room_coffee_pot + cl.cam.ac.uk/coffee/qsf/timeline.html (1991, ca să nu găsească cafetiera goală; 128×128 alb-negru; pe web din noiembrie 1993; oprită 22.08.2001). Nefolosite: citatul „I'll do it myself” (neverificat) și licitația eBay (sursele diferă la ce aparat s-a vândut).
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964, Qi = „ci”, prăjitorul pe o parte, cuptorul cu microunde gigant, bigudiurile din cutii de suc, fierbătorul lent 1891, mouse-ul din lemn, deșteptătorul de la 4 (1787), primul permanent (Nessler), mașina de spălat vase (Cochrane), cafetiera de pe web (Cambridge). Nu le repeta.
- 30.12 complet pe ambele branduri. Următoarea rulare (20:13): 31.12 Atent Ales (`python -m povestio.ore_zilnice 2026-12-31`) + raportul de seară. Prize ATOMKIT nefolosite pe 29–30.12: încastrabila Qi albă (28.12), retractabila ONE (poze ≠ fișă de verificat), încorporabila wireless 1 Schuko (29.12 AA).

## Rularea de 00:13 (30.12) — doar verificări, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 29.12–01.01: 29.12 publicat integral pe ambele branduri (repostările Threads 20:45 și YouTube/Threads 12:40 PUBLISHED). 30.12, 31.12 și 01.01 programate complet (AA: 2 sloturi × principala/TikTok/Pinterest; AK: 2 sloturi × TikTok/Facebook), toate PENDING, nicio eroare nouă.
- „Mâine” (31.12) e complet pe ambele branduri; producția e făcută până pe 01.01.2027. 02.01 se produce când devine „mâine”.

## Rularea de 05:13 (30.12) — doar verificări, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 29.12–01.01: 29.12 publicat integral pe ambele branduri (erorile YouTube/Threads de pe 29.12 sunt deja acoperite de repostările 12:40 și 20:45, PUBLISHED). 30.12 (AA 08:30 / 17:12, AK 08:10 / 17:22), 31.12 și 01.01 programate complet, toate PENDING, nicio eroare nouă.
- „Mâine” (31.12) e complet pe ambele branduri; producția e făcută până pe 01.01.2027. 02.01 se produce când devine „mâine”.

## Rularea de 10:13 (30.12) — reparare erori, metrici; niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Erori de publicare noi: 30.12 08:30 AA (487881591, DesteptatorulDeLa4) — YouTube „Quota exceeded … Video Uploads per day” și Threads „Media container not created by unknown cause” (IG/FB/TikTok/Pinterest publicate). Repostat azi la 12:40, separat: YouTube 493667423 (titlul și descrierea din `publicat/`, short, AI bifat), Threads 493667441 (textul de Threads din `publicat/`, AI bifat). E a doua zi la rând cu aceeași eroare YouTube la slotul de dimineață.
- Metricool 30.12–01.01: AK 30.12 08:10 publicat (TikTok + Facebook); AA 17:12, AK 17:22 și 31.12 / 01.01 pe ambele branduri programate complet, toate PENDING. Producția e făcută până pe 01.01.2027.
- Metrici (`performanta/metrici/2026-12-30.json`, 20 de măsurători): 24 h pentru 29.12 — TikTok AK fierbătorul 749 / mouse-ul 720 (timp mediu 5 s / 7 s, For You 99–100 %); TikTok AA cuptorul 69 / cutiile de suc 96; Facebook AA 258 / 223, AK 216 / 153; Instagram AA 9 (skip 71 %) / 78 (skip 53 %). 72 h pentru 27.12 — TikTok AK fierul în bec 784 / 1+0 765; Facebook AK 213 / 3 (1+0 aproape fără distribuție); TikTok AA Ethernet 92 / valurile Marcel 87; Facebook AA 222 / 251; Instagram AA 153 / 136 (skip 32–35 %, timp mediu 13 s / 10 s).
- Concluzie: TikTok ATOMKIT rămâne stabil la 720–790; TikTok Atent Ales stă la 70–100. Instagram AA a scăzut puternic pe 29.12 (9 și 78 de vizualizări, skip 53–71 % vs ~35–43 % înainte) — posibil efect al erorilor/încărcării din 29.12; de urmărit la 72 h. Facebook rămâne rețeaua principală pe AA (200–260). `studio.py analiza`: țintă 5 000, 0/6.

## Rularea de 15:13 (30.12) — doar verificări, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 30.12–02.01: repostările 12:40 (YouTube 493667423, Threads 493667441) PUBLISHED; AK 30.12 08:10 publicat. AA 17:12, AK 17:22 și 31.12 / 01.01 pe ambele branduri programate complet, toate PENDING, nicio eroare nouă.
- „Mâine” (31.12) e complet pe ambele branduri; producția e făcută până pe 01.01.2027. 02.01 se produce când devine „mâine”. La 20:13: raportul de seară + reamintirea ElevenLabs.

## Rularea de 20:13 (30.12) — reparare Threads, raportul de seară; niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Eroare nouă: 30.12 17:12 AA (487888234, PrimulPermanent) — Threads „Media container not created by unknown cause” (IG/FB/YT/TikTok/Pinterest publicate). Repostat azi la 20:45 doar pe Threads: 494663002 (textul de Threads din `publicat/`, AI bifat).
- AK 30.12 17:22 publicat (TikTok + Facebook). 31.12 și 01.01 programate complet pe ambele branduri, toate PENDING.
- ElevenLabs: ~39 984 credite (estimare `studio.py buget`), resetare 2027-01-01 → reamintire trimisă azi.
- Raportul de seară trimis lui Mădălin. Următoarea rulare (00:13, 31.12): 01.01 e „mâine” și e complet; 02.01 se produce de la rularea care îl are drept „mâine” (05:13 pe 01.01) — sau mai devreme dacă AGENT_ZILNIC cere.
