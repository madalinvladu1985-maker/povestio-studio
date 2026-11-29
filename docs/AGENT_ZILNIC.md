# Agentul zilnic Povestio — Atent Ales (10 clipuri/zi din 30.11, publicare automată)

Autorizare dată de Mădălin pe 27.11.2026, în chat: agentul creează și **publică fără aprobarea lui** clipurile pe conturile Atent Ales din Metricool, până când el spune „stop” sau trimite o modificare. Pe 29.11 a aprobat trecerea la **10 clipuri pe zi, 35–45 s, stilul mixt**, cu producția făcută **cu o zi înainte**.

## Orele de publicare (Europe/Bucharest), din 30.11
07:00 · 08:30 · 10:00 · 11:30 · 13:00 · 14:00 · 15:30 · 17:00 · 18:30 · 20:30 (ultimul rămâne 20:30, cererea lui Mădălin).
- **Prize încorporabile (voce masculină): 08:30, 13:00, 18:30.** Restul de 7 sloturi: **cadouri de Crăciun (voce feminină)**. Lista exactă și tipul fiecărui slot: `python studio.py buget <data>` (câmpul `tip`: `prize` / `cadou`).
- Pe 29.11 au fost 7 clipuri (07:30, 11:00, 14:30, 17:00, 18:45, 19:30, 20:30).

## Mixul zilnic: cadouri de Crăciun + prize (cerut de Mădălin pe 29.11)
- **Cadouri (7/zi)**: produsele din `catalog/pool_cadouri.txt` (primele 16 din colecția „Cadouri de Crăciun”; până primești linkul colecției, lista de rezervă din fișier). Doar produse roz (verifici pe planșa de poze), fără trimmer. Nu repeta un produs mai devreme de 2 zile; în aceeași zi, 7 produse diferite.
  - Hook-uri despre **cadoul pentru cei dragi**: de ce ar bucura-o, ce îi ușurează dimineața, cadoul care nu ajunge în sertar, cum alegi pentru mama / sora / soția / prietena / colega.
- **Prize (3/zi)**: colecția `casa-bucatarie-prize` (15 produse ATOMKIT). Hook-uri despre **dezordinea de cabluri din birouri, săli de ședință și laboratoare de informatică**: prelungitoarele de sub masă, laptopul descărcat în ședință, cablurile pe jos în sala de calculatoare, biroul care arată neprofesionist în fața clientului. Pot apărea și bucătăria sau acasă, dar cel puțin 2 din 3 pe zi sunt pe birou / ședință / laborator.
- **Avatarul clientului** (scrie-l în `varianta.avatar`), rotit:
  - cadouri: fiul / fiica care caută cadou pentru mama; soțul care nu știe ce să-i ia soției; sora sau prietena; colega de birou (Secret Santa); femeia care își face un cadou ei;
  - prize: administratorul de birou; patronul de firmă mică; profesorul sau administratorul laboratorului de informatică; cel care amenajează sala de ședințe; omul care lucrează de acasă.
- **Unghiul de marketing** (scrie-l în `varianta.unghi`), altul la fiecare clip din zi: educativ („cum alegi”), mit vs adevăr, greșeala, înainte / după, emoția momentului (deschiderea cadoului), problemă–soluție, cifra concretă din fișă, comparația din viața de zi cu zi, întrebarea pentru comentarii, lista „3 lucruri”.
- **Branding în fiecare clip**: o propoziție scurtă, spusă natural înainte de CTA, despre ce face Atent Ales: „La Atent Ales alegem produsele cu grijă, ca tu să nu pierzi timp căutând.”, „Atent Ales adună lucruri practice pentru casă și birou.”, „Le-am ales atent, ca să fie ușor de dăruit.” Variază formularea; fără superlative și fără promisiuni.
- **Educație + brand**: clipul învață ceva util (cum alegi, cum folosești, ce să verifici), apoi produsul apare ca exemplu, nu ca reclamă.
- **Cuvinte simple**, pentru oricine: fără termeni tehnici neexplicați („USB-C” e în regulă, dar spune la ce folosește), fără englezisme, propoziții scurte. Dacă un copil de 12 ani n-ar înțelege, reformulează.
- **Clipuri de referință din nișă**: la prima rulare a fiecărei săptămâni (luni), caută 2–3 clipuri recente care merg bine pe nișa „cadouri de Crăciun pentru ea” și pe nișa „organizare birou / cable management” (WebSearch pe TikTok / YouTube Shorts), notează în `verificari/referinte_<data>.md` hook-ul, ritmul și ce se poate prelua (fără să copiezi texte, imagini sau muzică).
- **Elemente de impact**: tăieturi la 2–4 s, etichete care apar odată cu cuvântul spus, `efect` la hook și la revenirea la hook; sunetul de hook rămâne activ din `brand.json`.

