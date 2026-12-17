# Plan rulare 17.12 — programul nou (2 clipuri/zi pe fiecare brand)
Orele (`ore_zilnice`): Atent Ales 08:16 priză + 17:35 cadou; ATOMKIT 08:01 (AKB33) + 17:00 (AKB34).

## Rularea de 05:13 (14.12) — Atent Ales 17.12 complet; ElevenLabs FĂRĂ CREDITE
- STOP.txt: nu există. Erori de publicare (13.12 17:00 → 14.12 05:30): doar Threads-ul știut al periei rotative (463376620 / 466530931). ATOMKIT: rețele neschimbate (tiktok, facebook), nicio eroare.
- 08:16 · `AA_20261217_0816_PrizaPatruFunctiiSedinta` — priza retractabilă ARG (argintie: 1 Schuko, USB-A, USB-C PD 20 W, wireless 15 W), v5, registru `reporter` („Ultima oră din sala de ședințe”), hook `cifra` „Masa asta ascunde patru funcții.”; voce Liviu Mihai; poze 1, 5, 0, 2, 1 + CTA 0. v1 respins („A doua” → „doa”) → v2 25,8 s, voce ok (1,0 după corectarea transcrierii „A4” = „a patra” în `compara_voce.py`). Metricool: principala 467035709 (IG/FB/YT/Threads, link produs), Pinterest 467035720, TikTok 467039141 cu _TT v1 direct (16,4 s, Pexels 10567193, hook `intrebare` „Câte încărcătoare stau pe masa de ședință?”, voce ok 1,0).
- 17:35 · `AA_20261217_1735_PlacaGhicesteRaftul` — MV86 placă și ondulator 4 în 1, registru `umor`, hook `ghiceste` „Ghicește câte aparate de păr sunt în cutia asta.”, buclă „Și buclele?”, final = ea desface cadoul + întrebare; voce Corina Ioana; fișierele de poze 1, 4, 6, 8 + Pexels 34848391, 6813255. v1: emoji din eticheta „INDICIU 😅” ieșea pătrat → v2 29,7 s, voce `de_ascultat` (0,928: „Ghicește” → „Ghecește”, „trepte” → „drepte”, „raft” → „raf”). v3 (reformulat) NU s-a randat: **ElevenLabs „quota_exceeded” — 10 credite rămase din 90 000**. Rămâne v2 (verdict de_ascultat, nu respins, la voce feminină). Metricool: principala 467042166 (link produs), Pinterest 467042189, TikTok 467042173 cu clipul de bază v2 (_TT nu s-a putut randa → spec-ul _TT scos din `clipuri/`, intrarea rămâne în `tiktok_scurt.py`).
- Voci: Liviu evită „A doua” (→ „doa”); Corina Ioana evită „Ghicește”/„ghicit” („Ghecește”), „trepte” după „drept”.
- **BLOCAT:** fără credite ElevenLabs nu se mai poate randa nimic. Estimarea din `studio.py buget` (~40 000) e greșită: soldul real nu se mai citește din 15.12 (`sold_elevenlabs.py` HTTP 401). Rămâne de făcut: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot ce urmează, după ce Mădălin reîncarcă creditele.

## Rularea de 00:13 (15.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (15.12 00:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Erori de publicare noi (14.12 08:00 → 15.12 00:15): niciuna (doar Threads-ul știut de la 14.12 12:40, 467257861). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat și neatins: Atent Ales 15, 16, 17.12 complete; ATOMKIT 15 și 16.12 complete. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și toate clipurile pentru 18.12.

## Rularea de 05:13 (15.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (15.12 05:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Postările din 14.12 17:22 (ATOMKIT) și 17:53 (Atent Ales): publicate pe toate rețelele, nicio eroare nouă. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: 15 și 16.12 complete pe ambele branduri; 17.12 complet doar pe Atent Ales. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12.
- Fără notificare la 05:13 (Mădălin anunțat pe 14.12 la 15:13 și 20:13, situația e neschimbată). Dacă la 15:13 azi creditele tot lipsesc, anunță-l: primul slot pierdut e ATOMKIT 17.12 08:01.

