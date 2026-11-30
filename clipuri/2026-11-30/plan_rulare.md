# Plan 30.11 (scris pe 29.11, în conversația cu Mădălin)

- **Slotul 17:00 e rezervat**: `AA_20261130_1700_CadouPerieRotativa` (cadou de Crăciun, perie rotativă 4 în 1 roz, vocea Lily).
  Îl face sesiunea de chat la ~02:05 (ilustrații Figma după resetarea creditelor) și îl programează în Metricool.
  Agentul zilnic NU face alt clip la 17:00; dacă găsește spec-ul fără manifest, așteaptă randarea; dacă găsește manifestul și postarea lipsește din Metricool, o programează.
- Agentul zilnic face celelalte 4 sloturi (07:30, 11:00, 14:30, 20:30), câte 4 ilustrații pe clip (creditele Figma sunt împărțite cu clipul de 17:00).
- Vocea Lily e ocupată pe 30.11; rulează `python studio.py voci` pentru celelalte 4 categorii și evită Lily.
- Categoria `par-perii-stylere` e ocupată pe 30.11.

## Stare la 29.11 13:30 (rularea de 13:13)
- Figma: „Insufficient Figma AI credits” până la 2026-11-30T00:00Z; fal.ai neaprobat (`verificari/test_fal/rezultat.json` → `aprobat: false`); fără GEMINI_API_KEY.
- `studio.py buget 2026-11-30`: 5 clipuri. Textele celor 4 sloturi sunt scrise și trec `verifica` (cu ilustrații-substitut):
  `scripts/clipuri_compacte/AA_20261130_0730.py` (PompaBidon, casa-bucatarie-bucatarie, Charlie, recunoastere),
  `..._1100.py` (UscatorButon, par-uscatoare, Jessica, buton_uitat),
  `..._1430.py` (PrizaRetractabila, casa-bucatarie-prize, Daniel, invers),
  `..._2030.py` (PicioareIarna, confort-masaj, Callum, cifra). 17:00 = clipul de Crăciun (Lily).
- **Rularea de 02:13**: pentru fiecare fișier, generează cu Figma IL1–IL5 din dicționarul `PROMPTURI` (aceeași ordine), înlocuiește "IL1"… cu ID-urile din `image.url`, rulează `python scripts/fac_spec.py …`, `studio.py verifica`, push → randare → verificare cadre + voce → Metricool. JSON-urile NU au fost puse în `clipuri/` (ar fi pornit randarea fără ilustrații).
- Credite Figma pe 30.11: ~7 pentru clipul de 17:00 + 20 pentru cele 4 (câte 5). Dacă nu ajung, IL5 se poate înlocui cu IL1/IL2 cu altă `camera`.

## Actualizare 29.11, 15:10 (cererea lui Mădălin)
- De la clipul de 17:00 din 29.11, toate clipurile sunt în **stilul vizual mixt** (vezi `docs/AGENT_ZILNIC.md` → „STILUL VIZUAL MIXT”): hook animat fal.ai cât există credit, cadre Pexels pentru emoție, pozele de pe site întregi pentru produs.
- Clipul de 17:00 din 30.11 (peria rotativă) se face tot în stil mixt (nu cu ilustrații Figma); rularea de 02:13 face celelalte 4 tot în stil mixt.

## Plan 10 clipuri 30.11 (rularea de 20:13 din 29.11) — vocile fixate o dată, ca să nu se schimbe între rulări
`studio.py voci 2026-11-30 par-seturi casa-bucatarie-prize par-uscatoare par-placi casa-bucatarie-prize par-ondulatoare par-uscatoare par-perii-stylere casa-bucatarie-prize par-perii-stylere`:
- 07:00 cadou · par-seturi · Alice `Xb7hH8MSUJpSbSDYk0k2` — perie cu aer cald 4 în 1 roz pudră (cadou pentru mama)
- 08:30 prize · Charlie `IKne3meq5aSn9XLyUdCD` — priză pop-up cu HDMI și rețea (sala de ședințe)
- 10:00 cadou · par-uscatoare · Corina `gbLy9ep70G3JW53cTzFC`
- 11:30 cadou · par-placi · Sarah `EXAVITQu4vr4xnSDxMaL`
- 13:00 prize · Daniel `onwK4e9ZLuTAKqWW03F9`
- 14:00 cadou · par-ondulatoare · Aria `9BWtsMINqrJLrRacOk9x`
- 15:30 cadou · par-uscatoare · Matilda `XrExE9yKIg1WjnnlVkGX`
- 17:00 cadou · REZERVAT perie rotativă, Lily
- 18:30 prize · Callum `N2lVS1w4EtoT3dr4eOWO`
- 20:30 cadou · par-perii-stylere · Jessica `cgSgspJ2msm6clMCkdW9`
Produse folosite pe 28–29.11 (nu le repeta pe 30.11): placa plăci late, placa 4 în 1, styler 7 în 1, priza în blat 3 prize. Peria rotativă = 17:00.