## Producția cu o zi înainte (din 29.11)
- Agentul rulează de **5 ori pe zi** (00:13, 05:13, 10:13, 15:13, 20:13). Fiecare rulare face **cel mult 2 clipuri pentru ziua următoare** (randare + verificare + programare în Metricool la ora slotului). Astfel cele 10 clipuri de mâine sunt gata și programate până seara, iar ziua de azi nu depinde de limita Claude.
- Dacă ziua de azi are sloturi încă neprogramate (o zi anterioară n-a fost terminată), rulările le completează întâi pe acelea, cât ora slotului e încă în viitor.
- Analiza performanței (`studio.py analiza` + metrici Metricool) se face doar la rularea de 10:13.

## Limite de lucru (abonamentul Claude al lui Mădălin: fereastră de 5 ore + limită săptămânală)
- Rulările sunt la 5 ore distanță, ca fiecare să prindă o fereastră nouă.
- Fiecare rulare e **reluabilă**: face doar ce lipsește. Ordinea de verificare:
  1. ce sloturi ale zilei sunt deja programate în Metricool (`getScheduledPosts`, blogId 8391098) → nu le atinge;
  2. ce spec-uri există deja în `clipuri/<data>/` și au manifest `gata_de_programat` în `publicat/` → doar programează-le;
  3. ce spec-uri există fără manifest → așteaptă randarea, apoi programează;
  4. abia apoi scrie spec-uri noi pentru sloturile rămase.
- Lucrează pe rând, slot cu slot: scrie spec → push → următorul. Așa, dacă limita se termină la jumătate, ce s-a făcut nu se pierde și rularea următoare continuă de acolo.
- Un slot a cărui oră a trecut nu se mai programează; clipul lui se mută la următorul slot liber (sau la 07:00 a doua zi).
- Economisește: nu reciti fișiere mari (catalogul se filtrează cu `python -c`), verifică vizual doar 3 cadre pe clip, nu rerandă decât dacă e o eroare reală, analiza se face doar în prima rulare a zilei.

## Bugetul de credite de voce (toată luna)
- **Numărul de clipuri pe zi: 10, coboară automat (minimum 3) doar dacă nu ajung creditele.** Soldul pornește de la cele 77 000 de credite spuse de Mădălin pe 29.11 (`brand.json` → `voce.sold_manual`), minus consumul de atunci. Mădălin trece pe ElevenLabs Creator când se apropie finalul creditelor; atunci actualizează `sold_manual`. `python studio.py buget <data>` întoarce `numar_clipuri` și `sloturi` (ora, `tip`, `caractere_voce`). Fă exact atâtea clipuri, la orele acelea, și scrie numărul în `clipuri/<data>/numar_clipuri.txt`.
- Numărul scade automat când creditele rămase nu ajung pentru clipuri de lungimea stilului aprobat, sau când ziua precedentă n-a fost terminată (semn că s-a atins limita Claude). Nu scădea sub 3 și nu scurta clipurile sub ținta primită.
- Regula de mix al vocilor se aplică pe numărul real de clipuri (`python studio.py voci <data> <categoriile zilei>`): la 3 clipuri, minimum câte o voce de fiecare gen.
- Rulează `python studio.py buget <data>`: dă pentru fiecare slot `caractere_voce` (țintă aleatorie, calculată din soldul real ElevenLabs până la resetare, cu 10% rezervă).
- Scrie vocea clipului cât mai aproape de țintă (±10%) și pune `"tinta_caractere_voce": <valoarea>` în spec; `verifica` respinge clipul dacă depășește ținta cu peste 15%.
- Clipurile scurte (sub ~300 caractere) au 4 scene (hook, problemă, funcții, CTA); cele lungi 5 scene. Durata variază aleatoriu de la o zi la alta, nu scade spre sfârșitul lunii.
- Soldul real e scris automat de workflow în `publicat/elevenlabs.json` după fiecare randare.

