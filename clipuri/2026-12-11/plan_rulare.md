# Plan rulare 11.12 (ziua 5 a campaniei ATOMKIT pe Atent Ales)

## Rularea de 05:13 (07.12)
- Atent Ales: 07.12 și 08.12 = campania; ATK01–06 (09/14/19, IG/FB/YT + TikTok separat) există toate în Metricool. Nimic de produs.
- ATOMKIT (8595258): rețele = doar TikTok (nicio rețea nouă). 07–10.12: 3/3.
- **Pozele ONOFF și QIA s-au schimbat pe site pe 06.12 seara** (rem17-*, rem114-*); planșe reîmprospătate. OK[ONOFF] = [0, 1, 2, 3, 4, 7] (5 = „indicator luminos”, 6 = cote 190×60 / decupaj 160×55 — nu sunt în fișă); OK[QIA] = [0, 1, 3, 4, 5, 7] (2 = „15W”, 6 = „6 în 1”). În `campanie_atomkit.py` OK[QIA]/OK[ONOFF] au încă indicii vechi — clipurile campaniei sunt deja randate cu pozele vechi.
- 11.12 08:30 · `AK_20261211_0830_AKB18_PrizaAlbaBirouAlb` — QIA, hook `hai_sa_iti_arat` „Hai să-ți arăt o priză albă, pentru un birou alb.”; unghi: biroul/mobilierul alb (încastrată, Qi, 2 Schuko + 3 USB sub capac, corp 265 × 90 mm, birou/bucătărie albă/living). v1, 33,1 s, Bogdan. „respins” doar pentru „Qi” transcris „ci” (rostirea corectă) → `compara_voce.py`; `de_ascultat`. Metricool TikTok 457140381.
- 11.12 14:30 · `AK_20261211_1430_AKB19_CeScrieLaUsb` — ONOFF, hook `stiai_ca` „Știai că la o priză de blat contează și ce scrie la USB?”; unghi: citim fișa (USB-A 2 A la 5 V, USB-C, 2 Schuko 2400 W, 16 A, plastic negru, încastrat, doză, cablu 1,8 m). v1 respins („USB-A dau” → „adaug”), v2 respins („volți” → „volts”, „ștecher” → „ștechere”), v3 `de_ascultat`, 33 s. Metricool TikTok 457144283.
- compara_voce.py: „ci”=Qi, „șuco”=Schuko, „vați”=wați, „2A/16A” = amperi, „600 g” (transcriere).
- Rămâne: 11.12 20:30 AKB20 (hook `vrei`). Pe 11.12 campania are W1 (ATK13) și Z (ATK14, ATK15) → alt produs (ex. QI, ARG, CAPAC3 sau HDMI, dacă au trecut 2 zile; verifică pozele față de planșă).

## Rularea de 10:13 (07.12)
- 11.12 20:30 · `AK_20261211_2030_AKB20_BlatulLiberDupaGatit` — ZA (albă), hook `vrei` „Vrei ca blatul să rămână liber după gătit?”; unghi: blatul liber, pop-up coborât, 3 prize 2500 W, protecție la suprasarcină + termosiguranță, wireless 15 W, orificiu 120 mm. v1 36,9 s (prea lung) → v2 27,6 s; „respins” doar pentru „ZA” transcris „Xa” (v1, același text: „ZA”) → `compara_voce.py`. Bogdan. Metricool TikTok 457356300.
- 11.12 ATOMKIT: 3/3.