## Stare după rularea de 20:13 (29.11)
- Programate în Metricool (Atent Ales 8391098, 5 rețele + Pinterest): 07:00 PerieMama (Alice, ok la v2), 08:30 PrizaSedinta (Charlie, ok la v3).
- Refăcute pentru voce: PerieMama 1× („perii”→„peri”, „cutie cadou”→„ca două”), PrizaSedinta 2× („fiecare cablu”→„cablul”, „rețea”→„reția”).
- fal.ai: 403 pe kling-video/v2.6/pro (modelul nepermis pe cheie) → hook-urile au căzut pe Pexels. `video_ai` rămâne în spec (nu consumă credit dacă e refuzat).
- Sold ElevenLabs: `scripts/sold_elevenlabs.py` primește 401 (cheia nu are permisiunea de citire a abonamentului); bugetul merge pe soldul manual (74 820 înainte de aceste 2 clipuri).
- Rămân pentru rulările de 00:13, 05:13, 10:13, 15:13: 10:00, 11:30, 13:00, 14:00, 15:30, 18:30, 20:30 (17:00 = peria rotativă, rezervat).

## Stare după rularea de 00:13 (30.11)
- Programate în plus (Atent Ales 8391098, 5 rețele + Pinterest): 10:00 UscatorElena (uscător roz 2200 W, Corina, registru `poveste`, voce ok din prima), 11:30 PlacaMit (placă LCD cu set cadou, Sarah, registru `mit`, refăcut 1× pentru voce: „prind șuvițe” → „iau șuvițe”).
- Total 30.11: 4/10 programate (07:00, 08:30, 10:00, 11:30). Rămân: 13:00 (prize, Daniel), 14:00 (Aria), 15:30 (Matilda), 17:00 (rezervat peria rotativă, Lily; spec-ul încă lipsește din `clipuri/`), 18:30 (prize, Callum), 20:30 (Jessica).
- fal.ai: tot pe rezerva Pexels la hook. Notă: două push-uri cu spec-uri la 30 s distanță au dat conflict la salvarea manifestului (run 55); rezolvat cu `workflow_dispatch`. Push-urile de spec-uri: unul câte unul, după ce randarea precedentă s-a terminat.

## Clipul de 17:00 (sesiunea de chat, 02:04–02:28)
- Programat (Atent Ales 8391098, 5 rețele + Pinterest): 17:00 CadouPerieRotativa — perie rotativă 4 în 1, Lily, registru `prietena`, avatar „nora care caută cadou pentru soacră”, 44,1 s. Metricool: principal 447005264, Pinterest 447005283.
- Cadre Pexels noi: 6235606 (cadou sub brad), 6185447 (masa de Crăciun cu artificii); scos 6032730 și 34848391 (folosite la 11:30). Pozele de pe site fără promisiuni: imagini[0] și imagini[4] (nu [2]/[3], care au „rezultate de salon”, „coafuri nelimitate”).
- Voce refăcută de 5 ori: „să-i iei soacrei” → „să cumperi iar prosoape pentru soacra ta”, „dă volum” → „face volum”, „Găsește/Vezi” (citite „Căsește”/„Veți”) → „Alege”, „îi iei” → „alege”, „de pus în dulap” → „ce stă în dulap”. Final: `de_ascultat` („cumpări”, „stă-n dulap” legat), fără blocări.
- fal.ai: tot 403 (Kling nepermis pe cheie) → hook pe Pexels 6185028.

## Stare după rularea de 05:13 (30.11)
- Programate în plus (Atent Ales 8391098, 5 rețele + Pinterest):
  - 13:00 PrizaLaborator — priză pop-up 5 în 1 ATOMKIT One Z negru mat, Daniel, registru `lista_rapida`, avatar profesorul / administratorul laboratorului de informatică, hook `cifra`. Refăcut 1× pentru voce („Atent Ales caută” → Daniel „scaută”; acum „La Atent Ales alegem lucruri utile.”). Metricool: 447133458, Pinterest 447133473.
  - 14:00 TrusaColega — set de coafat 3 în 1 roz mat (trusă cadou), Aria, registru `intrebari`, avatar colega de birou la tragerea la sorți, hook `greseala`. Refăcut 1× („placă și ondulator” → Aria „o în dulator”; acum „Un ondulator, o placă și o perie…”). Metricool: 447134571, Pinterest 447134580.
