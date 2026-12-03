# Plan 04.12 (3 clipuri: 08:00 prize · 12:30 cadou · 17:00 cadou — programul din 01.12)

Voci (`studio.py voci 2026-12-04 casa-bucatarie-prize par-perii-stylere par-perii-stylere`): Bogdan Gamaleț · Cristina Amza → **Gabriela** (Cristina Amza vorbește rar: 626 caractere = 68 s) · Stela.
Registre (`studio.py registre`): 08:00 `poveste` · 12:30 `lista_rapida` · 17:00 `specialist`.

## Rularea de 15:13 (02.12)
- 08:00 prize (+TikTok) · `AA_20261204_0800_PrizaRaduCablul` — priză pop-up în mobilier, 2 Schuko + USB-A + USB-C + HDMI + LAN (ultima dată 30.11); registru `poveste` (Domnul Radu, ora 9, sala mică), hook `locul_uitat` („Masa domnului Radu ascunde un loc pe care nu-l folosește nimeni. Și un cablu pe care îl caută în fiecare dimineață.”); avatar: cel care amenajează sala; voce Bogdan Gamaleț. În voce fără „HDMI” și fără „ședință” → „mufă pentru ecran și mufă de internet”.
- 12:30 cadou · `AA_20261204_1230_OndulatorTreaptaMica` — ondulator triplu mermaid (folosit prima dată; doar poza 0 în finalul studio); registru `lista_rapida` (3 · 2 · 1), hook `treapta_uitata` („Ondulatorul tău are o treaptă pe care aproape nimeni n-o folosește. Și o piesă pe care n-o observi.”); piesa uitată = suportul metalic (din fișă); avatar: colega de birou (Secret Santa); voce Cristina Amza.
- Rămâne: **17:00 cadou (+TikTok)** — registru `specialist`, voce Stela; produs propus: styler 5 în 1 Coandă sau placa LCD cu set cadou (ultima dată 01.12). Nu ondulatorul triplu, nu peria rotativă / stylerul 7 în 1 (03.12), nu placa 4 în 1 / peria rotundă (02.12).

## Stare după rularea de 15:13 (02.12) — 04.12: 2/3 programate
- 08:00 PrizaRaduCablul (v4, 49 s, Bogdan Gamaleț): IG/FB/YT/Threads 451006992 + TikTok separat 451007022 + Pinterest 451007050. v1 respins: „șireturile” → „și returile”; v3: „ghem” → „gem” (p 0,58) → v4 „Ca lâna încâlcită.” = ok (`de_ascultat`: doar „și”). v1 avea fața lui Radu sub eticheta/titlul hook-ului → v2 cu „sits … in a wide shot … seen from a distance” (fața iese deasupra titlului; FLUX a pus monitoare generice, fără logo, în 2 scene — lăsate).
- 12:30 OndulatorTreaptaMica (v2, 52 s, **Gabriela**): IG/FB/YT/Threads 450995201 + Pinterest 450995231. v1 cu Cristina Amza = 68 s (vorbește foarte rar: ~9,6 caractere/s) → **Cristina Amza doar la texte de ~450 caractere**. Voce v2 `de_ascultat`; „2.” inventat de transcriere (p=0) la clipul-listă → corectat `compara_voce.py` (cifră în plus cu p<0,1 nu blochează).
- Text principal Metricool = stilul numerotat de Facebook (hook + 1/2/3 + piesa uitată + CTA), ≤ 500 caractere. TikTok 08:00 `mini_poveste` + întrebare; IG din spec 08:00 `lista_emoji`, 12:30 `salveaza`; Threads 08:00 `conversatie`, 12:30 `intrebare_deschisa`; YT `cautare`. La 17:00: TikTok altul decât mini_poveste (ex. `numar`), Threads altul decât intrebare_deschisa.
- Rămâne: 19:00 cadou (TikTok 17:00) — vezi „Programul nou” mai jos; produs: styler 5 în 1 Coandă sau placa LCD cu set cadou.

## Programul nou (Mădălin, 02.12 ~15:45)
- IG/FB/YT/Threads/Pinterest: **08:00 · 13:00 · 19:00**; TikTok: **08:00 și 17:00** (TikTok-ul de 17:00 = clipul cadou de 19:00).
- Mutat în Metricool: 02.12 PerieSetareaZero 17:00 → 19:00 (principala 451011026, Pinterest 451011049; TikTok rămâne 17:00); 03.12 PerieCapulUitat 12:30 → 13:00 (451011066 + 451011094); 03.12 StylerDifuzorSertar 17:00 → 19:00 (451011111 + 451011125; TikTok 450424938 rămâne 17:00); 04.12 OndulatorTreaptaMica 12:30 → 13:00 (451011145 + 451011172).
- Rămâne pentru 04.12: **19:00 cadou (TikTok la 17:00)** — fișier `AA_20261204_1900_…`, registru `specialist`, voce Stela.