## Rularea de 15:13 (10.12) — fluxul nou: cadouri de Crăciun la 14:00 și 19:00 în locul ATK14 / ATK15
- 09:00 rămâne ATK13 (priza de dimineață, deja programată).
- 14:00 · `AA_20261211_1400_PerieRotativaDeCe` — MV88 perie rotativă 4 în 1, hook `vrei_sa_stii` „Vrei să știi de ce peria asta se rotește singură?”, structură întrebare → răspuns, final „trimite cuiva care…”; registru `intrebari`; voce Andreea; poze 0, 6, 2 + Pexels 5765774, 6235606. 25,9 s, voce `ok` (1,0). Metricool: principala 462400625, TikTok 462400659, Pinterest 462400699.
- 19:00 · `AA_20261211_1900_PlacaPatruCoafuri` — MV86 placă și ondulator 4 în 1, hook `uite` „Uite. Patru coafuri dintr-un singur aparat.”, structură „detaliul” (mecanismul de conversie), final = întrebare pentru comentarii; registru `prietena`; voce Corina Ioana; poze 1, 0, 4, 7 + Pexels 6032730. 25,6 s, voce `de_ascultat` (0,982; doar „creponat” transcris „creponati”). Metricool: principala 462409356, TikTok 462409388, Pinterest 462409409.
- Linkul produsului pus în textul principal și în pin (nu colecția).
- MV85 (ondulator triplu) sărit: din 8 poze doar 0 și 4 sunt fără promisiuni („perfecte”, „rezultate de salon”, înainte/după, „sănătos”, „sigur”, „rezultate rapide”).
- MV86: SKU-ul spune „ROZ”, dar pozele de pe site arată aparatul negru cu auriu → culoarea nu se menționează; de semnalat lui Mădălin.
- Workflow „verificare voce” a căzut o dată la `apt-get install ffmpeg` (infrastructură); rerulat, a trecut.
- Pentru 12.12 (14:00, 19:00 în locul ATK17/ATK18): produse posibile MV87 placa set cadou și MV12 styler (folosite pe 10.12 → 12.12 e la 2 zile), sau MV85 doar cu pozele 0 și 4 + Pexels. Hook-uri folosite: hai_sa_iti_arat, stiai_ca, vrei_sa_stii, uite → următoarele: ghiceste, numara_cu_mine, ce_nu_vezi, doi_intr_unul.

## Test TikTok scurt (_TT) — Mădălin, 11.12 ~00:15: „da” (7 zile, ambele branduri, doar TikTok)
- Motiv (Metricool): ATOMKIT TikTok 96–99 % For You, timp mediu 1–3 s din 25–31 s, vizionări complete ~0 → clipurile rămân la grupul de test (~650–730); Atent Ales TikTok 60–110 din 02.12 (500–580 pe 27–28.11, căderea pe 29–30.11, ziua cu ~10 postări).
- Cod: `scripts/tiktok_scurt.py` (nou), `render4` CTA fără voce, `fac_spec` (format_tiktok, poza_cta), verificări fără conflict bază/_TT, `compara_voce` „cii” = Qi. Reguli în AGENT_ZILNIC → „TEST TIKTOK SCURT”.
- 11.12, toate 6 postările TikTok au media _TT (restul rețelelor neschimbate):
  - 08:30 ATOMKIT AKB18_TT (16,2 s, hook Pexels 6804656 „Câte cabluri ai sub birou?”, voce de_ascultat — „Qi” transcris „cii”) → TikTok 463151838
  - 09:00 Atent Ales ATK13_TT v2 (17,8 s, 10567193 „Încă tragi cablul încărcătorului după tine?”; pozele W1 noi rem10-v3, OK 1/3/4, CTA pe poza 1) → 463151858
  - 14:00 Atent Ales peria_TT (17,1 s, 6813255 „Ghicește ce se rotește singur în cutia asta.”, ok) → 463148677
  - 14:30 ATOMKIT AKB19_TT (15,7 s, 3255274 „Câte telefoane se încarcă la o ședință?”, ok) → 463148718
  - 19:00 Atent Ales placa_TT (18,6 s, 5745613 „Câte coafuri încap într-un singur cadou?”, ok) → 463148697
  - 20:30 ATOMKIT AKB20_TT (15,8 s, 3444432 bucătărie goală — cadru nou verificat, „Blatul e liber. Unde sunt prizele?”, ok) → 463148749