- Planul inițial pentru 14:00 era ondulatorul automat (`par-ondulatoare`), dar pe planșa de poze e portocaliu-argintiu, nu roz → înlocuit cu trusa 3 în 1 (`par-seturi`, roz mat).
- Total 30.11: 7/10. Rămân 15:30 (Matilda, `soapta`), 18:30 (prize, Callum, `umor`), 20:30 (Jessica, `contrast`) — pentru rularea de 10:13, înainte de ziua de 01.12.
- fal.ai: tot 403 → hook-uri pe rezerva Pexels (31667566, 6245894).
- Cadru refolosit cu motiv: 5745613 (fusese doar în demo-ul nepublicat CadouUscator).

## Schimbare cerută de Mădălin, 30.11 ~09:40 (sesiunea de chat)
- Motiv: vizualizări foarte mici de la trecerea la stilul mixt (TikTok 5 vizualizări la 19:30 și 20:30 pe 29.11; Instagram 0–16, renunțare în primele 3 s 67–100%).
- Postările în stil mixt programate pentru azi (10:00, 11:30, 13:00, 14:00, 17:00) au fost trecute în CIORNĂ în Metricool (nu se publică; Mădălin le poate șterge). Spec-urile lor sunt mutate în `anulate/2026-11-30/`, manifestele au `status: anulat`.
- `STOP.txt` pus în rădăcină: rulările automate nu creează și nu publică nimic până se șterge.
- Programate în loc (Atent Ales 8391098, 5 rețele + Pinterest):
  - 10:40 TEST stil mixt cu post-procesare (contrast +14%, luminozitate +3,5%, saturație +18%, decupare 2%, vignetă): peria rotativă, fișier `test_postprocesare/AA_20261130_1040_PerieRotativaTest.mp4`. Metricool 447320989 / Pinterest 447321015.
  - 12:00 UscatorButon (ilustrații Figma, Jessica) 447310591 / 447310604
  - 14:00 PrizaRetractabila (Figma, Daniel; voce refăcută 2×) 447339242 / 447339270
  - 16:00 TrusaColega (ilustrații fal FLUX, Aria) 447326818 / 447326839
  - 18:00 PompaBidon (FLUX, George; refăcut 2×) 447339299 / 447339326
  - 20:30 PicioareIarna (FLUX; Callum a citit greșit „AtentAles” de 4 ori → voce Sarah) 447350113 / 447350139
- Figma: creditele s-au terminat după 9 ilustrații (resetare 01.12 00:00 UTC). FLUX (fal-ai/flux/schnell) a mers; peste ilustrațiile FLUX se pune `titlu_cutie` (capul personajului ajunge sub titlu).

## Formatul nou aplicat, 30.11 ~12:55 (confirmat de Mădălin)
- În ciornă (Metricool): toate postările vechi de la 14:00, 16:00, 18:00, 20:30. Spec-urile lor sunt în `anulate/2026-11-30/`.
- Programate azi în formatul nou (Atent Ales 8391098, 5 rețele + Pinterest), toate în ZONA SIGURĂ:
  - 14:00 priză încastrată wireless Qi — demo `AA_DEMO_20261130_PrizaSedinta2Min` (Will, Multilingual, hook „cronometru”)
  - 16:00 perie rotundă cu husă — demo `AA_DEMO_20261130_PerieRotundaMama` (Corina, hook „nu_cere”)
  - 18:00 `AA_20261130_1800_PrizaMitBirou` — priză retractabilă argintie (Adam, Multilingual, hook „mit”)
  - 20:30 `AA_20261130_2030_StylerScrisoare` — styler 7 în 1 (Aria, hook „scrisoare”)
- Publicate deja azi: 07:00, 08:30, 10:40 (test post-procesare), 12:00 (ilustrat Figma).
- `STOP.txt` scos: rulările automate continuă din 00:13 cu 6 clipuri/zi pentru 01.12 (prompt-ul sarcinii programate actualizat).
- Pozele evitate: ondulator triplu (aproape toate au promisiuni), perie ondulantă LCD (pozele nu corespund fișei: 14 trepte/1200 W vs 60 W).