## Rularea de 20:13 (02.12)
- 19:00 cadou (TikTok 17:00) · `AA_20261204_1900_PlacaButonulBlocat` — placa LCD cu set cadou (ultima dată 01.12); registru `specialist`, hook `buton_uitat` („Placa ta are un buton pe care aproape nimeni nu-l apasă. Și două clame care nu ies niciodată din cutie.”) — butonul = blocarea plăcilor, piesa uitată = cele 2 clame de secționare (din fișă); avatar: soțul care caută cadou pentru soție; voce **Corina Ioana** (nu Stela: „punct RAW” la CTA pe 01.12; ultima Corina Ioana 02.12).
- Respinse: perie ondulantă LCD 80230 — pozele de pe site arată o perie de ÎNDREPTAT (14 trepte, 1200 W, placă ceramică 65 × 130 mm) iar fișa spune perie ondulantă 80–230 °C, 60 W → nepotrivire, de semnalat lui Mădălin; ondulatorul afro — ar fi fost al doilea ondulator în aceeași zi (13:00 ondulatorul triplu).
- Rezultat: v3, 46 s, voce `de_ascultat` (0,971, nimic blocant). v1: scena PIESA UITATĂ ieșită complet neagră (FLUX, femeie cu clame în păr) + fața sub titlu la hook și la „1” → v2/v3: seed nou, scena clamelor fără personaj, camera pe partea de SUS a ilustrației (`de` [0.5, 0.4, 1.22]) — personajul coboară sub titlu; merge bine, de refolosit. Voce: „Țin” (p 0,09) → „Strâng”; „set cadou” → „ca dou” la CTA → CTA „Alege placa cu husă și clame pe AtentAles.ro.”
- Metricool: 451463288 (IG/FB/YT/Threads 19:00) + TikTok 451463320 (17:00, stil `numar`) + Pinterest 451463347. IG `contrast`, Threads `conversatie`, YT `cautare`. **04.12 COMPLET (3/3).**
- Atenție: push-urile din această rulare n-au pornit singure workflow-urile (randare / verificare voce) → pornite cu `gh api -X POST repos/…/actions/workflows/povestio.yml/dispatches -f ref=main` (și `voce.yml`). Pasul `sold_elevenlabs.py` dă 401 (cheia nu poate citi abonamentul) → soldul real nu se mai scrie; bugetul merge pe `sold_manual`.

## Rularea de 20:13 (03.12)
- Verificat în Metricool: 04.12 are 3/3 programate (08:00 451006992 + TikTok 451007022 + Pinterest 451007050; 13:00 451011145 + 451011172; 19:00 451463288 + TikTok 17:00 451463320 + Pinterest 451463347). 05.12 și 06.12 sunt deja făcute de rulările anterioare → nimic de produs în această rulare (regula: producție doar pentru ziua de mâine).
- Raportul de seară trimis lui Mădălin. Sold ElevenLabs estimat (sold_manual): ~56 600 credite; soldul real nu se poate citi (401 la `sold_elevenlabs.py`).

## Formatul nou v5 (Mădălin, 03.12 seara: „începe de dimineață cu noua structură”)
- Program nou (statistica Metricool): **10:00 priză v5 (+TikTok) · 13:00 cadou v4 (neschimbat) · 18:00 cadou v5 (+TikTok la 18:00)**.
- Clipurile vechi de la 08:00 și 19:00 au fost înlocuite în Metricool (aceleași postări, actualizate cu clipul nou și ora nouă); spec-urile lor sunt mutate în `anulate/2026-12-03_format_v5/`.
- 10:00 `AA_20261204_1000_PrizaAscunsaMasa` (priza pop-up, hook „ce nu se vede”, Bogdan Gamaleț, 18,4 s): Metricool 453263503 + TikTok 453263521 + Pinterest 453263542 (media ?v=3). v1 respins: „patruzeci” (doar transcriere → compara_voce) și „mufa asta lată” → „alată” → „mufa de jos”.
- 18:00 `AA_20261204_1800_PlacaNumaraCutia` (placa LCD, „numără cu mine”, Corina Ioana, 20,7 s): 453256600 + TikTok 453256772 + Pinterest 453256787 (?v=2).
