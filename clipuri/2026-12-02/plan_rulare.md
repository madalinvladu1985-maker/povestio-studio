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

## Rularea de 05:13 (01.12) — 02.12 COMPLET (4/4)
- 17:00 cadou (+TikTok) · `AA_20261202_1700_PerieCincisprezeceMinute` — perie rotundă cu aer cald, cu husă; registru `specialist` (`studio.py registre` dă acum 17:00 specialist, 20:30 mit), hook `cronometru` („Cincisprezece minute până pleci. Și părul e ud.”); avatar: femeia care își face singură cadou; voce Andreea; poze 2, 3, 4 (evitate 1 „direct acasă”, 6 „volum potrivit”, 7 înainte/după). v3, 48 s. Respins 2×: „Atent Ales adună” → „s-adună”; „La Atent Ales alegem” → „Atenta Ales” (Andreea) → „Le-am ales atent, ca să-ți fie ușor.” → ok. Metricool 448813802 (IG/FB/YT/Threads) + TikTok 448813817 + Pinterest 448813827.
- 20:30 prize · `AA_20261202_2030_PrizaMitBlatBucatarie` — priză în blat 2 Schuko + 2 USB-A + 1 USB-C, capac glisant (folosită prima dată); registru `mit`, hook `mit` („Mai multe prize înseamnă mai multă dezordine? Fals.”); avatar: cine își amenajează bucătăria; voce Bogdan Gamaleț; poze 2 (bucătărie), 5 (USB), 4 (capac închis); evitată 3 (laptop). v2, 41 s. Respins 1×: „ani buni” → „an buni” → „Rămâne pe blat mereu.”; „shuko” și „Nici un” erau doar transcriere → corectat `compara_voce.py`. Metricool 448814028 + Pinterest 448814044. Fără TikTok.
- Zona sigură: `fapte_scurte` lungi („2 prize Schuko · 2 USB-A + 1 USB-C · capac glisant”) ies din stânga (x≈86) la finalul studio → max. ~12 caractere pe fapt.
- Poze care NU corespund fișei (evită): perie ondulantă LCD 80–230 °C (pozele arată o perie de îndreptat 14 trepte, 1200 W), priză etanșă 1 priză + USB-C PD (pozele arată 2 Schuko + 2 USB-A pop-up). Ondulatorul triplu mermaid: doar poza 0 fără promisiuni (poza 4 arată 120 °C, sub plaja din fișă).
- Workflow randare: două push-uri la rând → al doilea pică la „Salvare manifeste” (conflict); re-run-ul re-randează tot și pică din nou → mai bine un push nou în `clipuri/`.
- Stiluri de descriere 17:00: TikTok `numar`, IG `contrast`, FB `mini_poveste`, Threads `intrebare_deschisa`, YT `cautare`. 20:30: IG `lista_emoji` (mit/adevăr), FB `contrast`, Threads `conversatie`, YT `numar`.
- Ilustrații: fal FLUX (ca la rulările precedente).

## REFĂCUT în sesiunea live cu Mădălin (01.12 după-amiază) — 3 clipuri, formula „butonul / piesa uitată”
- Clipurile vechi (PrelungitoareSala, PlacaMamaSeara, PerieCincisprezeceMinute, PrizaMitBlatBucatarie) → `anulate/2026-12-02/`; 20:30 pus pe draft în Metricool (449190883 + 449190903).
- 08:00 prize (+TikTok) · `AA_20261202_0800_PrizaPiesaUitata` — priza 3 prize + USB-A/USB-C 18 W, capac; hook „Încărcătorul tău are o piesă de care nu mai ai nevoie” (cubul alb); registru `sef_practic`; voce Daniel Mihai; v2 (v1 avea un laptop cu logo în ilustrație). Metricool 449229321 + TikTok 449229350 + Pinterest 449229413.
- 12:30 cadou · `AA_20261202_1230_PlacaTreaptaUitata` — placă și ondulator 4 în 1; hook „Placa de păr are o treaptă pe care aproape nimeni n-o folosește”; registru `specialist`; voce Corina Ioana („șuvițe” → „părul”, ea spune „șubițe”); v2. Metricool 449229464 + Pinterest 449229516.
- 17:00 cadou (+TikTok) · `AA_20261202_1700_PerieSetareaZero` — perie rotundă cu husă; ghicitoarea „Zero, unu sau doi?” (registru `intrebari`, varianta de explorare a formulei); voce Gabriela; v2 (v1: ilustrație neagră la TRIMITE; „n-o apasă” → „nu apasă”). Metricool 449229564 + TikTok 449229592 + Pinterest 449229623.
- Lecții: FLUX desenează laptopuri cu logo chiar cu „no computer” → pune în STIL „There are no computers, laptops, monitors, screens or brand logos anywhere”; „showing her phone screen to a friend” → imagine neagră (filtru) → evită.

## Rularea de 10:13 (02.12) — analiză, fără producție (03.12 e 3/3 în Metricool)
- Metricool verificat: 02.12 12:30 PlacaTreaptaUitata și 17:00 PerieSetareaZero (+TikTok, +Pinterest) programate; 20:30 rămâne draft (anulat). 03.12: 08:00 PrizaFirulDePrisos (+TikTok), 12:30 PerieCapulUitat, 17:00 StylerDifuzorSertar (+TikTok) — toate cu Pinterest, nu draft.
- Metrici înregistrate: `performanta/metrici/2026-12-02.json` (62 măsurători; 29.11 la 72 h, 30.11 la 48 h, 01.12 la 24 h). Ținta 5 000: 0/6. `analiza`: Facebook = rețeaua cu mediana cea mai mare (236); restul neconcludent.
- **Prima repetare a formulei** (01.12 17:00 StylerButonUitat, „butonul pe care nimeni nu-l apasă”): FB 200, IG 109 (4 aprecieri), **TikTok 72** — cel mai bun TikTok de la 29.11 (restul 3–31). N-a repetat cele 5 505 de pe FB ale UscatorButon (care a mai crescut doar cu ~20 în 24 h). PlacaSetSora (poveste, fără formulă): FB 167, IG 81.
- **De urmărit: dimineața pe Facebook.** Reels-urile postate la 07:00–08:30 au luat 3–6 viz. pe FB (30.11 07:01 = 6, 08:30 = 6; 01.12 08:02 = 3), cele de după 10:40 ~170–225. Excepție 29.11 07:30 = 308. Dacă 02.12 08:00 și 03.12 08:00 ies tot sub ~20 pe FB, la rularea de 10:13 de pe 04.12 mut priza (variabila `ora`) la 10:00–11:00 în `brand.json` → `program` și notez aici.
- Formula nu se schimbă azi: o singură repetare măsurată; așteptăm 02.12 (3 clipuri pe formulă) pentru comparație.
- Credite estimate pentru 03.12 (`studio.py buget`): 1 727.