- Cadre Pexels noi verificate: 3444432 (insulă de bucătărie goală, panoramare), 3444433 (chiuvetă/bucătărie), 3773488 (bucătărie, doar 3 cadre).
- ATK13: pozele produsului W1 de pe site s-au schimbat (rem10-v3-*); clipul de bază ATK13 (IG/FB/YT 09:00) e randat cu pozele vechi.
- Pentru 12.12: fiecare slot TikTok primește _TT la rulările următoare (AGENT_ZILNIC).

## Rularea de 10:13 (11.12) — analiza zilnică
- STOP.txt: nu există. Erori de publicare (10.12 18:00 → 11.12 10:30): niciuna pe 8391098 și 8595258. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Metrici înregistrate: `performanta/metrici/2026-12-11.json` (45 de măsurători: Atent Ales 08–10.12 pe TikTok/IG/FB; ATOMKIT AKB09–17 pe TikTok/FB). `studio.py analiza`: tot neconcludent; ținta 5 000: 0/6.
- Primele cadouri din fluxul nou (10.12): placa set cadou 14:00 → FB 137, TikTok 61, IG 11 (skip 3 s 80 %) la ~20 h; stylerul 19:00 → FB 108, TikTok 72, IG 0 (statistica IG încă neactualizată) la ~15 h. Deocamdată în banda obișnuită (FB ~200–240 la maturitate).
- **Anomalie Facebook confirmată (de raportat la 20:13):** Reels-urile de seară din 09.12 au rămas aproape la zero și la ~1,5 zile: Atent Ales 19:00 ATK09 = 4 viz., ATOMKIT 20:30 AKB14 = 6; în plus ATOMKIT 10.12 08:30 AKB15 = 4 viz. la 26 h (toate PUBLISHED). Clipurile vecine au 127–225. Posibil Reel nedistribuit / restricție Meta pe acele postări.
- TikTok ATOMKIT: 567–683 la maturitate (For You 97–99 %, timp mediu 1–3 s, vizionări complete ~0,005 %); AKB17 266 la 14 h. TikTok Atent Ales: 61–82. Primele _TT (11.12 08:30/09:00) încă fără date → comparația _TT începe la analiza din 12.12.

## Rularea de 15:13 (11.12) — doar verificare
- STOP.txt: nu există. Metricool (10.12 18:00 → 12.12): nicio eroare de publicare pe 8391098 și 8595258; postările de azi 09:00/14:00 (AA) și 08:30/14:30 (AK) sunt PUBLISHED.
- ATOMKIT: rețele neschimbate (tiktok, facebook).
- 12.12 complet pe ambele branduri (AA 09:00/14:00/19:00 principală + TikTok _TT + Pinterest la cadouri; AK 08:30/14:30/20:30 TikTok _TT + FB). 13.12 complet (inclusiv _TT).
- Nimic de produs: producția pentru 14.12 începe la rulările din 13.12 (după AGENT_ZILNIC).

## Rularea de 20:13 (11.12) — verificare + raportul de seară
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Eroare de publicare: 11.12 19:00 Atent Ales, placa 4 în 1 (462409356) — **Threads „Media container not created by unknown cause”** (FB/IG/YT reușite). Repostat doar pe Threads la 21:00, același media și text → 464314844.
- 12.12 complet pe ambele branduri: AA 09:00 ATK16 (455227608 + TikTok _TT 463376365), 14:00 placa set (463152098 + TikTok _TT 463374716 + Pinterest 463152124), 19:00 styler (463142262 + TikTok _TT 463374749 + Pinterest 463142306); AK 08:30/14:30/20:30 TikTok _TT (463374703, 463374726, 463377644) + FB (458195707, 458195727, 458195742).
- Nimic de produs (12.12 și 13.12 complete). Sold ElevenLabs estimat 44 658 (din soldul de pe 29.11 minus consum; verificarea reală dă 401), resetare 29.12.
- Notificare trimisă lui Mădălin.