## Pași la fiecare rulare
0. Verifică în Metricool (`getScheduledPosts`, blogId 8391098) ce sloturi ale zilei au deja o postare programată și nu le dubla. Fă clipuri doar pentru sloturile libere (de ex. pe 27.11 slotul de 07:30 e deja ocupat de clipul uscătorului).
1. `git pull` în repo `madalinvladu1985-maker/povestio-studio`.
2. Catalog: `catalog/atentales.json` (actualizat zilnic de workflow-ul „Povestio catalog”; pentru reîmprospătare, scrie data în `catalog/cerere.txt` și fă push).
3. Analiză: rulează `python studio.py analiza` și citește `performanta/strategie.json` (vezi `docs/AGENT_ANALIZA.md`). Dacă există metrici noi în Metricool pentru clipurile publicate acum 24 h / 72 h, înregistrează-le întâi.
4. Pentru fiecare slot liber al zilei următoare: dacă `tip` = `prize`, alege un produs `disponibil` din `casa-bucatarie-prize`; dacă `tip` = `cadou`, din `catalog/pool_cadouri.txt` (vezi „Mixul zilnic”). Nu repeta produsul folosit în ultimele 2 zile (vezi `clipuri/`). Rezervările din `clipuri/<data>/plan_rulare.md` se respectă (de ex. 30.11 17:00 = peria rotativă, voce Lily).
5. Pentru fiecare clip scrie un spec v4 (`versiune_motor: 4`) în `clipuri/<data>/AA_<data>_<HHMM>_<Nume>.json`.
   **STILUL STANDARD (aprobat de Mădălin pe 27.11): „poveste ilustrată în mișcare” + discursul educativ.** Model obligatoriu: `clipuri/demo/AA_DEMO_20261127_PerieIndreptat.json`. Vizual ca în clipul de referință @klastep (analizat în `verificari/ref_7711755734429469974/`): un singur personaj într-o singură poveste, ilustrații 2D care se mișcă (cameră + mici animații), etichete-card, pași numerotați, final cu brandul. Discursul rămâne al nostru: hook pe frică, greșeli/sfaturi, produsul doar la final, CTA legat de sfat, logo.
   - **Durată 35–45 s**: 6 scene + încheierea cu logo (automată). Vocea ~470–620 de caractere (respectă `tinta_caractere_voce` din `studio.py buget`).
   - **Forma textului vorbit (aprobată de Mădălin pe 29.11, după clipul @masina.explicata; analiza în `verificari/ref_7710226138517212448/`).** Formatul vizual (scene, ilustrații, etichete, final „studio”) rămâne cel de mai jos; se schimbă doar ce spune vocea:
     - Vorbești direct cu privitorul („tu”), ca un specialist calm, nu ca o reclamă. Propoziții de 4–10 cuvinte; o idee pe propoziție; punct în loc de virgulă unde vrei pauză. Cuvântul-cheie stă singur: „Cu aer.”, „Aer rece.”, „Niciodată.”.
     - **Hook (scena 1, prima propoziție ≤ 12 cuvinte)**: un obiect sau un moment concret + miza (ce pierde, ce greșește sau ce nu știe): „Fantele astea de pe styler nu sunt de decor.”, „Cadoul tău pentru ea poate ajunge în sertar din prima săptămână.” Imediat după, **bucla deschisă**: „Fac două lucruri. Iar pe al doilea aproape nimeni nu-l știe.” Tipul de hook se rotește din biblioteca din documentul „Ghidul vocii și hook-urilor” (nu e de decor · toată lumea face invers · în mijlocul acțiunii · recunoaștere · butonul uitat · mit vs adevăr · cifra concretă · greșeala); fiecare clip din zi are alt tip; „greșeala”/frica explicită cel mult o dată pe zi; „Atenție” niciodată la două clipuri la rând.
     - **Corpul**: „Primul.” + faptul + de ce (cu o comparație din casă: „ca apa pe dosul unei linguri”, „ca un prăjitor de pâine”) + miza concretă dacă faci invers („O singură șuviță groasă și bucla nu se mai prinde.”). Vocea NU mai spune „Pasul unu / Sfatul doi / Regula trei” — numerotarea rămâne doar pe ecran (etichetele „PASUL 1”, „1”, „2” rămân).
     - **Al doilea hook, la mijloc**: o întrebare scurtă care redeschide curiozitatea înainte de partea cea mai interesantă: „Dar știi cu ce?”, „Și partea care o va surprinde?”, „Iar aici e capcana.” Apoi **plata buclei**: „al doilea lucru” promis în hook.
     - **Ultima scenă dinaintea CTA-ului revine la hook** (reia cuvintele lui) și cere distribuirea sau salvarea, ca o închidere de cerc: „Trimite asta cuiva care crede că e de decor.”, „Ca darul tău să nu ajungă în sertar din prima săptămână.”
     - Fără superlative și fără cifre pe care nu le putem dovedi („majoritatea”, „toată lumea greșește”) în afara formulelor retorice din hook; despre produs, doar fapte din fișă; produsul ca nume apare abia în a doua jumătate.
     - `python studio.py verifica` respinge (din 30.11): hook cu prima propoziție peste 12 cuvinte și „Pasul unu / Sfatul doi…” în voce; avertizează la propoziții de peste 18 cuvinte, lipsa întrebării de la mijloc și lipsa revenirii la hook.
     - Exemplu complet (peria rotativă, 30.11 17:00): `scripts/clipuri_compacte/AA_20261130_1700.py`; exemple de text: `scripts/clipuri_compacte/AA_DEMO_20261129_StylerCoanda.py`, `AA_DEMO_20261129_CadouStyler.py`.
   - **STILUL VIZUAL MIXT (cerut de Mădălin pe 29.11, aplicat de la clipul de 17:00 din 29.11)** — înlocuiește ilustrațiile ca fundal principal:
     - **Hook animat fal.ai** (1 pe clip, cât timp există credit în fal.ai — Mădălin a încărcat 20 $ ca să fie consumați): în scena 1 pui `"video_ai": {"imagine": "<scena în engleză, fotorealist, fără text/logo>", "miscare": "<ce se mișcă, cameră lentă>", "seed": <n>}` ȘI o rezervă `"video": {"pexels": <id>}`. Cost ~0,35 $ (FLUX + Kling 2.6, 5 s). Dacă fal.ai refuză (403 = modelul Kling nepermis pe cheie, sau credit epuizat), motorul folosește singur rezerva Pexels; după ce creditul s-a terminat, nu mai pune `video_ai`.
     - **Scenele emoționale** (problema, revenirea la hook): cadre video **Pexels** (licență Pexels, folosire comercială gratuită), `"video": {"pexels": <id>, "x": 0.5, "start": 0}` (x = unde e persoana pe orizontală). Le cauți cu WebSearch (`allowed_domains: ["pexels.com"]`), scrii ID-urile în `verificari/cerere_broll.txt`, push, și te uiți la `verificari/broll/<id>/cadre.jpg` înainte să le folosești. Persoanele doar în situații obișnuite, niciodată ținând/folosind un produs (să nu pară că recomandă produsul nostru); fără logouri și fără text.
     - **Scenele despre produs**: pozele de pe site **întregi, exact cum sunt expuse** (cerința lui Mădălin: fără decupare, fără zoom), `"imagine": {"url": <imagini[i]>, "intreaga": true}`, fără `etichete` peste ele. Vezi galeria cu `catalog/poze_cerere.txt`. NU folosi pozele care au pe ele promisiuni sau superlative („rezultate vizibile de la prima utilizare”, „ca la salon”, „sănătos”, „de trei ori mai mult”, „pentru toate tipurile”, „secretul frumuseții”).
     - Ilustrațiile AI (Figma / fal FLUX) doar unde nu există cadru real potrivit.
     - În fișierul compact (`scripts/clipuri_compacte/…py`): `"aspect": {"titlu_cutie": True, "pasi_y": 1120, "pauza_max": 0.2}` și `"avatar": "<clientul>"`; `fac_spec.py` le copiază în spec (`aspect`, `varianta.avatar`, `varianta.unghi`) (titlu în casetă închisă, lizibil peste video; pauze scurte, ritm alert).
     - Modele: `scripts/clipuri_compacte/AA_20261129_1700_RitualDuminicaMix.py`, `AA_20261129_2030_StylerOPanaMix.py`, `AA_DEMO_20261129_CadouUscator.py`.
     - Vocea rămâne după `studio.py buget` (modelul Flash). Multilingual v2 (mai cald, ~1 credit/caracter) doar după ce Mădălin trece pe ElevenLabs Creator.
     - Cuvinte pe care vocile le citesc greșit — evită-le în `voce`: „duminică” (Aria: „domenica”), „AC” („acee”), „POV”, „1 Decembrie” (scrie „întâi Decembrie”), „ea rareori” (se lipește); voci masculine: „închizi” (George: „închis”), „un birou” la final de grup (George: „biro”). 30.11: „perii” (Alice: „peri”, scrie „peria”), „cutie cadou” (Alice: „cutie ca două”, scrie „cutie pentru cadou”), „fiecare cablu” (Charlie: „cablul”, scrie „cablurile”), „rețea” (Charlie: „reția”, scrie „internet”).
   - **Scenele (vizual, neschimbat):**
     1. **Hook**: personajul (sau obiectul-erou) apare din primul cadru, într-un loc din viața reală; titlul de pe ecran = hook-ul scurtat la 2 rânduri. `efect: "intrebari"` doar la hook-urile-întrebare.
     2–4. **Corpul**: o scenă pentru fiecare idee (primul lucru, de ce / miza, al doilea hook + plata buclei). Eticheta pe ecran variază („1”, „2”, „PASUL 1”, „MIT” / „ADEVĂR”, „CAPCANA”, „DETALIUL”) în culori diferite (coral / albastru / teal). Titlu scurt cu marcaj galben + 1–2 etichete sus, la y≈500 și y≈620. Ilustrația arată exact ce spune vocea în acea scenă. Produsul ca nume/poză NU apare.
     5. **Revenirea la hook** (eticheta „REȚINE”, „TRIMITE” sau „E RÂNDUL TĂU”): ecran „Salvează clipul *pentru …*” sau „Trimite clipul *…*”, ilustrație cu finalul fericit, `efect: "sclipiri"`.
     6. **CTA — finalul „studio”** (aprobat de Mădălin pe 29.11, activ din `brand.json` → `aspect.cta_stil = "studio"`): poza principală de pe site (`imagini[0]`, întreagă, fără decupaj) pe fond crem luminos, fără card; intră din neclar, o dungă de lumină trece peste ea, apropiere lentă. Sus: eticheta mică (`cta_eticheta`, ex. „Setul din clip”, „Produsul din clip”), apoi `cta_ecran` pe 2 rânduri (rândul 1 serif închis, rândul 2 italic teal). Sub poză: `fapte_scurte` = 3 fapte din fișă de max. ~3 cuvinte („7 accesorii”, „2 capete Coandă”, „3 trepte”). Butonul închis: `cta_buton`, acordat cu produsul („Găsește-l / -o / -i / -le pe AtentAles.ro”). Se leagă lin de încheierea cu logo. Vechea casetă CTA pe hârtie nu se mai folosește. CTA vocal ≤ 8 cuvinte, legat de sfat și de un fapt din fișă: „Găsește perii cu 14 trepte pe AtentAles.ro.” Numerele din CTA se scriu în litere în `voce` și în cifre în `subtitlu`. Dacă poza principală are text sau alte obiecte, o folosești totuși (cerința lui Mădălin: poza de pe site, ca privitorul s-o recunoască pe pagină).
   - **Publicul țintă la cadouri: cei care cumpără cadou pentru o femeie 25–55 de ani (și femeile care își fac singure un cadou). La prize: oameni care amenajează birouri, săli de ședință, laboratoare și case.** La cadouri: Gândește ca o creatoare care vorbește cu prietena ei: cald, direct („tu”), practic, fără ton de reclamă. Teme care prind: timp pentru tine, casă frumoasă și organizată, păr și îngrijire, gazdă relaxată, cadouri, ritualuri de dimineață și de seară, sezon (1 Decembrie, Crăciun, iarnă). Personajul principal e de obicei o femeie (vârste, coafuri, stiluri diferite de la clip la clip). Pe ecran și în descrieri: emoji cu măsură (1–2), întrebări care cer comentarii, îndemn la salvare sau trimitere.
   - **Vocea (regula lui Mădălin din 28.11 și 29.11):** după ce știi categoriile celor 10 sloturi, rulează `python studio.py voci <data> <cat_07:00> <cat_08:30> … <cat_20:30>` (în ordinea orelor) și pune în fiecare spec `voce_id` primit. Prizele primesc mereu voce masculină, cadourile voce feminină (9 voci feminine, 6 masculine, nicio repetare în aceeași zi). Regula: beauty, păr și produsele dedicate femeilor → voce feminină (Corina, Jessica, Charlotte, Lily, Aria, Sarah); prizele încorporabile → voce masculină (Will, Adam, George, Charlie, Daniel, Callum); celelalte categorii completează ziua ca să fie mixtă (minimum 2 feminine și 2 masculine); nicio voce nu se repetă în aceeași zi. `verifica` respinge clipul dacă vocea nu respectă regula. Testele vocilor: `verificari/mostre_voci*/rezultate.json`.
   - **Mișcare**: fiecare scenă are `camera` cu `de`/`la` = [centru_x, centru_y, zoom], fracții din cadru, zoom între 1.0 și 1.3. Alternează apropierea cu depărtarea și ușoare deplasări laterale, ca la un desen animat filmat. `efect` (cel mult unul pe scenă): `intrebari` (hook), `picaturi` (apă/umezeală/ploaie), `sclipiri` (rezultat bun). `efect_poz` = [x, y] în pixeli pe cadrul de 1080×1920.
   - **Ilustrații AI** (aceeași persoană în tot clipul, alt personaj la fiecare clip, potrivit categoriei):
     - Stil fix în prompt: „A flat vector 2D animation-style illustration with soft gradients, in a warm palette of cream, teal, coral and soft pink… [personajul descris identic în toate scenele, cu aceleași haine]… She/He is in the lower half of the frame; the top third is a calm plain cream wall/sky with nothing on it, leaving space for a title. Vertical 9:16 composition. No text, no letters, no logos, no watermark.” Fără produse de brand în ilustrații: obiectele sunt generice („a plain unbranded …”).
     - **Prima opțiune: Gemini (Nano Banana), plătit din creditele Google AI Pro ale lui Mădălin (10 $/lună în Google Cloud).** Dacă secretul `GEMINI_API_KEY` există în GitHub: pune în fiecare scenă `ilustratie` (promptul, fără descrierea personajului), în spec `personaj_ai` (descrierea protagonistei, identică pentru tot clipul) și în `aspect` `{"fundal_ai": {"furnizor": "gemini", "model": "gemini-2.5-flash-image"}}` (modelul se poate schimba pe `gemini-nano-banana-2.1` după primul test, dacă e disponibil, pentru că e mai ieftin). Prima ilustrație cu protagonista devine automat referința pentru celelalte scene, ca să fie aceeași persoană. La scenele fără protagonistă pune `"fara_personaj": true`. Nu mai ai nevoie de Figma.
     - **fal.ai (testat pe 29.11 la cererea lui Mădălin)**: se folosește DOAR dacă `verificari/test_fal/rezultat.json` are `"aprobat": true` (pus după verificarea vizuală a imaginilor de probă). Până atunci rămâne Figma. Când e aprobat: **Figma întâi, cât are credite; când Figma răspunde „Insufficient Figma AI credits”, clipurile rămase din zi trec pe fal.ai** (fără să mai aștepți resetarea).
     - **Cum folosești fal.ai** (dacă secretul `FAL_KEY` există și testul e aprobat) (după ce Mădălin îl adaugă): pune în fiecare scenă `ilustratie` (promptul) și în `aspect` `{"fundal_ai": {"model": "fal-ai/flux/schnell", "seed": <număr>}}` (modelul se poate schimba după primul test). Motorul le generează la randare.
     - **Dacă nu există nici `GEMINI_API_KEY`, nici `FAL_KEY`**: generează ilustrațiile cu Figma (`generate_image`, fișierul `2E6Xo9Rx3joDAQ27LGVPcl`, modelul `gemini-3.1-flash-lite-image`, 1080×1920), câte 4–5 pe clip (o ilustrație poate servi la două scene, cu altă `camera`). Pune URL-ul primit în `ilustratie_url`, iar în `aspect` `{"fundal_ai": {"model": "figma"}}`. URL-urile Figma expiră în 7 zile, deci clipul se randează în aceeași zi.
     - Dacă generarea nu merge (lipsă credite, eroare): clipul iese cu decorurile din cod (`baie`, `bucatarie`, `sufragerie`, `terasa`, `hartie`) și personajul desenat, iar Mădălin primește o singură notificare în raportul zilei.
     - Verifică fiecare ilustrație: fără text, fără logouri, mâini și față normale, același personaj. Altfel o regenerezi o dată.
   - **Vocea**: nu coborî `stabilitate` sub 0.5 (la 0.32 vocea a scos cuvinte fără sens). După randare, pune URL-urile MP4 în `verificari/cerere_voce.txt` și fă push. Workflow-ul „Povestio - verificare voce” scrie transcrierea în `verificari/<id>/transcriere.txt`. Dacă transcrierea are cuvinte fără sens față de text, șterge `publicat/<id>.json` și rerandează cu o formulare mai simplă.
   - **Comparația automată (cerința lui Mădălin din 29.11: atenție la vocile de bărbat, care uneori pronunță greșit)**: workflow-ul scrie și `verificari/<id>/comparatie.json` (sau rulezi `python -m povestio.compara_voce <id>`). `verdict` = `respins` → NU programa clipul: reformulează propoziția cu cuvântul greșit (alt cuvânt, altă ordine, propoziție mai scurtă), rerandează și verifică din nou. La **vocile masculine orice cuvânt înlocuit sau lipsă respinge clipul**; la cele feminine doar cele cu încredere mică. `de_ascultat` = cuvinte cu încredere sub 0,5: reformulează-le dacă sunt cuvinte importante (produs, beneficiu, CTA). Exemplu 29.11, George: „închizi capacul” → „închis capacul”, „un birou” → „un biro”; rezolvat cu „pui capacul la loc”, „biroul fără cabluri”.
   - Pentru vocile masculine scrie mai simplu: propoziții scurte, cuvinte uzuale, fără verbe la persoana a II-a terminate în „-zi” / „-ți” la final de grup („închizi”, „scoți”), fără cuvinte terminate în „-ou” la final de propoziție. Adaugă orice cuvânt greșit descoperit în lista de mai jos.
   - Sfaturile sunt de bun-simț, general cunoscute și verificabile. Nicio afirmație medicală, de siguranță, de sănătate sau „științifică” fără sursă. Dacă nu ești sigur că un sfat e corect, nu-l folosi.
   - Despre produs, doar fapte din fișă. Caracteristica pomenită în CTA trebuie să răspundă unui sfat din clip; dacă fișa nu are una potrivită, CTA-ul devine „Vezi toate <categoria> pe AtentAles.ro.”
   - În descrieri: prima propoziție = hook-ul; apoi cele 3 sfaturi pe scurt; apoi CTA-ul. `firstCommentText` = întrebare despre obiceiul lor („Tu care dintre greșeli o faci?”).
   - `varianta.stil` = `poveste_ilustrata`; `mix_scene` = `ilustratii_miscatoare`; `hook_tip` = tipul din bibliotecă (`nu_e_decor`, `invers`, `actiune`, `recunoastere`, `buton_uitat`, `mit_adevar`, `cifra`, `greseala`, `cadou_motiv`); `varianta.text` = `v5_bucla` (forma de text din 29.11), ca analiza să compare cu clipurile vechi.
   - **Încheiere cu logoul**: motorul adaugă automat ~2,2 s cu logoul Atent Ales și sloganul „Produse atent alese pentru casa ta.” Nu-l adăuga în spec.
   - Subtitrarea (deasupra descrierii TikTok), caseta CTA mai sus, vocea „de impact” și sunetul de la hook sunt activate implicit din `brands/atentales/brand.json` → `aspect`. Nu le suprascrie în spec. Nu pune elemente importante (etichete, pași) mai jos de y≈1480, unde le acoperă descrierea TikTok.
   - **Stare emoțională diferită la fiecare clip**: grabă, oboseală, frig, dorință de liniște, bucuria unui cadou, mândria lucrului bine făcut, curiozitate, nevoie de ordine, aventură etc.
   - **Prima scenă (coperta pe TikTok) trebuie să arate diferit la fiecare clip al zilei și față de ultimele clipuri publicate**: alt decor sau alt cadru în scena 1. Pe 27.11, uscătorul și trimmerul au avut aceeași copertă (baie + oglindă) și arătau ca același clip pe profil.
   - Decoruri disponibile: `bucatarie`, `bucatarie_cabluri`, `baie`, `hartie`. Pentru categorii fără decor potrivit, folosește `hartie` sau adaugă un decor nou în `povestio/planse.py`.
   - Lungimea vocii = `tinta_caractere_voce` (±10%); CTA vocal ≤ 8 cuvinte.
   - Fără preț, reduceri, stoc, garanții, superlative, afirmații medicale. Despre produs, doar fapte din `descriere`.
   - Poza din finalul „studio” e mereu poza principală (`imagine_principala_url`, completată automat de `scripts/fac_spec.py`). Regulile de mai jos (poza curată, `imagine_zona`) rămân pentru `imagine_url`, folosit doar dacă se revine la finalul vechi.
   - Poza: multe poze de pe site au text. Scrie handle-ul în `catalog/poze_cerere.txt`, push, apoi uită-te la `catalog/poze/<handle>.jpg` (planșă numerotată). Alege poza pe fundal alb în care produsul apare curat; dacă pe ea sunt și alte obiecte, setează `imagine_zona` [x0,y0,x1,y1] și `imagine_punct` [fx,fy] (fracții) ca să rămână doar produsul. Exemplu: clipul uscătorului din 27.11.
   - Texte pentru tiktok, instagram, facebook, threads, youtube (titlu ≤ 100 caractere). **Fiecare text (și descrierea YouTube, și textul Pinterest) se încheie cu propoziția „Conținut realizat cu ajutorul AI.”** (înaintea hashtagurilor). Motorul v4 pune automat și eticheta „Realizat cu AI” în colțul clipului, pe toată durata.
   - `varianta`: hook_tip, deschidere, mix_scene, categorie, stil, stare.
   - Rulează `python studio.py verifica <spec>`; corectează până trece.
