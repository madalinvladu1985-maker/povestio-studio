# Plan 01.12 (formatul nou, 6 clipuri)

Vocile fixate la rularea de 15:13 din 30.11 (`studio.py voci 2026-12-01 casa-bucatarie-prize par-perii-stylere casa-bucatarie-prize par-placi casa-bucatarie-prize par-ondulatoare`):
- 08:00 prize · George `JBFqnCBsd6RMkjVDRZzb` · registru `lista_rapida` — priză în blat 2 Schuko + 3 USB, buton ON/OFF (`AA_20261201_0800_PrizaTreiSemne`)
- 10:30 cadou · Charlotte `XB0fDUnXU5powFXDhCwa` · registru `mit` — styler 5 în 1 Coandă negru-auriu
- 13:00 prize · Will `bIHbv24MWmeRgasZH58o` · registru `umor`
- 15:30 cadou · Alice `Xb7hH8MSUJpSbSDYk0k2` · registru `scrisoare`
- 18:00 prize · Adam `pNInz6obpgDQGcFmaJgB` · registru `intrebari`
- 20:30 cadou · Corina `gbLy9ep70G3JW53cTzFC` · registru `soapta`

Produse folosite pe 30.11 (nu le repeta pe 01.12): perie rotundă cu husă, styler 7 în 1, perie rotativă, priză wireless Qi cu capac, priză retractabilă în mobilier (1 Schuko), priză pop-up HDMI.
Ilustrații: Figma fără credite până la 01.12 00:00 UTC → fal FLUX cu `titlu_cutie`.

## Stare după rularea de 15:13 (30.11)
- Programate (Atent Ales 8391098, 5 rețele + Pinterest), ambele verificate în zona sigură și la voce:
  - 08:00 PrizaTreiSemne — priză în blat 2 Schuko + 3 USB, buton ON/OFF; George; hook `lista` („Trei semne că masa ta de lucru cere altă priză.”); voce ok din prima. Metricool 447746493 / Pinterest 447746528.
  - 10:30 StylerMitRomantic — styler 5 în 1 Coandă negru-auriu (poze 0, 1, 4, 5; evitate 2 „90°” și 7 „60.000 rot/min”, care nu sunt în fișă); Charlotte; hook `mit` („Un cadou practic nu poate fi romantic? Fals.”); refăcut 1× pentru voce („cinci în unu” → „cu cinci accesorii”). Metricool 447753408 / Pinterest 447753442.
- Motor: titlurile lungi cu casetă ieșeau cu ~13 px din zona sigură → `planse.titlu` limitează textul la 780 px cu casetă (800 fără). Ambele clipuri rerandate (vocea din cache, fără credite în plus).
- `scripts/metricool_postare.py` refăcut pentru formatul actual al spec-ului: `python scripts/metricool_postare.py <id> <v>`.
- Rămân pentru rulările următoare: 13:00 (prize, Will, `umor`), 15:30 (cadou, Alice, `scrisoare`), 18:00 (prize, Adam, `intrebari`), 20:30 (cadou, Corina, `soapta`). Hook-uri folosite: `lista`, `mit` → alege altele. Cadouri rămase bune pentru 01.12: placa LCD cu set cadou, ondulatorul afro (verifică pozele), placa+ondulator 4 în 1 cilindru 36 mm.

## PROGRAM NOU (Mădălin, 30.11 ~17:30) — înlocuiește planul de 6 clipuri de mai sus
- **4 clipuri/zi: 08:00 prize · 12:30 cadou · 17:00 cadou · 20:30 prize.** TikTok DOAR la 08:00 și 17:00 (postare TikTok separată, cu text scurt, propriu); la 12:30 și 20:30 doar Instagram, Facebook, YouTube, Threads + Pinterest.
- Ce e deja programat pentru 01.12:
  - 08:00 PrizaTreiSemne: postare IG/FB/YT/Threads 447945857 + TikTok separat 447945903 („Câte din astea 3 sunt pe biroul tău acum?”) + Pinterest 447746528.
  - **17:00** StylerMitRomantic (spec-ul rămâne cu id-ul `..._1030_...`, ca să nu se rerandeze): IG/FB/YT/Threads 447945759 + TikTok separat 447945815 + Pinterest 447945788.
- Rămân: **12:30 cadou** (fără TikTok) și **20:30 prize** (fără TikTok). Cadouri bune rămase: placa LCD cu set cadou, ondulatorul afro (verifică pozele), placa+ondulator 4 în 1 cilindru 36 mm.
- **Voci românești native** (din 30.11 seara, `brand.json`): bărbați Daniel Mihai, Bogdan Gamaleț, Liviu Mihai, Cristi Romana; femei Corina Ioana, Andreea, Gabriela, Cristina Amza, Corina Capuccina, Stela, Antonia. Toate pe `eleven_multilingual_v2`. Rulează din nou `studio.py voci` pentru 12:30 și 20:30.