## Rularea de 10:13 (15.12) — tot blocat (ElevenLabs 0 credite); analiza făcută
- STOP.txt: nu există. Test ElevenLabs (15.12 10:13): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Postările de azi 08:35 (ATOMKIT) și 08:56 (Atent Ales): publicate pe toate rețelele, nicio eroare nouă. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: restul zilei de 15.12 și 16.12 complete pe ambele branduri; 17.12 complet doar pe Atent Ales. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12.
- Analiza 12–14.12 (43 de măsurători, 16–73 h): `performanta/metrici/2026-12-15.json`.
  - Facebook Atent Ales: prize 241 și 234; cadouri 101–217 (ondulatorul „De ce are trei tuburi?” 217 la 16 h, cel mai bun dintre cadourile din 12–14.12). Timp mediu 1–2 s.
  - Facebook, distribuție aproape zero: repostarea de 14.12 12:40 (butonul ON/OFF) 0 viz. la 21 h; AKB27 (14.12 08:20) 13; AKB25 (13.12 14:30) 4. Metricool le arată publicate; cauza nu e cunoscută.
  - TikTok: @atent.ales 63–82, @atentales (ATOMKIT) 601–716, timp mediu 3 s.
  - Testul TikTok scurt, intermediar (clipuri din decembrie, ultima măsurătoare ≥ 12 h): Atent Ales _TT mediana 69 (n=11) față de 81,5 la clipurile de bază (n=26); ATOMKIT _TT 673 (n=11) față de 672 (n=17). Fără câștig de vizualizări până acum; concluzia pe 18.12.
  - Instagram: 1–30 viz., skip 3 s 62–100 %. YouTube: date doar până pe 12.12 (61 / 49 / 12); 13.12 arată 0 și 14.12 lipsește din Metricool, probabil întârziere → neînregistrate.
  - Nicio schimbare de formulă: diferențele sunt prea mici, iar producția e oprită.
- Fără notificare la 10:13 (situația e neschimbată față de anunțurile din 14.12). La 15:13: dacă tot 0 credite, anunță-l (primul slot pierdut: ATOMKIT 17.12 08:01).

