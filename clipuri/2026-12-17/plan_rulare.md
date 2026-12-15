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