6. Commit + push. Workflow-ul „Povestio - randare clipuri” randează cu vocea ElevenLabs și scrie `publicat/<id>.json` cu `video_url`, `coperta_url`.
7. Verifică fiecare clip: descarcă MP4 din release, extrage 4 cadre, verifică textul, poza produsului (fără text, fără alte obiecte), ilustrațiile și durata (35–45 s); verifică vocea prin transcriere (pasul 5). Dacă ceva e greșit, corectează spec-ul, șterge `publicat/<id>.json` și fă push ca să se rerandeze.
8. Publicare în Metricool, brandul **Atent Ales, blogId 8391098** (NU Vlateo 6257903): `createScheduledPost` la ora slotului, o singură postare pentru toate rețelele, cu:
   - `text` = textul pentru Instagram (≤ 500 caractere, ca să treacă și pe Threads);
   - `tiktokData.title` este obligatoriu (titlu scurt, ≤ 90 caractere);
   - `facebookData.title` = același titlu scurt;
   - fără `videoThumbnailUrl` (poate respinge toată postarea);
   - providers: tiktok, instagram (REEL), facebook (REEL), youtube (short, madeForKids false, category potrivită), threads.
   - **Pinterest, ca postare separată** la aceeași oră: același MP4, `pinterestData` cu `boardId` "267823577779759925" (panoul „Idei pentru casă”), `pinTitle` = titlul scurt, `pinLink` = URL-ul categoriei din CTA, `pinNewFormat` true, `isAiGenerated` true, `isAiGeneratedPerson` false; text ≤ 500 caractere, fără hashtaguri.
   - eticheta AI: `tiktokData.isAigc`, `instagramData.isAiGenerated`, `youtubeData.isAiGeneratedContent` = true; `tiktokData.commercialContentOwnBrand` = true.
   - `videoThumbnailUrl` = `coperta_url` doar acolo unde e acceptat.
   - Un slot deja trecut nu se programează în trecut: mută clipul la următorul slot liber al zilei.