## Rularea de 15:13 (15.12) — tot blocat (ElevenLabs 0 credite); Mădălin anunțat
- STOP.txt: nu există. Test ElevenLabs (15.12 15:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Nicio eroare de publicare nouă (14.12 12:00 → 15.12 15:15; doar Threads-ul știut 467257861). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: azi 17:21 (Atent Ales) și 17:55 (ATOMKIT); 16.12 complet pe ambele branduri; 17.12 complet doar pe Atent Ales. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12.
- Notificare trimisă la 15:13, cum s-a stabilit la 10:13.

## Rularea de 20:13 (15.12) — tot blocat (ElevenLabs 0 credite); raport de seară trimis
- STOP.txt: nu există. Test ElevenLabs (15.12 20:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Eroare de publicare nouă: stylerul de azi 17:21 (466010321) a căzut pe Threads („Media container not created”); FB, IG și YouTube publicate. → Repostat doar pe Threads azi la 21:00 (469921777), media din release (`?v=2`). Dacă pică și asta, nu mai reposta. Restul postărilor de azi: publicate.
- ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: 16.12 complet pe ambele branduri; 17.12 complet doar pe Atent Ales. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12 (Atent Ales 08:45 + 17:13; ATOMKIT 08:28 + 17:47).
- Metricile din Metricool pentru 14.12 sunt identice cu cele de la 10:13 (nereîmprospătate) → neînregistrate din nou.

## Rularea de 00:13 (16.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (16.12 00:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Repostarea stylerului pe Threads (469921777, 15.12 21:00): publicată. Nicio eroare nouă pe 15.12. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: 16.12 complet pe ambele branduri; 17.12 complet doar pe Atent Ales. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12.
- Fără notificare la 00:13 (Mădălin anunțat pe 15.12 la 15:13 și 20:13, situația e neschimbată). La 10:13 azi, dacă tot 0 credite, anunță-l: e ultima zi în care se mai pot face clipurile ATOMKIT din 17.12.

## Rularea de 05:13 (16.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (16.12 05:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Nicio eroare de publicare nouă (15.12 17:00 → 16.12 05:15; doar Threads-ul știut 466010321, deja repostat cu succes). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: 16.12 complet pe ambele branduri; 17.12 complet doar pe Atent Ales. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12.
- Fără notificare la 05:13 (situația e neschimbată). La 10:13, dacă tot 0 credite, anunță-l: e ultima zi în care se mai pot face clipurile ATOMKIT din 17.12.

## Rularea de 10:13 (16.12) — tot blocat (ElevenLabs 0 credite); analiza făcută, Mădălin anunțat
- STOP.txt: nu există. Test ElevenLabs (16.12 10:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Eroare de publicare nouă: priza de azi 08:46 (466542139) a căzut pe Threads („Media container not created”); FB, IG, YouTube, Pinterest și TikTok publicate. → Repostată doar pe Threads azi la 12:40 (470740910), media din release (`?v=1`). Dacă pică și asta, nu mai reposta. ATOMKIT 08:24: publicat pe Facebook și TikTok.
- ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: azi 17:10 (ATOMKIT) și 17:52 (Atent Ales); 17.12 complet doar pe Atent Ales. Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12 (Atent Ales 08:45 + 17:13; ATOMKIT 08:28 + 17:47).
- Analiza 12–15.12 (43 de măsurători, 16–97 h): `performanta/metrici/2026-12-16.json`.
  - TikTok ATOMKIT: clipurile din 15.12 stau la 238 (25 h) și 246 (16 h), față de 672–712 la cele din 13–14.12 (AKB28 avea deja 601 la 16 h). Două clipuri, cauză necunoscută; de urmărit cu cele din 16.12.
  - Facebook: Atent Ales 200–234 la 5 din 7, dar priza albă din 15.12 08:56 are 3 (25 h), iar repostarea din 14.12 tot 0. ATOMKIT 117–194, cu AKB27 14 și AKB25 4.
  - TikTok Atent Ales 63–84. Instagram 3–24 viz., skip 3 s 67–100 %. YouTube (s-au completat 13–14.12): 2–76; cele mai bune ATK16 76, peria cald/rece 57, ondulatorul 42.
  - Nicio schimbare de formulă: producția e oprită, iar diferențele dintre hook-uri sunt mici. Concluzia testului TikTok scurt: pe 18.12.
- Notificare trimisă la 10:13. La 15:13: fără notificare dacă situația e neschimbată; la 20:13 intră în raportul de seară (ultima șansă pentru ATOMKIT 17.12 08:01 e rularea de 00:13).

## Rularea de 15:13 (16.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (16.12 15:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Repostarea prizei pe Threads (470740910, azi 12:40): publicată. Nicio eroare de publicare nouă. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: azi 17:10 (ATOMKIT) și 17:52 (Atent Ales); 17.12 complet doar pe Atent Ales (08:16, 17:35). Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12 (Atent Ales 08:45 + 17:13; ATOMKIT 08:28 + 17:47).
- Fără notificare la 15:13 (Mădălin anunțat azi la 10:13, situația e neschimbată). La 20:13: raportul de seară; ultima șansă pentru ATOMKIT 17.12 08:01 e rularea de 00:13.

## Rularea de 20:13 (16.12) — tot blocat (ElevenLabs 0 credite); raport de seară trimis
- STOP.txt: nu există. Test ElevenLabs (16.12 20:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Postările de azi 17:10 (ATOMKIT) și 17:52 (Atent Ales): publicate pe toate rețelele; nicio eroare nouă. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: 17.12 complet doar pe Atent Ales (08:16, 17:35). Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12 (Atent Ales 08:45 + 17:13; ATOMKIT 08:28 + 17:47).
- Metricile din 15.12 (TikTok, Facebook) sunt identice cu cele de la 10:13 → neînregistrate din nou.
- Ultima șansă pentru ATOMKIT 17.12 08:01: rularea de 00:13; pentru 17:00: rularea de 10:13. Clipurile din 18.12 08:28/08:45: cel târziu rularea de 00:13 din 18.12.

## Rularea de 00:13 (17.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (17.12 00:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: 17.12 complet doar pe Atent Ales (08:16, 17:35). Lipsă: ATOMKIT 17.12 (AKB33 08:01, AKB34 17:00) și tot 18.12 (Atent Ales 08:45 + 17:13; ATOMKIT 08:28 + 17:47).
- Fără notificare la 00:13 (Mădălin anunțat pe 16.12 la 10:13 și 20:13, situația e neschimbată). La 10:13, dacă tot 0 credite, anunță-l: după 17.12 17:35 nu mai e nimic programat pe niciun brand.

## Rularea de 05:13 (17.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (17.12 05:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou.
- Nicio eroare de publicare nouă pe 16.12 (doar Threads-ul știut 466542139, deja repostat cu succes). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Programat: azi 08:16 și 17:35 pe Atent Ales (toate rețelele). ATOMKIT: nimic programat; AKB33 (08:01) nu se mai poate face la timp, AKB34 (17:00) are ultima șansă la 10:13. Lipsă: tot 18.12 (Atent Ales 08:45 + 17:13; ATOMKIT 08:28 + 17:47).
- Fără notificare la 05:13 (Mădălin anunțat pe 16.12 la 10:13 și 20:13, situația e neschimbată). La 10:13, dacă tot 0 credite, anunță-l: după azi 17:35 nu mai e nimic programat pe niciun brand.

## Rularea de 10:13 (17.12) — tot blocat (ElevenLabs 0 credite); analiza făcută, Mădălin anunțat
- STOP.txt: nu există. Test ElevenLabs (17.12 10:14): `quota_exceeded`, 0 credite din 90 000 → nu s-a scris niciun spec nou. ATOMKIT 17.12 (AKB33, AKB34) se pierde.
- Erori de publicare noi, la priza de azi 08:16 (467035709): YouTube (cota zilnică „Video Uploads” a aplicației Metricool, project 352613795929) și Threads („Media container not created”). FB, IG, Pinterest și TikTok publicate. → Repostată doar pe YouTube azi la 12:10 (472429760) și doar pe Threads la 12:40 (472429780), cu media Metricool a postării vechi. La 15:13 verifică-le; dacă pică, nu mai reposta.
- ATOMKIT 16.12: publicat pe Facebook și TikTok la ambele ore. Rețele neschimbate (tiktok, facebook).
- Programat: azi 17:35 (Atent Ales, toate rețelele). După aceea NIMIC pe niciun brand. Lipsă: tot 18.12 (Atent Ales 08:45 + 17:13; ATOMKIT 08:28 + 17:47).
- Analiza 13–16.12 (35 de măsurători): `performanta/metrici/2026-12-17.json`.
  - **Facebook, dimineața vs seara (din 14.12, ambele branduri):** dimineața 0*, 3, 2 (Atent Ales) și 14, 118, 3 (ATOMKIT); seara 222, 215, 118 și 158, 197, 109. 5 din 6 clipuri de dimineață au ≤ 14 vizualizări, toate cele de seară ≥ 109. La ATOMKIT ambele ore au prize, deci nu e doar produsul. Dar pe 13.12 reelurile de la 08:30 și 09:00 au avut 192 și 235 → ora nu e dovedită drept cauză. (*repostare la 12:40.) Programul e cerut de Mădălin → nu s-a schimbat, i s-a semnalat.
  - **TikTok ATOMKIT:** scăderea se confirmă pe 4 clipuri la rând: 240, 248, 242, 252 (15–16.12), față de 635–720 la cele 11 _TT din 11–14.12. AKB29/30 au stat pe loc la 40–49 h. Cauză necunoscută.
  - **Testul TikTok scurt (provizoriu, concluzia pe 18.12):** ATOMKIT, _TT (15 clipuri, ~16 s) vs bază (12 clipuri 07–10.12, ~28 s): timp mediu 3,1 s vs 2,1 s (~19 % din clip vs ~7 %); vizualizări mediană 672 vs 674. Atent Ales: 72 (15 clipuri) vs 73,5 (12); timpul mediu nu e raportat. Adică se uită mai mult, dar nu aduce vizualizări în plus. Vizionări complete ~0 la ambele.
  - Instagram: 0–19 viz.; skip 3 s 67–100 %. YouTube fără cifre încă pentru 15–16.12.
  - Nicio schimbare de formulă: producția e oprită.
- Notificare trimisă la 10:13. La 15:13: fără notificare dacă situația e neschimbată și repostările au trecut; la 20:13: raportul de seară. Clipurile din 18.12 08:28/08:45: ultima șansă e rularea de 00:13.

## 17.12 după-amiaza — cererea lui Mădălin: flux nou + demo
- Vezi „FLUXUL NOU (17.12.2026)” în docs/AGENT_ZILNIC.md. Orele din 18.12 sunt în ferestrele 08:00–08:30 / 17:00–17:30.
- Demo: „Priza de 100 de ani”, 24,4 s, produs One ZA albă (MV72-ALB), `scripts/demo_istoria.py`. Nepublicat.
- Surse istorice: plugsocketmuseum.nl (brevetul DRP 489003 al lui Albert Büttner, valabil din 22.01.1926; două cleme de împământare; oamenii se curentau când scoteau ștecherul aparatelor mici, ca fierul de călcat) și en.wikipedia.org/wiki/Schuko. Nuanță: forma finală Schuko e atribuită de muzeu și lui Wilhelm Klement (Siemens-Schuckert).

## Rularea de 15:13 (17.12) — producția oprită: demo-ul așteaptă aprobarea; ElevenLabs tot 0 credite
- STOP.txt: nu există. Test ElevenLabs (17.12 15:14): `quota_exceeded`, 0 credite din 90 000. Conform „FLUXUL NOU (17.12.2026)”: nu s-a produs și nu s-a programat nimic.
- Repostările prizei de azi 08:16: YouTube (472429760, 12:10) publicată; Threads (472429780, 12:40) a căzut din nou („Media container not created”) → nu se mai repostează.
- Programat: azi 17:35 (Atent Ales, 6 rețele, PENDING). ATOMKIT: nimic programat (în pauză), rețele neschimbate (tiktok, facebook). 18.12: nimic pe niciun brand.
- Ca să existe clip pe 18.12 dimineața trebuie, până la rularea de 00:13, și aprobarea demo-ului, și creditele ElevenLabs. Mădălin a fost anunțat la 15:13.

## 17.12, după rularea de 15:13 — răspunsul lui Mădălin: „vreau clipuri și acolo”
- ATOMKIT iese din pauză: 2 clipuri/zi în formatul nou (18.12: 08:12 și 17:20). Încă lipsesc aprobarea demo-ului și creditele ElevenLabs → nimic produs încă.

## 17.12, ~18:50–19:15 — formatul APROBAT; 4 clipuri pentru 18.12 pregătite, lipsește doar vocea
- Scrise și previzualizate: AK 08:12 IST01 (USB, Bogdan Gamaleț), AA 08:22 (priza de 100 de ani, Daniel Mihai), AA 17:06 (aspiratorul, peria MV88, Gabriela), AK 17:20 IST02 (Tesla, Cristi Romana). Montaj testat cap-coadă cu voce simulată (24,8 s).
- ElevenLabs 19:00: tot 0 credite pe cheia din GitHub, deși Mădălin vede credite în cont → i s-a cerut să înlocuiască secretul ELEVENLABS_API_KEY. Nimic programat în Metricool încă.
