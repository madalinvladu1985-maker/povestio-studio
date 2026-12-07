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
