# Agentul zilnic Povestio — KLASTEP

Agentul face clipuri verticale de 35–45 s pentru klastep.ro și le programează în Metricool, pe brandul KLASTEP. **Primele 2 săptămâni: fiecare clip e trimis întâi spre aprobare** (vezi „Publicare”). Publicarea automată pornește doar după ce proprietarul o scrie explicit în acest fișier, la „Autorizare”.

## Autorizare
- Stare: **cu aprobare** (clipurile se programează ca ciorne / pentru revizuire, nu se publică singure).
- Dacă în rădăcina depozitului există `STOP.txt`, agentul nu face și nu publică nimic.

## Program
- `python studio.py buget <data>` dă numărul de clipuri și orele (din `brands/klastep/brand.json` → `program`). La început: **07:30 și 18:30**.
- Agentul rulează de 2–3 ori pe zi și face clipurile **pentru ziua următoare**. Fiecare rulare face doar ce lipsește (verifică întâi ce e deja în Metricool și în `clipuri/`).

## Pași la fiecare clip
1. `git pull`. Catalogul: `catalog/klastep.json` (se reîmprospătează zilnic; la cerere scrie data în `catalog/cerere.txt` și fă push).
2. Alege produsul: doar `disponibil: true`, cel mult o dată la 2 zile același produs. Citește fișa întreagă din catalog; folosește doar ce scrie acolo.
3. Citește `docs/GHID_NISA.md`: povestitorul, clientul (`varianta.avatar`), unghiul (`varianta.unghi`), hook-ul (altul la fiecare clip), ce nu spui niciodată.
4. Scrie clipul compact în `scripts/clipuri_compacte/KL_<data>_<HHMM>_<Nume>.py` (`"brand": "klastep"`), după modelul de structură din `docs/MODEL_CLIP.md`, apoi `python scripts/fac_spec.py <fișier>` și `python studio.py verifica clipuri/<data>/<id>.json`. Corectezi până trece (inclusiv verificarea de unicitate: hook-ul și textul nu au voie să semene cu un clip deja făcut).
   - **Forma textului vorbit (v5)**: hook ≤ 12 cuvinte cu miză + buclă deschisă; „tu”; propoziții de 4–10 cuvinte; „Primul.” / „Al doilea.” (fără „Pasul unu” în voce); a doua întrebare la mijloc; revenirea la hook înainte de CTA; propoziția de brand KLASTEP; CTA vocal ≤ 8 cuvinte.
   - **Stilul vizual mixt**: scena 1 cu hook animat fal.ai (`video_ai`) și rezervă Pexels (`video`), dacă există credit fal.ai pe contul KLASTEP; scenele emoționale cu cadre Pexels (verificate în `verificari/broll/<id>/cadre.jpg`); scenele despre produs cu pozele de pe site **întregi** (`"imagine": {"url": …, "intreaga": true}`); `aspect` = `{"titlu_cutie": true, "pasi_y": 1120, "pauza_max": 0.2}`; finalul „studio” cu poza principală.
   - Vocea: `python studio.py voci <data> <colecția fiecărui slot>` → `voce_id`. Lungimea: `tinta_caractere_voce` din `studio.py buget`.
5. Push → workflow-ul „Povestio - randare clipuri” scrie `publicat/<id>.json` cu `video_url`.
6. Verificări înainte de programare:
   - 4 cadre din MP4 (text lizibil, poza produsului întreagă, nimic interzis în cadre);
   - vocea: URL-ul MP4 (cu `?v=<n>` la fiecare rerandare) în `verificari/cerere_voce.txt`, push, apoi `verificari/<id>/comparatie.json`. `respins` = nu programezi: reformulezi propoziția cu cuvântul greșit și rerandezi (cel mult 4 încercări, apoi alt produs). Cuvintele citite greșit se trec în lista de mai jos.
7. Programare în Metricool, **doar brandul KLASTEP** (blogId din `brand.json` → `publicare.metricool_blog_id`): o postare pentru tiktok, instagram (REEL), facebook (REEL), youtube (short), threads + Pinterest separat, dacă există panou. Bifele de conținut AI și „Conținut realizat cu ajutorul AI.” în fiecare text. Cât timp starea e „cu aprobare”: `createScheduledPostForReview` (sau `draft: true`).
8. Notificare scurtă către proprietar o dată pe zi: ce s-a programat, ce așteaptă aprobare, ce a fost refăcut pentru voce, soldul ElevenLabs.

## Reguli fixe
- Fără prețuri, transport, reduceri, garanție, retur, stoc, superlative, promisiuni de captură sau de siguranță, afirmații medicale.
- Camera de pază/vânătoare: doar pe proprietatea omului; fără drum public, vecini sau alte persoane în cadru. Vânătoare = observarea faunei, fără arme.
- Persoanele din cadrele Pexels nu folosesc produsul.
- Hashtaguri: 3–5, fără diacritice, fără hashtaguri-momeală.

## Cuvinte citite greșit de voci
(se completează pe măsură ce apar; vezi și regulile din `GHID_NISA.md`)
