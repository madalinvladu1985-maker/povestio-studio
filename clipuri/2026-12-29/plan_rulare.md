# Plan rulare 29.12 — „istoria lucrurilor”
Orele 29.12 (`ore_zilnice`): AA 08:10 / 17:02, AK 08:30 / 17:30.

## Rularea de 00:13 (27.12) — Atent Ales 29.12 complet
- STOP.txt: nu există. ATOMKIT: rețele neschimbate (facebook, tiktok). Metricool: 27–28.12 complete pe Atent Ales, nimic pe 29.12 înainte de rulare.
- Spec: `scripts/istoria_spec_20261229.py`; ilustrații FLUX + poze: `verificari/demo/ist_20261229` (alese: mw_gigant2, mw_carat2, mw_azi2, can_bigudiuri2, can_bigudiuri1, can_azi1; can_somn1/2 au ieșit negre → nefolosite).
- Pozele produselor descărcate acum din CDN au alte variante decât planșa din `catalog/poze` (priza 1 Schuko are acum titluri pe poze: „Priză, USB și încărcare wireless”, „Încarci până la 3 dispozitive deodată”, „Lângă pat, fără prelungitoare” — toate conforme cu fișa; în clip sunt decupate sub titlu).
- Produse respinse: ondulatorul triplu MV85 (toate pozele cu texte promoționale: „Rezultate de salon”, „Premium”, înainte/după), peria rotativă MV88 (la fel).
- Voce: 17:02 v1 „de_ascultat” 0,934 (doar transcriere: „unicile”, „styler ul”). 08:10 v1 respins 0,86 („microondă”) → v2 cu „micro-unde” rostit pe silabe: 0,877, diferențe doar de transcriere („microonde”, „47 340”, „5.000”, „punct”) → acceptat. `compara_voce.py` nu normalizează numeralele (scade scorul la clipurile cu ani/cifre) — de îmbunătățit.
- Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site în 3 scene + CTA.

| Brand | Ora | Clip (ID) | Produs | Voce | Hook | ID-uri Metricool |
|---|---|---|---|---|---|---|
| Atent Ales 8391098 | 08:10 | AA_20261229_0810_CuptorulGigant (v2) | priză încorporabilă ATOMKIT wireless, 1 Schuko + 2 USB-A, neagră (poze 1, 3, 4) | Bogdan Gamaleț | „Primul cuptor cu microunde era cât un frigider!” (Radarange 1947: 340 kg, 5.000 $) | 487409639 (IG/FB/YT/Threads), 487409662 (TikTok), 487409676 (Pinterest) |
| Atent Ales 8391098 | 17:02 | AA_20261229_1702_CutiiDeSuc | styler și uscător 7 în 1 (MV12; poze 0, 2, 1) | Gabriela | „Bunicile își făceau părul cu cutii de suc!” (anii '60) | 487407150, 487407173, 487407205 |

- Surse: history.com/articles/microwave-oven-invention, livescience.com/57405-who-invented-microwave-oven.html, aps.org/apsnews/2015/10/first-patent-for-microwave; mentalfloss.com/article/92787/…, historiola.substack.com/p/the-history-of-orange-juice-can-curlers.
- Povești folosite până acum: Schuko 1926, USB nereversibil, uscatul cu aspiratorul, Tesla 1891, Ethernet/eterul, valurile Marcel, fierul în dulie/Hubbell, simbolul 1+0, telefonul-cărămidă, părul călcat 1964, Qi = „ci”, prăjitorul pe o parte, cuptorul cu microunde gigant, bigudiurile din cutii de suc. Nu le repeta.
- Următoarea rulare (05:13): ATOMKIT 29.12 (08:30 și 17:30) — `AK_20261229_<HHMM>_IST07/08_…`, voce masculină diferită (nu Bogdan; Cristi Romana sau Liviu Mihai), povești noi, priză ATOMKIT nefolosită pe 28–29.12 (nu blat Qi capac glisant, nu încastrabila Qi albă, nu blat 3 prize 18 W, nu încorporabila wireless 1 Schuko neagră).
