# Plan rulare 28.12 — „istoria lucrurilor”
Orele 28.12 (`ore_zilnice`): AA 08:15 / 17:16, AK 08:03 / 17:05.

## Rularea de 10:13 (26.12) — Atent Ales 28.12 complet
- STOP.txt: nu există. ElevenLabs: randarea a mers (ultimul test `ok: true`, 25.12 22:14 UTC). ATOMKIT: rețele neschimbate (tiktok, facebook). Fără erori de publicare pe 26–27.12 (26.12 08:13 și 08:25 publicate pe toate rețelele).
- Spec: `scripts/istoria_spec_20261228.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261228` (alese: tel_caramida3 = tel_caramida2 decupat, ca să scoată un personaj din fundal care semăna cu o persoană publică; tel_noapte2, tel_azi1, par_masa2, par_ny1, par_azi1; tel_noapte1 și par_ny2 respinse pentru text).
- Personaje noi în `scripts/istoria.py`: `telefon` (telefonul-cărămidă), `placa` (placa de păr roz).
- Pozele prizei late (1400×1400) se pun în scene `card` (decupaj), nu `imagine` — `cadru()` taie pătratul la 9:16 și produsul nu încape.
- Randat de `istoria.yml` fără erori. Voce: potrivire 0,966 și 0,974; diferențe doar de transcriere („800”, „cămăș”). Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site în 3 scene + CTA.

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | ID-uri Metricool |
|---|---|---|---|---|---|---|
| Atent Ales 8391098 | 08:15 | AA_20261228_0815_TelefonCaramida | priză în blat ATOMKIT wireless Qi, 2 Schuko + 2 USB-A + USB-C, capac glisant (poze 1, 5, 2) | Cristi Romana | „Primul telefon mobil cântărea cât o cărămidă!” (DynaTAC: ~790 g, 30 min de vorbit, 10 ore de încărcat) | 486488065 (IG/FB/YT/Threads), 486488081 (TikTok), 486488094 (Pinterest) |
| Atent Ales 8391098 | 17:16 | AA_20261228_1716_ParulCalcat | placa de păr cu ecran LCD și set cadou (MV87; poze 3, 6, 0) | Corina Ioana | „Bunicile își călcau părul cu fierul de haine!” (New York, 1964) | 486488384, 486488396, 486488413 |

- Surse: en.wikipedia.org/wiki/DynaTAC, mobilephonemuseum.com/phone-detail/dynatac-8000x; designyoutrust.com (foto Glen Oaks, Queens, 23.12.1964), refinery29.com (fierul de haine pe masa de călcat, anii '60).
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964. Nu le repeta.
- Analiza 10:13: nicio metrică nouă de înregistrat — între 18 și 25.12 nu s-a publicat nimic (ElevenLabs fără credite); primele clipuri „istoria” au ieșit azi la 08:13/08:25, se măsoară la 24 h mâine. `studio.py analiza`: țintă 5 000, 0/6; mediane: hook `ghiceste` 686, `brand_atomkit` 631, Facebook 201.
- Următoarea rulare (15:13): ATOMKIT 28.12 (08:03 și 17:05) — `AK_20261228_<HHMM>_IST05/06_…`, voce masculină diferită (nu Cristi Romana, nu Daniel/Bogdan de pe 27.12 dacă se poate: Liviu Mihai), povești noi, priză ATOMKIT nefolosită pe 27–28.12 (nu retractabila 1 Schuko + wireless, nu blat 2 Schuko ON/OFF, nu blat Qi cu capac glisant; ex. priza încastrabilă Qi albă sau One Z negru mat).
