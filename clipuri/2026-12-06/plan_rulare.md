# Plan 06.12 (`studio.py buget 2026-12-06` → 3 clipuri: 08:00 prize · 13:00 cadou · 19:00 cadou; ~58 800 credite)

Registre (`studio.py registre 2026-12-06`): 08:00 `mit` · 13:00 `soapta` · 19:00 `intrebari`.
Voci (`studio.py voci 2026-12-06 casa-bucatarie-prize par-placi par-perii-stylere`): Liviu Mihai · Antonia · Stela → la 13:00 **Corina Capuccina** (Antonia a citit „atentaless.ru”, Stela „punct RAW” la CTA pe 01.12).

## Rularea de 10:13 (03.12)
- Analiza zilnică: `performanta/metrici/2026-12-03.json` (FB/IG/TikTok, 24/48/72 h). Concluzii mai jos.
- 08:00 prize (+TikTok) · `AA_20261206_0800_PrizaCinciFolosestiDoua` — priza încastrabilă ATOMKIT cu 1 priză, USB-C PD 20 W, USB-A și clapetă, neagră (folosită prima dată; poza 0 corespunde fișei). Registru `mit`, hook „Prelungitorul tău are cinci prize. Folosești două.” + piesa uitată = clapeta; avatar: patronul de firmă mică; voce Liviu Mihai.
- Perie ondulantă LCD 80–230 °C (pool cadouri): **NU o folosi** — pozele de pe site arată o perie de ÎNDREPTAT (1200 W, 14 trepte, placă ceramică), fișa spune perie ondulantă 60 W, 80–230 °C. Necesită revizuire (de spus lui Mădălin în raportul de seară).
- 13:00 cadou: placa și ondulatorul 4 în 1 (ultima dată 02.12), registru `soapta`, piesa uitată = comutatorul care schimbă plăcile (4 funcții); voce Corina Capuccina.
- Rezultat 08:00: v2, 51 s, voce Liviu Mihai `de_ascultat` (0,988). v1 respins: „Mit.” citit/transcris „Myth” (vocile masculine: evită „Mit.” singur în voce → „Se spune că…”; eticheta MIT rămâne pe ecran), „din blat are” → „blată re” (→ „din masă are”). „îți” rostit legat („birou-ți”) → `compara_voce.py`: `ti` = `iti`. Ilustrațiile au monitoare (FLUX ignoră „no monitors”); scena „Clapeta” arată biroul, nu clapeta (lăsat).
  - Metricool 452178599 (IG/FB/YT/Threads, text = stilul numerotat) + TikTok 452178620 (`intrebare_deschisa`) + Pinterest 452178652. IG `mit_adevar` + salvează, Threads `intrebare_sincera`, YT `cautare`.
- 13:00 cadou · `AA_20261206_1300_PlacaSearaPatruLucruri` — placa 4 în 1; registru `soapta`, hook „E seară. Casa e liniștită. Placa ei face patru lucruri. Ea folosește unul.”; piesa uitată = plăcile care se schimbă (comutator + blocare); avatar: soțul care nu știe ce să-i ia soției; voce Corina Capuccina.
  - v1 respins: „Al doilea” → „Alt”, „La Atent Ales alegem” → „Atenta”, „placa patru în unu” → „419” (p 0,49). v2: „Apoi.”, „Cadourile de la Atent Ales sunt alese…”, CTA „Alege placa cu patru coafuri pe AtentAles.ro.” → `de_ascultat` (0,917, doar cuvinte lipite în transcriere). 46 s. Scena PIESA UITATĂ arată un uscător + foarfecă, nu o placă (lăsat; ilustrație generică). Pe hook cardiganul e gri, nu lila.
  - Metricool 452178853 (IG/FB/YT/Threads) + Pinterest 452178871. Fără TikTok.
- Rămâne: **19:00 cadou (TikTok 17:00)** — registru `intrebari` (ghicitoarea a mers cel mai bine ieri), voce Stela/Antonia problematice la CTA → altă voce feminină (nu Corina Capuccina). Produs: styler 7 în 1, perie rotativă 4 în 1 sau perie rotundă (nu placa 4 în 1, nu cele din 04–05.12, NU peria ondulantă LCD).

## Analiza 03.12 (24 h = 02.12, 48 h = 01.12, 72 h = 30.11)
- Facebook: toate clipurile formulei („butonul / treapta / piesa uitată”) stau la 160–240 de vizualizări; niciunul n-a repetat cele 5 500 ale uscătorului. Cel mai bun: 02.12 17:00 peria „0, 1 sau 2?” (239). Priza 01.12 08:00 a avut 3 (postare cu problemă la distribuire pe FB).
- TikTok a crescut clar de la formula nouă + textul scurt cu întrebare: 93 (peria „0, 1 sau 2?”), 81 (priza „piesa din încărcător”), 78 (stylerul „butonul”), față de 3–35 înainte.
- Instagram: 08:00 și 12:30 ~110–130; slotul de seară (17:00 / 20:30) ~26–29 → 19:00 de urmărit.
- Decizie: formula rămâne; registrul `intrebari` (ghicitoarea „0, 1 sau 2?” / „A sau B?”) primește prioritate când `registre` îl dă (06.12 19:00). O singură variabilă schimbată pe zi.
- Notă: workflow-ul „Povestio catalog” a eșuat azi la 04:28 UTC (catalogul e din 02.12, ieri a mers). Nu blochează; dacă pică iar mâine, de spus în raportul de seară.