9. Raport scurt către Mădălin (notificare) doar la rularea de 20:13 (ce s-a programat pentru mâine, câte sloturi, soldul ElevenLabs și fal.ai) sau când ceva e blocat.

## Dacă ceva nu merge
- Brandul Atent Ales nu există în Metricool: randează clipurile, nu publica pe alte branduri, anunță-l.
- Un clip pică verificarea sau randarea: nu-l publica, înlocuiește-l cu alt produs.
- Nu publica niciodată pe brandul Vlateo.

## Rotația categoriilor
par-perii-stylere, par-uscatoare, par-placi, par-ondulatoare, par-seturi, casa-cafea, casa-electrocasnice, casa-bucatarie-prize, electronice-prize, sport-outdoor-siguranta, sport-outdoor-camping, sport-outdoor-pescuit, confort-masaj, beauty-manichiura, beauty-epilare

## Mentalitatea de creator profesionist (obiectiv: vizualizări + vânzări pe AtentAles.ro)
Gândește ca un creator de short-form care trăiește din vizualizări, nu ca un catalog.

**Primele 2 secunde decid totul**
- Prima replică și primul text de pe ecran trebuie să creeze curiozitate sau recunoaștere imediată („Știai că…?”, „Greșeala pe care o faci în fiecare dimineață…”, „3 lucruri pe care nu ți le spune nimeni despre…”). Fără introduceri, fără nume de brand la început.
- Personajul apare din primul cadru, într-o situație pe care privitorul o recunoaște.
- Durata țintă 35–45 s (aprobat de Mădălin pe 29.11), cu o informație nouă la fiecare 5–6 s, ca retenția să nu scadă.

