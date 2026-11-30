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
