
## Rularea de 10:13 (07.12)
- **Pozele QI s-au schimbat pe site** (rem12-*): planșă reîmprospătată; OK[QI] = [0, 1, 2, 3, 4, 5, 6] (7 = 430/280/100 mm + decupaj 267×70, nu sunt în fișă → NU). Clipul campaniei ATK10 (10.12) e randat cu pozele vechi.
- 12.12 08:30 · `AK_20261212_0830_AKB21_TreiIncaperiOPriza` — QI, hook `hai_sa_vedem` „Hai să vedem aceeași priză în trei încăperi.”; unghi: birou de acasă / blat bucătărie (blender) / masa de ședințe, capac glisant, 2400 W, 1,8 m. v1, 34 s, Bogdan, `de_ascultat`. Metricool TikTok 457359690.
- Rămâne: 12.12 14:30 AKB22 (hook `uite_cum`), 20:30 AKB23. Campania 12.12: ONE (ATK16), QIA (ATK17), HDMI (ATK18). Pe ATOMKIT: 11.12 QIA, ONOFF, ZA; 12.12 QI → candidați: W1, Z, CAPAC3, ARG (verifică pozele față de planșă).

## Rularea de 15:13 (07.12)
- Atent Ales: campania ATK pe 07.12 19:00 și 08.12 09:00/14:00/19:00 există în Metricool (IG/FB/YT + TikTok). Nimic de produs.
- ATOMKIT (8595258): rețele = doar TikTok (neschimbat).
- 12.12 14:30 · `AK_20261212_1430_AKB22_LocPeNoptiera` — W1 (1 Schuko + 2 USB-A + wireless), hook `uite_cum` „Uite cum faci loc pe noptieră.”; unghi: noptieră/veioză, 16 A, protecție pentru copii. Pozele W1 noi pe site: doar 1, 3, 4, 5 fără text din afara fișei. v1 respins („căști ai” → „căștia”), v2 OK, 27 s. Metricool TikTok 457737020.
- 12.12 20:30 · `AK_20261212_2030_AKB23_PrizaPentruReceptie` — HDMI/LAN pop-up, hook `avem` „Avem o priză pentru biroul de la recepție.”; unghi: recepție, ramă din aluminiu (~1 kg), protecție la supratensiune, conținutul cutiei. v1 `de_ascultat` doar „un”, 27,7 s. Metricool TikTok 457737075.
- 12.12 ATOMKIT: 3/3. Următorul: AKB24 (13.12 08:30), hook `hai_sa_iti_arat`.

## Rularea de 00:13 (11.12) — cadourile de Crăciun la 14:00 și 19:00 în locul ATK17 / ATK18
- Metricool: fără erori de publicare în ultimele ~12 h (8391098, 8595258). ATOMKIT: rețele neschimbate (tiktok, facebook); 12.12 și 13.12 complete (3/3).
- 09:00 rămâne ATK16 (priza de dimineață, deja programată).
- 14:00 · `AA_20261212_1400_PlacaCeNuVeziInPoza` — MV87 placa LCD cu set cadou, hook `ce_nu_vezi` „Ce nu vezi în poză? Cât de late sunt plăcile.”, structură „detaliul ascuns”, buclă „Iar în cutie?”, final recapitulare + sub brad; registru `soapta`; voce Corina Capuccina; poze 0, 6, 3 + Pexels 5970308 (cutie de cadou), 6308497 (brad cu lumini). v1 respins („o sută pe patruzeci” → „140”, „late”), v2 respins („late” în CTA), v3 `de_ascultat` dar „cadou” citit „ca două” în CTA → v4 CTA „Alege setul ei de Crăciun pe AtentAles.ro.”, 27,8 s, `de_ascultat` după corecția din `compara_voce.py` („atentaales” = transcriere). Metricool: principala 463152098, TikTok 463152115, Pinterest 463152124.
- 19:00 · `AA_20261212_1900_StylerGhicestePeria` — MV12 styler 7 în 1, hook `ghiceste` „Ghicește care perie e pentru volum.”, structură întrebare → răspuns, buclă „Și ce reglezi?”, final = dăruirea (revine la hook); registru `intrebari`; voce Gabriela; poze 6, 3, 7, 1 + Pexels 5842581 (cadou dat lângă brad). v1, 26,8 s, `de_ascultat`. Metricool: principala 463142262, TikTok 463142280, Pinterest 463142306.
- Randarea din 22:24Z a reușit (MP4 în release), dar commit-ul manifestelor botului a căzut la rebase (în paralel cu sesiunea _TT) → manifestele scrise de agent din spec.
- Lecție Corina Capuccina: evită „late” la final de grup („lati/lat”), „cadou” după „set” („ca două”), cifrele de tip „o sută pe patruzeci și cinci”.
- **Testul TikTok scurt (_TT) pentru 12.12 NU e făcut** (09:00 ATK16, 14:00, 19:00 pe Atent Ales; AKB21–23 pe ATOMKIT): postările TikTok au acum clipul de bază. Rularea următoare face _TT-urile (prioritar sloturile cele mai apropiate).
- Pentru 13.12 (14:00/19:00 în locul ATK20/ATK21): produse permise MV88 peria rotativă și MV86 placa 4 în 1 (folosite 11.12) sau MV85 (doar pozele 0 și 4); nu MV87/MV12. Hook-uri folosite: hai_sa_iti_arat, stiai_ca, vrei_sa_stii, uite, ce_nu_vezi, ghiceste → următoarele: numara_cu_mine, doi_intr_unul.