## Rularea de 15:13 (03.12)
- 04.12 și 05.12: toate 3 sloturile programate (verificat în Metricool). 06.12: 08:00 și 13:00 programate.
- 19:00 cadou (TikTok 17:00) · `AA_20261206_1900_StylerDouaIdentice` — styler 7 în 1 (ultima dată 03.12, difuzorul); registru `intrebari` (ghicitoarea), hook „În cutia stylerului sunt două piese care arată identic. De ce două?”; răspunsul/piesa uitată = cele 2 capete de ondulare, stânga și dreapta (din fișă); avatar: sora / prietena; voce **Corina Ioana** (Stela/Antonia problematice la CTA, Cristina Amza prea rară, Corina Capuccina la 13:00). Texte: TikTok `numar`+întrebare, IG `lista_emoji`, FB numerotat (formula), Threads `conversatie`, YT `cautare`.
- Rezultat 19:00: v1, 46,9 s, voce Corina Ioana `de_ascultat` (0,958; doar „ca” p 0,42 și cuvinte despărțite în transcriere). Cadre verificate: zona sigură OK, finalul studio cu poza 0. Ilustrația RĂSPUNS arată un singur cap de bucle (lăsat).
  - Metricool 452551031 (IG/FB/YT/Threads, text numerotat) + TikTok 452551049 (17:00) + Pinterest 452551060.
- **06.12: 3/3 programate.** 04.12 și 05.12: 3/3.

## Formatul nou v5 (Mădălin, 03.12 seara: „începe de dimineață cu noua structură”)
- Program nou (statistica Metricool): **10:00 priză v5 (+TikTok) · 13:00 cadou v4 (neschimbat) · 18:00 cadou v5 (+TikTok la 18:00)**.
- Clipurile vechi de la 08:00 și 19:00 au fost înlocuite în Metricool (aceleași postări, actualizate cu clipul nou și ora nouă); spec-urile lor sunt mutate în `anulate/2026-12-03_format_v5/`.
- 10:00 `AA_20261206_1000_PrizaCinciMufe` (priza cu capac glisant — în locul prizei cu 1 priză, ale cărei poze scriu „2 prize Schuko”; Liviu Mihai, 18,4 s): 453264763 + TikTok 453264789 + Pinterest 453264809 (?v=2).
- 18:00 `AA_20261206_1800_StylerDouaPiese` (styler 7 în 1, „Două piese par identice. Nu sunt.”, Corina Ioana, 16,8 s): 453264836 + TikTok 453264858 + Pinterest 453264873 (?v=2).

## Rularea de 10:13 (06.12)
- Atent Ales: 06.12 3/3 (10:00 publicat pe toate rețelele, inclusiv TikTok 7716098417650339094 și Pinterest; 13:00 și 18:00 „Pending”). 07.12 și 08.12 = campania ATOMKIT: ATK la 09/14/19 (IG/FB/YT + TikTok) există pe ambele zile. Nimic de produs pe Atent Ales.
- ATOMKIT (8595258): rețele = doar TikTok (nicio rețea nouă). 08.12 completat azi: AKB10 14:30 (456166841) și AKB11 20:30 (456167771) → 08.12 3/3.
- Metrici: `performanta/metrici/2026-12-06.json` (24 de măsurători: 05.12 la 24 h, 04.12 la 48 h, 03.12 la 72 h) + `performanta/metrici/atomkit_2026-12-06.json` (TikTok ATOMKIT). `studio.py analiza`: țintă 5 000, 0/6, dimensiunile tot neconcludente.
- **Test v5 vs v4, ziua 2 (05.12):**
  - IG skip în primele 3 s (`IGRE30`): v5 76,5 % (10:00 PrizaTelefonCapac) și 80,0 % (18:00 StylerTreaptaUnu) · v4 41,3 % (13:00 OndulatorMitCaldura) → **v4**.
  - IG timp mediu (`IGRE24`): v5 2,4 s / 3,7 s · v4 8,9 s → **v4**. IG vizualizări: v5 18 / 11 · v4 135.
  - FB timp mediu (`FBRE13`): v5 2 s / 1 s · v4 2 s → **v4**. FB vizualizări: v5 190 / 199 · v4 242.
  - TikTok: v5 80 (10:00), 92 (18:00), 78 (PrizaAscunsaMasa mutată la 13:00) — fără v4 pe TikTok.
  - Verdict ziua 2: **v4 3 – 0 v5**. Scor test: v5 0/2 (după ziua 1: v4 2–1). Programul obișnuit e suspendat 07–13.12 (campania), deci testul se încheie cu 06.12 (de măsurat la 10:13 pe 07.12); v5 nu mai poate ajunge la 5/7.
- **Instagram 04.12 la 48 h** rămâne mic pentru v5 (10:00: 13 viz.), dar v4 a urcat (13:00: 50) și placa v5 de la 18:00 a ajuns la 55. Nu e o scădere pe tot contul: v4 de pe 05.12 a avut 135 (cel mai bun IG din 3 zile). Clipurile v5 scurte (~18 s) sunt sărite în primele 3 s de 3 din 4 privitori pe IG.
- **ATOMKIT TikTok (cont separat @atentales):** AKB01 433 viz. (cel mai bun TikTok din ambele conturi), AKB02 252 — de 3–5 ori peste TikTok-ul Atent Ales (78–104).
