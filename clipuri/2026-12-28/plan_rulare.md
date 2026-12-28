# Plan rulare 28.12 — „istoria lucrurilor”
Orele 28.12 (`ore_zilnice`): AA 08:15 / 17:16, AK 08:03 / 17:05.

## Rularea de 10:13 (26.12) — Atent Ales 28.12 complet
- STOP.txt: nu există. ElevenLabs: randarea a mers (ultimul test `ok: true`, 25.12 22:14 UTC). ATOMKIT: rețele neschimbate (tiktok, facebook). Fără erori de publicare pe 26–27.12 (26.12 08:13 și 08:25 publicate pe toate rețelele).
- Spec: `scripts/istoria_spec_20261228.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261228` (alese: tel_caramida3 = tel_caramida2 decupat, ca să scoată un personaj din fundal care semăna cu o persoană publică; tel_noapte2, tel_azi1, par_masa2, par_ny1, par_azi1; tel_noapte1 și par_ny2 respinse pentru text).
- Personaje noi în `scripts/istoria.py`: `telefon` (telefonul-cărămidă), `placa` (placa de păr roz).
- Pozele prizei late (1400×1400) se pun în scene `card` (decupaj), nu `imagine` — `cadru()` taie pătratul la 9:16 și produsul nu încape.
- Randat de `istoria.yml` fără erori. Voce: potrivire 0,966 și 0,974; diferențe doar de transcriere („800”, „cămăș”). Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site în 3 scene + CTA.

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | ID-uri Metricool |
|---|---|---|---|---|---|---|
| Atent Ales 8391098 | 08:15 | AA_20261228_0815_TelefonCaramida | priză în blat ATOMKIT wireless Qi, 2 Schuko + 2 USB-A + USB-C, capac glisant (poze 1, 5, 2) | Cristi Romana | „Primul telefon mobil cântărea cât o cărămidă!” (DynaTAC: ~790 g, 30 min de vorbit, 10 ore de încărcat) | 486488065 (IG/FB/YT/Threads), 486488081 (TikTok), 486488094 (Pinterest) |
| Atent Ales 8391098 | 17:16 | AA_20261228_1716_ParulCalcat | placa de păr cu ecran LCD și set cadou (MV87; poze 3, 6, 0) | Corina Ioana | „Bunicile își călcau părul cu fierul de haine!” (New York, 1964) | 486488384, 486488396, 486488413 |

- Surse: en.wikipedia.org/wiki/DynaTAC, mobilephonemuseum.com/phone-detail/dynatac-8000x; designyoutrust.com (foto Glen Oaks, Queens, 23.12.1964), refinery29.com (fierul de haine pe masa de călcat, anii '60).
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964. Nu le repeta.
- Analiza 10:13: nicio metrică nouă de înregistrat — între 18 și 25.12 nu s-a publicat nimic (ElevenLabs fără credite); primele clipuri „istoria” au ieșit azi la 08:13/08:25, se măsoară la 24 h mâine. `studio.py analiza`: țintă 5 000, 0/6; mediane: hook `ghiceste` 686, `brand_atomkit` 631, Facebook 201.
- Următoarea rulare (15:13): ATOMKIT 28.12 (08:03 și 17:05) — `AK_20261228_<HHMM>_IST05/06_…`, voce masculină diferită (nu Cristi Romana, nu Daniel/Bogdan de pe 27.12 dacă se poate: Liviu Mihai), povești noi, priză ATOMKIT nefolosită pe 27–28.12 (nu retractabila 1 Schuko + wireless, nu blat 2 Schuko ON/OFF, nu blat Qi cu capac glisant; ex. priza încastrabilă Qi albă sau One Z negru mat).

## Rularea de 15:13 (26.12) — ATOMKIT 28.12 randat, NEPROGRAMAT (surse neverificate)
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (tiktok, facebook). Fără erori de publicare pe 25–26.12 (26.12 08:13 și 08:25 publicate pe toate rețelele).
- Spec: `scripts/istoria_spec_20261228_ak.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261228b` (alese: qi_energie1, qi_ingineri2, qi_azi1, toast_flip1, toast_burn1, toast_strite1, toast_azi1; toate fără text/logo).
- Produse respinse: One Z negru mat (poze cu texte ≠ fișă: „PD 20W”, „QC 3.0”, „WIFI”), încastrabila USB-C PD gri (pozele scriu „2 prize Schuko”, fișa = 1 priză), One IP65 albă (texte promoționale, touchscreen). Qi albă: poza 2 are „15W” (fișa nu dă puterea) → nefolosită.
- Randat de `istoria.yml` fără erori. Voce: potrivire 0,966 și 0,991; diferențe doar de transcriere („Q I”, „punct”). Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site în 3 scene + CTA.
- **De ce nu e programat:** WebFetch a fost refuzat la această rulare („permisiunea nu a primit răspuns la timp”), deci poveștile nu au putut fi citite în 2 surse. WebSearch a confirmat doar din titluri: „Qi (pronounced "Chee") … developed and licensed by the Wireless Power Consortium” (mouser.com) și engadget.com 2009 „Wireless power standard almost here, named Qi”; GE D-12 există (artsandculture.google.com). NEconfirmate prin lectură: „qi = energia care curge” și „primul prăjitor prăjea doar o parte / pâinea se întorcea cu mâna”.
- **Următoarea rulare (20:13):** citește en.wikipedia.org/wiki/Qi_(standard) + încă o sursă, en.wikipedia.org/wiki/Toaster + hagley.org/librarynews/history-making-toast. Dacă se confirmă: `python scripts/metricool_postare.py AK_20261228_0803_IST05_NumeChinezesc 1 08:03 --retele=tiktok,facebook` și `… AK_20261228_1705_IST06_PrajitorulPeOParte 1 17:05 --retele=tiktok,facebook` pe 8595258. Dacă nu se confirmă: corectezi textul (vocea și postările) și rerandezi cu v=2.

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | Stare |
|---|---|---|---|---|---|---|
| ATOMKIT 8595258 | 08:03 | AK_20261228_0803_IST05_NumeChinezesc | priză încastrabilă ATOMKIT wireless Qi, 2 Schuko + 2 USB-A + USB-C, albă (poze 3, 5, 0; CTA 1) | Liviu Mihai | „Încărcarea wireless are nume chinezesc!” (Qi = „ci”) | randat v1, neprogramat |
| ATOMKIT 8595258 | 17:05 | AK_20261228_1705_IST06_PrajitorulPeOParte | priză în blat ATOMKIT 3 prize + USB-A/USB-C 18 W, capac (poze 2, 1, 7; CTA 0) | Daniel Mihai | „Primul prăjitor de pâine prăjea doar o parte!” | randat v1, neprogramat |
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964, Qi = „ci”, prăjitorul pe o parte. Nu le repeta.

## Rularea de 20:13 (26.12) — ATOMKIT 28.12 PROGRAMAT
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok). Wikipedia blocată la WebFetch și acum; poveștile confirmate din alte surse citite:
  - Qi: anker.com (blog Qi: „'Qi' is a Chinese word that simply means 'energy flow' and is pronounced as 'chee.'”, „Developed by the Wireless Power Consortium”), smarthomegeeks.co.uk/what-is/qi-wireless-charging („the Chinese word for "energy flow"”), promate.net/blogs/blog/qi-wireless-charging, en.wikipedia.org/wiki/Wireless_Power_Consortium (pronunție „chee”).
  - Prăjitorul: worldatlas.com/history/who-invented-the-toaster.html (D-12 „could only toast one side … required manual flipping”; Strite „Minnesota mechanic”), en.wikipedia.org/wiki/Charles_Strite (pâine arsă la cantina fabricii; brevet 1921), thedailymeal.com/1542571/toaster-history-explained.