## Stare după rularea de 20:13 (30.11) — 01.12 COMPLET (4/4)
- 12:30 cadou · `AA_20261201_1230_PlacaSetSora` — placa cu ecran LCD și set cadou; registru `poveste`, hook `scena` („Ajunul Crăciunului. Ana desface cutia de la sora ei. Și tace.”); voce Corina Capuccina; poze 4, 7, 1 (evitate „Păr neted direct acasă”, „căldură uniformă”). Voce ok (v2). Metricool 448242111 + Pinterest 448242137. Fără TikTok.
- 20:30 prize · `AA_20261201_2030_PrizaPatruIncarcatoare` — priză pop-up 5 în 1 One Z negru mat; registru `umor`, hook `cifra` („Pe biroul meu sunt patru încărcătoare.”); voce Liviu Mihai; poze 7, 3, 4 (evitate PD 20W / QC 3.0, protecție copii, stropire — nu sunt în fișă). Voce: respins 1× („Apeși”→„Apește”, „wați”, „Nu mai”→„Numai”) → reformulat, ok (v3). Metricool 448242164 + Pinterest 448242195. Fără TikTok.
- Lecții: FLUX a desenat logo Apple pe laptop → în prompturi fără laptop („no computer on the desk”); fața personajului ieșea sub titlu → „head at the vertical center… well below the empty top third” + camera de 1.12; semnele întrebării la `efect_poz` [780,760] ating coloana TikTok → [690,760].
- Liviu Mihai: evită „Apeși” la început de propoziție, „nu mai” (citit „numai”), „wați”.

## Rularea de 10:13 (01.12) — analiză, fără producție (01.12 și 02.12 sunt 4/4 în Metricool)
- Metricool verificat: 01.12 12:30/17:00/20:30 și 02.12 08:00/12:30/17:00/20:30 programate (principala + TikTok la 08:00/17:00 + Pinterest).
- Metrici înregistrate: `performanta/metrici/2026-12-01.json` (40 măsurători; 28.11 la 72 h, 29.11 la 48 h, 30.11 la 24 h). Ținta 5 000: 0/6.
- **TikTok s-a prăbușit:** 28.11 ~490–570 viz./clip → 29.11 după-amiază ~150–170 → de la 29.11 seara și tot 30.11: 2–29 viz./clip (cu 7–10 postări/zi). Trecerea la 2 TikTok/zi (din 01.12) e corectă; urmărește dacă 01.12 08:00 și 17:00 își revin. De pus în raportul de 20:13.
- Instagram 30.11 (24 h): cele mai văzute — UscatorButon 128 (hook „butonul uitat”, listă numerotată), PerieRotundaMama 111 (hook „mama nu cere”); slabe — StylerScrisoare 6, PerieMama 7, CadouPerieRotativa 8, PrizaSedinta 10. Skip-rate mare (>80 %) la StylerScrisoare și PrizaSedinta2Min → deschiderea nu reține.

## Sesiune live cu Mădălin (01.12, ~12:45) — FORMULA CÂȘTIGĂTOARE + 3 clipuri/zi
- Analiza: `AA_20261130_1200_UscatorButon` („Uscătorul tău are un buton pe care aproape nimeni nu-l apasă”) = **5.485+ viz. pe Facebook Reels** (restul ~200), și primul pe Instagram (128 viz., 7 aprecieri). TikTok tot 2–30/clip. Ce l-a făcut să meargă: obiect pe care îl ai deja + „butonul/piesa uitată” (curiozitate), sfaturi utile oricui, produsul doar la final, cerere de trimitere, text numerotat 1/2/3.
- Mădălin: refaci tot (inclusiv azi) pe această formulă; **3 clipuri/zi pe toate rețelele, TikTok 2**; analiză zilnică și acord să schimb hook-ul/prezentarea după date; produsele rămân prize + cele 9 cadouri (fără uscător).
- Program nou: 08:00 prize (+TikTok) · 12:30 cadou · 17:00 cadou (+TikTok) — `brand.json` → `program`.
- 01.12: 17:00 → `AA_20261201_1700_StylerButonUitat` (styler 5 în 1 Coandă, voce Corina Ioana după ce Antonia a spus „atentaless.ru” și Stela „punct RAW”; v4, 46 s, voce ok). Metricool 449244763 (IG/FB/YT/Threads) + TikTok 449244809 + Pinterest 449244840. 20:30 PrizaPatruIncarcatoare anulată (Metricool: draft 449190773 + 449190799). Specurile vechi în `anulate/2026-12-01/`.
- Postarea principală Metricool folosește textul `instagram` pentru IG/FB/YT/Threads → `texte.instagram` = stilul numerotat al câștigătorului (≤ 500 caractere pentru Threads).
## Rularea de 15:13 (01.12) — nimic de produs
- Programul activ e cel din 01.12 (3 clipuri/zi, `brand.json` → `program`), care înlocuiește cele 4 din promptul programat.
- Metricool verificat: 01.12 17:00 StylerButonUitat (principala + TikTok + Pinterest) programat; 20:30 rămâne draft (anulat). 02.12: 08:00 PrizaPiesaUitata, 12:30 PlacaTreaptaUitata, 17:00 PerieSetareaZero — toate 3/3 programate (TikTok la 08:00 și 17:00). 02.12 20:30 rămâne draft (anulat).
- Clipurile pentru 03.12 le fac rulările de după miezul nopții (producția se face doar pentru ziua de mâine).

## Rularea de 20:13 (01.12) — nimic de produs, raport trimis
- Metricool verificat: 02.12 08:00 PrizaPiesaUitata, 12:30 PlacaTreaptaUitata, 17:00 PerieSetareaZero — 3/3 programate (nu draft), TikTok la 08:00 și 17:00, Pinterest la toate. 01.12 20:30 și 02.12 20:30 rămân draft (anulate).
- Metricile pentru postările din 01.12 încă nu apar în Metricool; ultimele date: 30.11 (UscatorButon 5 485 viz. FB).
- Sold ElevenLabs estimat (`studio.py buget`): ~65 087 credite, resetare 29.12. Colecția „Cadouri de Crăciun” încă nu e în catalog.
- 03.12 se face la rulările de după miezul nopții.
