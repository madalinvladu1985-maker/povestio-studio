# Plan rulare 08.12 (ziua 2 a campaniei ATOMKIT pe Atent Ales)

## Rularea de 10:13 (06.12)
- Atent Ales: campania ATK pe 08.12 la 09:00, 14:00, 19:00 există în Metricool (IG/FB/YT + TikTok). Nimic de produs.
- ATOMKIT (8595258): rețele = doar TikTok. AKB09 08:30 deja programat (456029085).
- 08.12 14:30 · `AK_20261208_1430_AKB10_CapaculRamaneJos` — priza Qi albă (QIA, prima dată pe brand), hook `uite_cum` „Uite cum încarci telefonul fără să ridici capacul.”; unghi: zona Qi rămâne accesibilă cu capacul jos + cablu 1,8 m cu ștecher european, noptieră/birou. v1, 27,9 s, Bogdan. Comparația a dat „respins” doar pentru „optzeci”→„80” (transcriere) → `compara_voce.py`: „80” = optzeci; apoi `de_ascultat`. Metricool TikTok 456166841.
- 08.12 20:30 · `AK_20261208_2030_AKB11_BlatGrosSauSubtire` — ATOMKIT One neagră, hook `avem` „Avem o priză care intră și în blat gros, și în blat subțire.”; unghi: grosimea blatului 8–60 mm, gaura de 125 mm + inelul de prindere, USB 5/9/12 V până la 18 W, cablu 1,5 m. v1 avea poza cu touchscreen: **pozele ONE de pe site au fost înlocuite azi-noapte** (catalogul nou: 02-…6-in-1, 05-…control-tactil), planșa din `catalog/poze/` are altă ordine. v2 doar cu pozele 0, 3 (home office), 4 (masă de conferințe); `de_ascultat`, 31 s. Metricool TikTok 456167771.
- 08.12 ATOMKIT: 3/3 programate. Următorul: AKB12 (09.12 08:30); hook următor după rotație: `hai_sa_iti_arat`.
- ATENȚIE la ONE/ONEA (și în `campanie_atomkit.py` OK): indicii pozelor nu mai corespund planșei; verifică URL-urile din spec (`imagine.url`) înainte de randare. ONEA: pozele de pe site arată corpul argintiu/negru, nu alb → n-am folosit-o.

## Rularea de 05:13 (08.12)
- STOP.txt: nu există.
- Atent Ales (8391098): campania ATK pe 08.12 și 09.12 (09:00, 14:00, 19:00; IG/FB/YT + TikTok separat) există toată în Metricool. Nimic de produs (campania 07–13.12).
- ATOMKIT (8595258): rețele = tiktok, facebook (nicio rețea nouă). 08.12 și 09.12: 3/3 pe TikTok + Facebook. Clipurile ATOMKIT sunt deja programate până pe 13.12 inclusiv; următorul: AKB27 (14.12 08:30).
- Nimic de produs sau de programat la această rulare.

## Rularea de 10:13 (08.12)
- STOP.txt: nu există.
- Atent Ales (8391098): campania ATK pe 08.12 (14:00, 19:00 rămase) și 09.12 (09:00, 14:00, 19:00) există în Metricool (IG/FB/YT + TikTok separat). Nimic de produs (campania 07–13.12).
- ATOMKIT (8595258): rețele = tiktok, facebook (nicio rețea nouă). 08.12 (14:30, 20:30) și 09.12 (3/3) pe TikTok + Facebook. Programat până pe 13.12 inclusiv; următorul: AKB27 (14.12 08:30).
- Metrici înregistrate: `performanta/metrici/2026-12-08.json` (34 de măsurători: AA 05.12 ~72 h, AA 06.12 ~48 h, ATK01–03 ~24 h, AKB01–08 TikTok + AKB08 Facebook). `studio.py analiza`: tot neconcludent; ținta 5 000: 0/6.
- Ce arată cifrele:
  - Campania ATK pe Atent Ales (07.12): Facebook 217–236 viz./clip (ca formula obișnuită), TikTok 54–80, Instagram slab (ATK01 22, ATK02 3 cu 0,8 s timp mediu, ATK03 2).
  - TikTok ATOMKIT (contul @atentales): 550–730 viz./clip la 1–3 zile (AKB01 727, AKB03 728, AKB04 708 cu 6 aprecieri + 1 distribuire), de ~7–8× peste TikTok Atent Ales (54–99). Vizionare completă 2–3 %. Hook-urile `stiai_ca` / `hai_sa_vedem` / `uite_cum` / `avem` / `vrei_sa` au rezultate apropiate → niciun tip nu iese în față; rotația continuă.
  - Facebook ATOMKIT: AKB08 125 viz. în ~15 h (prima postare FB pe brand), 3 s timp mediu.
  - Atent Ales înainte de campanie: placa „patru lucruri” (v4, 13:00) 119 IG / 9,3 s; ondulatorul „mit căldură” (v4) 135 IG / 8,9 s / 243 FB — v4 rămâne peste v5 pe Instagram.

## Rularea de 15:13 (08.12)
- STOP.txt: nu există.
- Atent Ales (8391098): campania ATK 08.12 19:00 și 09.12 (09:00, 14:00, 19:00) există în Metricool (IG/FB/YT + TikTok separat). Nimic de produs (campania 07–13.12).
- ATOMKIT (8595258): rețele = tiktok, facebook (nicio rețea nouă). 08.12 20:30 și 09.12 (08:30, 14:30, 20:30) pe TikTok + Facebook. Programat până pe 13.12 inclusiv; următorul: AKB27 (14.12 08:30).
- Nimic de produs sau de programat la această rulare.
## Corecție la cererea lui Mădălin (08.12, 15:35) — erori YouTube
- Singura eroare YouTube (04–08.12): ATK04 08.12 09:00 (455223062) — „Quota exceeded … Video Uploads per day” (cota aplicației Metricool la Google). FB și IG publicate. Repostat doar pe YouTube la 16:30 (459322655). 14:00 pe YouTube a trecut (cota resetată).
- Altă eroare găsită: 06.12 13:00 Facebook (placa „patru lucruri”, 452178853) — „The video was not uploaded.”
- 16:41: repostarea YouTube ATK04 publicată: https://www.youtube.com/shorts/g5Xacmrnzkc

## Rularea de 20:13 (08.12)
- STOP.txt: nu există.
- Atent Ales (8391098): campania ATK pe 09.12 (09:00 ATK07, 14:00 ATK08, 19:00 ATK09; IG/FB/YT + TikTok separat) există în Metricool. Nimic de produs (campania 07–13.12).
- ATOMKIT (8595258): rețele = tiktok, facebook (nicio rețea nouă). 08.12 20:30 și 09.12 (AKB12 08:30, AKB13 14:30, AKB14 20:30) pe TikTok + Facebook. Programat până pe 13.12 inclusiv; următorul: AKB27 (14.12 08:30).
- Erori de publicare (07.12 08:00 – 08.12 20:13): doar YouTube ATK04 (cota Metricool), deja repostat la 16:30 și publicat. Nimic nou.
- Raportul de seară trimis lui Mădălin. Sold ElevenLabs (estimat): 49 618 credite, resetare 29.12.