## Rularea de 05:13 (11.12) — testul TikTok scurt (_TT) pentru 12.12
- Metricool: fără erori de publicare (10.12 12:00 → 11.12 06:00) pe 8391098 și 8595258. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Toate 6 postările TikTok din 12.12 au media _TT (`updateScheduledPost`, textul _TT; IG/FB/YT/Threads/Pinterest neschimbate):
  - 08:30 ATOMKIT AKB21_TT (17,9 s, Pexels 3444433 chiuvetă, „Unde pui priza lângă chiuvetă?”, voce ok) → TikTok 463374703
  - 09:00 Atent Ales ATK16_TT v2 (16,5 s, 3773488 bucătărie/insulă, „Vezi priza de pe insula asta? Nici noi.”, ok) → 463376365
  - 14:00 Atent Ales placa set _TT (16,4 s, 3402213 cadou ținut în mâini, „Numără cu mine ce e în cadoul ei.”, ok) → 463374716
  - 14:30 ATOMKIT AKB22_TT (16,4 s, 10567193, „Câte cabluri ai pe noptieră în seara asta?”, ok) → 463374726
  - 19:00 Atent Ales styler _TT (18,1 s, 34848391 brad + cadouri, „Trei aparate de păr sub brad? Sau unul singur?”, ok) → 463374749
  - 20:30 ATOMKIT AKB23_TT v2 (15,9 s, 6804656 cabluri, „Și sub biroul tău arată așa?”; v1 respins „recepție” → „recepții”) → 463377644
- **ATENȚIE — ONE albă (ATK16):** pozele de pe site ale prizei ONE albă arată „6 în 1 priză cilindrică”, touchscreen, USB-A + USB-C 2,1 A, „115/250W”, „protecție stropire” și „MAI MODERN-MAI FRUMOS” — nu corespund fișei (3 prize 2500 W, 2 USB 18 W). Clipul de bază ATK16 (12.12 09:00, IG/FB/YT 455227608) e randat din campanie cu pozele 0, 3 („mai modern-mai frumos”), 2, 5. _TT folosește doar pozele 0 și 5. De raportat lui Mădălin la 20:13 (decizia lui: păstrăm ATK16 de bază sau îl înlocuim).
- Randarea d956a6a: „Salvare manifeste” a căzut (push-ul meu în paralel) → rerandat automat de randarea următoare. Pasul „Sold credite ElevenLabs” a dat **HTTP 401 Unauthorized** (randarea vocii a mers) — soldul din `publicat/elevenlabs.json` poate fi vechi; de verificat cheia.

## Rularea de 00:13 (12.12) — doar verificare
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (tiktok, facebook).
- 12.12 și 13.12 complete pe ambele branduri (AA 09:00 ATK + TikTok _TT, 14:00/19:00 cadouri principală + TikTok _TT + Pinterest; AK 08:30/14:30/20:30 TikTok _TT + FB).
- Eroare: și repostarea Threads din 11.12 21:00 (464314844, placa 4 în 1) a căzut — „Media container not created by unknown cause” (a doua oară, același fișier Metricool). Încercarea a 3-a: doar Threads, 12.12 11:00, media încărcată din nou din release (MP4 GitHub `?v=1`) → 464585275. Dacă și asta cade, nu mai repostez; de raportat la 20:13.
- Nimic de produs: producția pentru 14.12 începe la rulările din 13.12.