- Programat v1 pe 8595258: 08:03 IST05 → 487115610 (TikTok), 487115650 (Facebook); 17:05 IST06 → 487115679 (TikTok), 487115711 (Facebook).
- 27.12 și 28.12 complete pe ambele branduri. Următoarea rulare (00:13, 27.12): 29.12 Atent Ales (`python -m povestio.ore_zilnice 2026-12-29`), povești noi. Soldul real ElevenLabs necunoscut (`sold_elevenlabs.py` → 401); resetare 29.12 → reamintire în notificarea de 28.12 20:13.

## Rularea de 15:13 (28.12) — doar verificări, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 27–29.12: Atent Ales 28.12 și 29.12 complete (2 sloturi × principala/TikTok/Pinterest); ATOMKIT 28.12 și 29.12 complete (2 sloturi × TikTok/Facebook). Erori: Threads 27.12 08:20 (486085874) → deja repostat (487872524); YouTube 28.12 08:15 (486488065, cota zilnică Metricool) → deja repostat la 12:40 (489505738, PUBLISHED). Nicio eroare nouă.
- Producția e deja făcută până pe 01.01.2027 pe ambele branduri. Promptul rulării cere clipuri doar pentru ZIUA DE MÂINE (29.12, completă), deci rularea asta nu a scris 02.01: evită consumul de credite ElevenLabs cu 5 zile înainte și ține clipurile adaptabile dacă Mădălin trimite o modificare. Rulările următoare reiau producția când 02.01 devine „mâine” (rularea din 01.01) sau dacă apare o zi neacoperită.
- La 20:13: raportul de seară + reamintirea ElevenLabs (cerută de prompt pentru 28.12) + linkul colecției „Cadouri de Crăciun”.

## Rularea de 20:13 (28.12) — verificări + raportul de seară, niciun clip nou
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok).
- Metricool 28.12–01.01: 28.12 publicat integral pe ambele branduri (17:16 AA și 17:05 AK fără erori; YouTube 08:15 deja repostat la 12:40). 29.12–01.01 programate complet (AA: 2 sloturi × principala/TikTok/Pinterest; AK: 2 sloturi × TikTok/Facebook), toate PENDING, nicio eroare nouă.
- Producția rămâne făcută până pe 01.01.2027; 02.01 se produce când devine „mâine”.
- Colecția „Cadouri de Crăciun”: tot absentă din `catalog/atentales.json`. Fișele cadourilor încă scriu „cadou de Crăciun” după sărbători.
- ElevenLabs: sold real necitibil (`sold_elevenlabs.py` → 401); estimarea `studio.py buget` = 39 984, resetare 2027-01-01 (promptul spunea 29.12). Reamintire trimisă în raportul de seară.
- Raportul de seară trimis lui Mădălin.
