# Pornirea Povestio pentru KLASTEP — pas cu pas

Totul rulează pe conturile KLASTEP. Nicio cheie, niciun cont și niciun clip nu se împart cu Atent Ales.

## 1. Conturile (le creează proprietarul KLASTEP, pe e-mailul firmei)
| Serviciu | Ce face | Plan pentru început |
|---|---|---|
| **GitHub** | ține motorul și randează clipurile (GitHub Actions) | gratuit |
| **Claude** (claude.ai) | agentul care scrie clipurile, le verifică și le programează | Pro sau Max |
| **ElevenLabs** | vocea | Starter pentru test, Creator când trece la 2+ clipuri/zi |
| **Metricool** | programarea pe TikTok, Instagram, Facebook, YouTube, Threads, Pinterest | Starter (un brand) |
| **fal.ai** (opțional) | hook animat în prima scenă | credit preplătit, de ex. 10–20 $ |
| **Pexels** | cadre video gratuite cu licență comercială | nu e nevoie de cont |

În Metricool: brandul KLASTEP cu conturile @klastep (TikTok), klastep.ro (Instagram), @KLASTEP (YouTube), pagina de Facebook și, opțional, un panou Pinterest.

## 2. Depozitul GitHub
1. Proprietarul creează un depozit **privat** gol, de ex. `klastep-studio`, și îi dă acces contului care face exportul (sau face exportul singur).
2. Exportul motorului, din depozitul povestio-studio:
   `bash scripts/export_brand.sh klastep klastep.ro ../klastep-studio`
   apoi, în `../klastep-studio`: `git init`, `git add .`, `git commit`, `git remote add origin <URL depozit>`, `git push -u origin main`.
3. Logoul: `brands/klastep/logo.png` (PNG cu fundal transparent, de la proprietar). Fără el, finalul cu logo nu se poate randa.
4. În `brands/klastep/brand.json` se completează: `publicare.metricool_blog_id`, `publicare.pinterest_board_id` (dacă există), `voce.sold_manual` cu soldul ElevenLabs (`{"credite": <n>, "data": "AAAA-LL-ZZ", "orizont_zile": 30}`).

## 3. Cheile (le pune proprietarul direct în GitHub, nu le trimite pe chat)
Depozit → Settings → Secrets and variables → Actions → New repository secret:
- `ELEVENLABS_API_KEY` — cheia ElevenLabs (cu permisiune Text to Speech și citirea abonamentului);
- `FAL_KEY` — cheia fal.ai (opțional), cu modelele `fal-ai/flux/schnell` și Kling image-to-video permise.

## 4. Conectorii în Claude (contul KLASTEP)
- GitHub (acces la `klastep-studio`), Metricool. Opțional: Shopify (magazinul klastep.ro), pentru stoc și colecții.

## 5. Primul test (o singură dată)
1. Testul vocilor: rulează workflow-ul „voci” (Actions → voci → Run workflow, cu GEN=male); se aleg vocile cu claritatea cea mai bună și se trec în `brand.json`.
2. Un clip demonstrativ: `KL_DEMO_…` pe sonarul XF-08, aprobat de proprietar înainte de orice programare.
3. Dacă stilul e în regulă, pornește sarcina programată (punctul 6).

## 6. Sarcina programată (în Claude-ul KLASTEP)
Nume: „Povestio – clipuri KLASTEP”. Program: de 2 ori pe zi, de ex. 10:17 și 20:17 (ora României). Textul sarcinii:

> Ești agentul Povestio pentru KLASTEP (klastep.ro, marcă a DLCMARKET S.R.L.). Scrie în română, cu diacritice. Clonează sau actualizează depozitul `<owner>/klastep-studio` și instalează requirements.txt. Dacă există STOP.txt, nu face nimic și raportează. Citește și urmează exact `docs/AGENT_ZILNIC.md` și `docs/GHID_NISA.md`. Fă clipurile care lipsesc pentru ziua de mâine (`POVESTIO_BRAND=klastep python studio.py buget <mâine>`), cel mult 2 pe rulare, slot cu slot: clip compact → `scripts/fac_spec.py` → `studio.py verifica` → push → randare → 4 cadre → verificarea vocii (`comparatie.json`, „respins” = refaci) → programare în Metricool doar pe brandul KLASTEP, cu bifele AI și „Conținut realizat cu ajutorul AI.”. Cât timp `docs/AGENT_ZILNIC.md` spune „cu aprobare”, programezi doar spre revizuire / ciornă. Despre produse doar fapte din `catalog/klastep.json`; fără prețuri, garanții, promisiuni de captură sau de siguranță. La rularea de seară trimite proprietarului o notificare scurtă.

## 7. După 2 săptămâni
- Se citesc statisticile (Metricool) și se ajustează: orele, numărul de clipuri, hook-urile care merg, vocea.
- Dacă stilul nu place: se schimbă doar `docs/GHID_NISA.md` (povestea, tonul) și `brand.json` → `aspect` (culori, final), fără să se atingă motorul.
- Publicarea automată pornește doar când proprietarul schimbă „Stare” din `docs/AGENT_ZILNIC.md` în „automat”.