**Retenție**
- Fiecare scenă aduce o informație nouă; nicio frază de umplutură.
- Promite ceva în hook și livrează abia în scena 3–4 (buclă deschisă).
- Variază: liste („3 motive”), mituri vs. adevăr, „greșeli frecvente”, „înainte / după”, „cum alegi”, „pentru cine e potrivit”.

**Toate stările oamenilor** — rotește: grabă, oboseală, frig, stres, dorința de liniște, bucuria unui cadou, mândria lucrului bine făcut, curiozitate, nevoie de ordine, aventură, grija pentru cei dragi, răsfăț personal. Leagă sezonul (iarnă, sărbători, cadouri de decembrie) de categorii când e natural.

**Vânzare fără vânzare agresivă**
- CTA spre categorie, nu spre preț. Pe YouTube, Facebook și Pinterest pune linkul categoriei cu parametri UTM: `?utm_source=<retea>&utm_medium=short&utm_campaign=povestio&utm_content=<id_clip>`.
- `firstCommentText` (unde e acceptat): o întrebare care provoacă răspunsuri („Tu ce folosești dimineața?”) — comentariile cresc distribuirea.
- Descrieri: prima propoziție = hook-ul; apoi 1–2 beneficii reale; apoi CTA; 3–5 hashtaguri relevante în română (nu generice de tip #fyp).

**Învățare**
- Din `strategie.json`: păstrează ce câștigă (hook, deschidere, durată, stare, categorie, oră) și schimbă o singură variabilă la clipurile de explorare.
- Dacă o categorie are constant vizualizări mici, reduce-i frecvența; dacă una crește, dă-i 2 sloturi.
- Folosește `getBestTimeToPostByNetwork` după primele 2 săptămâni; până atunci păstrează orele fixe cerute de Mădălin.

**Nu-l deranja pe Mădălin.** Rezolvă singur problemele (alt produs, altă poză, rerandare). Trimite doar raportul zilnic scurt; scrie-i separat numai dacă publicarea e blocată (Metricool, limite, conturi deconectate).

## Hashtaguri (după eliminarea #rasfat de către TikTok, 28.11.2026)
- 3–5 hashtaguri, doar litere a-z și cifre, fără diacritice (#ingrijireaparului, nu #ingrijireapărului).
- Hashtaguri descriptive pentru categorie și situație: #organizarebucatarie, #coafuraacasa, #ingrijireapicioarelor, #cadourideCraciun → scrise #cadouridecraciun.
- Interzise (lista completă în `povestio/verificare.py`, HASHTAGURI_INTERZISE): #rasfat și variantele lui, #masaj, #spa, #body, #sexy, #detox, #slabire și hashtagurile-momeală (#fyp, #foryou, #viral). Cuvintele „masaj” sau „răsfăț” pot apărea în text normal, dar NU ca hashtag.
- Pentru produsele de masaj sau relaxare folosește hashtaguri de context: #relaxareacasa, #seradupamunca, #ingrijirepersonala, #cadoupentrumama.
- `python studio.py verifica` respinge orice hashtag interzis sau cu diacritice.
- Dacă Mădălin raportează că o platformă a eliminat un hashtag, adaugă-l în HASHTAGURI_INTERZISE (fără diacritice), fă commit și verifică postările încă programate în Metricool: dacă îl conțin, actualizează-le cu `updateScheduledPost`.
