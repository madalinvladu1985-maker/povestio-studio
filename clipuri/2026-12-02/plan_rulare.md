# Plan 02.12 (4 clipuri: 08:00 prize · 12:30 cadou · 17:00 cadou · 20:30 prize)

Voci (`studio.py voci 2026-12-02 casa-bucatarie-prize par-placi par-perii-stylere casa-bucatarie-prize`): Cristi Romana · Cristina Amza · Andreea · Bogdan Gamaleț.
Registre (`studio.py registre`): 08:00 `umor` · 12:30 `soapta` · 17:00 `mit` · 20:30 `poveste`.

## Rularea de 00:13 (01.12)
- 08:00 prize · `AA_20261202_0800_PrizaPrelungitoareSala` — priză în blat 3 prize + USB-A/USB-C 18 W, capac de protecție; registru `umor`, hook `intreb_comentariu` („Câte prelungitoare ai sub masa din sala mare?”); voce Cristi Romana; poze 5, 1, 2 (evitate 6 „2 porturi USB-A” — fișa spune 1 USB-A — și 7 cu dimensiuni care nu sunt în fișă). Emoji scos din titlul de pe ecran (fontul nu-l desenează → pătrat).
- 12:30 cadou · `AA_20261202_1230_PlacaMamaSeara` — placă și ondulator 4 în 1, tub 36 mm; registru `soapta`, hook `nu_cere` („Mama nu cere nimic de Crăciun.”); poze 1, 5, 7 (evitate 2 „rapidă… în doar câteva minute”, 3/4 „volum”, 6 „reduce arderea / keratin”).
  - Cristina Amza vorbește foarte rar: clipul a ieșit 71 s → text scurtat și voce schimbată pe **Corina Ioana** (43 s). Cristina Amza: doar texte scurte (~400 caractere) sau deloc.
- Workflow-ul de randare: `scripts/sold_elevenlabs.py` primește 401 de la ElevenLabs (cheia nu are dreptul `user_read`?) → soldul nu se mai actualizează automat; două rulări paralele dau conflict la commit-ul manifestelor (se rezolvă la push-ul următor).
- Rămân: 17:00 cadou (TikTok, registru `mit`, Andreea) și 20:30 prize (registru `poveste`, Bogdan Gamaleț). Cadouri încă bune: perie rotativă 4 în 1 (folosită ultima dată pe 30.11), perie rotundă cu husă (30.11). Ondulatorul afro: aproape toate pozele au promisiuni („perfecte”, „înainte/după”) → evită.

## Stare după rularea de 00:13 (01.12) — 02.12: 2/4 programate
- 08:00 PrizaPrelungitoareSala (v3, 41 s): IG/FB/YT/Threads 448568850 + TikTok separat 448568871 + Pinterest 448568896. Voce ok (potrivire 1.0).
- 12:30 PlacaMamaSeara (v2, 43 s, Corina Ioana): IG/FB/YT/Threads 448569111 + Pinterest 448569129. Fără TikTok. Voce ok.
- Zona sigură verificată pe câte 6 cadre la ambele.
- Stiluri de descriere folosite: 08:00 TikTok `fraza_unica`, IG `lista_emoji`, FB `mini_poveste`, Threads `intrebare_deschisa`, YT `cautare`; 12:30 IG `salveaza`, FB `contrast`, Threads `conversatie`, YT `numar`. La 17:00 alege altele pe fiecare rețea.
- Vocea pentru 17:00: Andreea (nu Corina Ioana, folosită la 12:30).
