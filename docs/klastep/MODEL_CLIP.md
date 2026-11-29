# Structura unui clip compact (KLASTEP)

Fișierul `scripts/clipuri_compacte/KL_<data>_<HHMM>_<Nume>.py` conține un singur dict `CLIP = {...}`. `python scripts/fac_spec.py <fișier>` îl transformă în spec-ul complet `clipuri/<data>/<id>.json` (adaugă finalul „studio”, textele pe rețele, linkurile UTM).

```python
CLIP = {
 "id": "KL_20261202_0730_SonarCopca",
 "brand": "klastep",
 "data": "2026-12-02", "ora": "07:30",
 "handle": "sonar-portabil-klastep-xf-08",      # din catalog/klastep.json, doar produse disponibile
 "poza": 0,                                        # poza principală din fișă
 "categorie": "pescuit", "categorie_titlu": "Sonare și camere pentru pescuit",
 "unghi": "ce se vede sub copcă", "avatar": "pescarul la copcă",
 "stare_txt": "frig, răbdare, curiozitate", "stare": "iarna_copca", "hook_tip": "cifra",
 "tinta": 520,                                     # tinta_caractere_voce din `studio.py buget`
 "voce_id": "<din studio.py voci>",
 "personaj": "cadre reale Pexels (lac înghețat)",
 "fapte": ["<fapt 1 copiat din fișă>", "<fapt 2>", "<fapt 3>"],
 "cta_sus": "<scurt, ex. Vezi adâncimea înainte să arunci>",
 "cta_ecran": "<rândul 1>,\n*<rândul 2, italic>*",
 "cta_voce": "Vezi sonarele pe KLASTEP.ro.",         # ≤ 8 cuvinte
 "cta_eticheta": "Produsul din clip",
 "fapte_scurte": ["<≤3 cuvinte>", "<≤3 cuvinte>", "<≤3 cuvinte>"],
 "cta_buton": "Vezi-l pe KLASTEP.ro",
 "text": "<hook>\n1. ...\n2. ...\n3. ...\n<CTA>",   # descrierea pentru rețele (fără „Conținut realizat cu ajutorul AI.” — se adaugă automat)
 "hashtaguri": "#pescuit #pescuitlacopca #sonar #klastep",
 "text_pin": "<text Pinterest, fără hashtaguri>",
 "titlu": "<titlu scurt TikTok/Facebook>", "titlu_yt": "<titlu YouTube ≤ 100 caractere>",
 "comentariu": "<întrebare pentru comentarii>",
 "scene": [
  {"tip": "hook",
   "video_ai": {"imagine": "<scenă fotorealistă în engleză, fără text/logo>", "miscare": "<ce se mișcă, cameră lentă>", "seed": 7},
   "video": {"pexels": 0, "x": 0.5, "start": 0},        # rezerva dacă fal.ai nu merge
   "eticheta": "IARNA, LA COPCĂ", "culoare_eticheta": "coral",
   "ecran": "<hook scurt>\n*<a doua parte>*", "marime_ecran": 86,
   "voce": "<hook ≤ 12 cuvinte>. <bucla deschisă>.", "pauza": 0.15},
  {"tip": "explica", "video": {"pexels": 0, "x": 0.5}, "eticheta": "1", "culoare_eticheta": "albastru",
   "ecran": "...", "marime_ecran": 88, "voce": "Primul. ...", "pauza": 0.15},
  {"tip": "explica", "video": {"pexels": 0, "x": 0.5}, "eticheta": "2", "culoare_eticheta": "teal",
   "ecran": "...", "marime_ecran": 100, "voce": "<întrebarea de la mijloc?> ...", "pauza": 0.15},
  {"tip": "explica", "imagine": {"url": "<imagini[i] din fișă>", "intreaga": True}, "eticheta": "3", "culoare_eticheta": "coral",
   "ecran": "...", "marime_ecran": 100, "voce": "<produsul, doar fapte din fișă>", "pauza": 0.15},
  {"tip": "explica", "video": {"pexels": 0, "x": 0.5}, "eticheta": "TRIMITE", "culoare_eticheta": "coral",
   "ecran": "Trimite clipul\n*<cui>*", "marime_ecran": 76,
   "voce": "<revenirea la hook>. <propoziția de brand KLASTEP>.", "pauza": 0.2}
 ],
 "aspect": {"titlu_cutie": True, "pasi_y": 1120, "pauza_max": 0.2},
}
```

Reguli de completare:
- `pexels`: ID-uri verificate (scrie-le în `verificari/cerere_broll.txt`, push, uită-te la `verificari/broll/<id>/cadre.jpg`).
- Scenele cu `imagine` folosesc doar pozele din fișa produsului, întregi, fără pozele cu text promoțional.
- Numerele se scriu în litere în `voce` („cinci inch”) și în cifre pe ecran.
- `studio.py verifica` respinge: hook peste 12 cuvinte, „Pasul unu” în voce, CTA peste 8 cuvinte, hashtaguri interzise, formulări de vânzare agresivă, texte care seamănă cu alt clip.