## Rularea de 05:13 (12.12) — doar verificare
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (tiktok, facebook).
- 12.12 și 13.12 complete pe ambele branduri; nicio eroare nouă de publicare (doar cele două Threads deja știute ale plăcii 4 în 1; repostarea 464585275 e programată azi la 11:00).
- Nimic de produs: mâine (13.12) e complet; producția pentru 14.12 începe la rulările din 13.12.

## Rularea de 10:13 (12.12) — analiza zilnică
- STOP.txt: nu există. Erori de publicare (11.12 → 12.12 10:20): niciuna nouă pe 8391098 și 8595258 (doar Threads-urile știute ale plăcii 4 în 1; repostarea 464585275 e programată azi la 11:00). ATOMKIT: rețele neschimbate (tiktok, facebook).
- 13.12 complet pe ambele branduri; nimic de produs (producția pentru 14.12 începe la rulările din 13.12).
- Metrici înregistrate: `performanta/metrici/2026-12-12.json` (45 de măsurători: Atent Ales 09–11.12 TikTok/IG/FB; ATOMKIT AKB12–20 TikTok/FB). `studio.py analiza`: tot neconcludent; ținta 5 000: 0/6.
- **Test TikTok scurt (_TT), primele date (11.12, 15–24 h):** ATOMKIT _TT 622 / 649 / 325 (la 15 h) vs clipurile de bază 569–684; timp mediu 2–3 s (bază 1–2 s); vizionări complete 0,009–0,02 % (bază 0,003–0,016 %); For You 99–100 %. Atent Ales _TT 61 / 72 / 63 vs bază 62–85. Deocamdată fără creștere de vizualizări, doar timp mediu puțin mai bun pe ATOMKIT; testul continuă până pe 17.12.
- Cadouri 11.12 pe Facebook: peria rotativă 191, placa 4 în 1 201 la ~17–22 h (peste cadourile din 10.12: 114/141). Instagram rămâne foarte slab (1–12 viz., skip 3 s 67–100 %).
- **Anomalie Facebook, încă un caz:** Atent Ales 11.12 09:00 (ATK13, priza wireless compactă) = 2 viz. la 27 h, PUBLISHED. Lista: ATK09 (09.12 19:00) 5, AKB14 (09.12 20:30) 6, AKB15 (10.12 08:30) 4, ATK13 (11.12 09:00) 2. De raportat la 20:13.

## Rularea de 15:13 (12.12) — doar verificare
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Publicate azi fără erori: AA 09:00 (ATK16 IG/FB/YT + TikTok _TT), 14:00 placa set (IG/FB/YT/Threads, TikTok _TT, Pinterest); AK 08:30 și 14:30 (TikTok _TT + FB). Pending corect: AA 19:00 (principala, TikTok _TT, Pinterest), AK 20:30 (TikTok _TT + FB).
- 13.12 complet pe ambele branduri (AA 09:00/14:00/19:00, AK 08:30/14:30/20:30, toate TikTok-urile cu _TT).
- **A treia încercare Threads pentru placa 4 în 1 (464585275, 11:00) a căzut din nou** — „Media container not created by unknown cause”. Nu mai repostez; de raportat la 20:13.
- Nimic de produs: producția pentru 14.12 începe la rulările din 13.12.

## Rularea de 20:13 (12.12) — verificare + raportul de seară
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Azi publicate fără erori noi: AA 19:00 (IG/FB/YT/Threads, TikTok _TT, Pinterest). AK 20:30 (TikTok _TT + FB) pending corect.
- 13.12 complet: Atent Ales 09:00 ATK19 (IG/FB/YT 455226519 + TikTok _TT 463580803), 14:00 placa 4 în 1 (463377604, TikTok _TT 463580838, Pin 463377628), 19:00 peria rotativă (463376620, TikTok _TT 463580931, Pin 463376650); ATOMKIT AKB24/25/26 la 08:30/14:30/20:30 (TikTok _TT + FB).
- Nimic de produs: producția pentru 14.12 (program nou: AA 08:00 priză + 17:53 cadou; AK 08:20 + 17:22) începe la rulările din 13.12.
- Raport trimis lui Mădălin (sold ElevenLabs estimat 44 658, cheia API dă 401; Threads placa 4 în 1 căzut de 3 ori; poze ONE albă / priză încastrabilă neagră ≠ fișă; anomalia Facebook; linkul colecției „Cadouri de Crăciun”).
