# Plan rulare 25.12 — testul „istoria lucrurilor” (blocat de ElevenLabs)
Orele 25.12: AA 08:05 / 17:03, AK 08:17 / 17:27.
Cele 4 clipuri scrise pe 18.12 se mută la primul slot liber când revin creditele.

## Rularea de 00:13 (25.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (24.12 22:14 UTC): `quota_exceeded`, 0 din 90 000. `istoria.yml` pornit manual (dispatch).
- Metricool: nimic programat 25–26.12 pe Atent Ales și ATOMKIT. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Nu s-au scris clipuri noi. Fără notificare (situație neschimbată; raportul de seară a plecat pe 24.12 la 20:13, cu întrebarea despre continuarea testului — fără răspuns încă).
- Rularea de 05:13: testul de credite întâi; dacă e ok, 25.12 (AA 08:05, AK 08:17 dacă încap; altfel serile AA 17:03 / AK 17:27) cu clipurile din 18.12, apoi 26.12.

## Rularea de 05:13 (25.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (25.12 03:14 UTC): `quota_exceeded`, 0 din 90 000. `istoria.yml` pornit (dispatch) → aceleași 4 erori de cotă.
- Metricool: nimic programat 25–26.12 pe Atent Ales (8391098) și ATOMKIT (8595258). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Sloturile de dimineață 25.12 (AA 08:05, AK 08:17) se pierd; nu s-au scris clipuri noi. Fără notificare (situație neschimbată, raportul zilnic pleacă la 20:13).
- Rularea de 10:13: testul de credite întâi; dacă e ok, serile 25.12 (AA 17:03 / AK 17:27) cu clipurile din 18.12, apoi 26.12; plus metricile 24/72 h și `studio.py analiza`.

## Rularea de 10:13 (25.12) — tot blocat (ElevenLabs 0 credite); analiza făcută
- STOP.txt: nu există. Test ElevenLabs (25.12 08:20 UTC; primul dispatch anulat de Actions la checkout, reluat): `quota_exceeded`, 0 din 90 000. `istoria.yml` pornit (dispatch).
- Metricool: nimic programat 25–26.12 pe Atent Ales (8391098) și ATOMKIT (8595258). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Metrici: nicio postare nouă din 17.12 → nimic nou în ferestrele de 24 h / 72 h. `studio.py analiza`: neschimbat (0/6 peste ținta 5 000; Facebook mediana 201; cel mai bun hook „ghicește”, mediana 686).
- Nu s-au scris clipuri noi. Fără notificare (situație neschimbată; raportul vine la 20:13).
- Rularea de 15:13: testul de credite întâi; dacă e ok, seara 25.12 (AA 17:03 / AK 17:27) doar dacă încape, altfel 26.12 cu clipurile din 18.12.

## Rularea de 15:13 (25.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (25.12 13:14 UTC): `quota_exceeded`, 0 din 90 000. `istoria.yml` pornit (dispatch).
- Metricool: nimic programat 25–26.12 pe Atent Ales (8391098) și ATOMKIT (8595258). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Serile 25.12 (AA 17:03 / AK 17:27) se pierd; nu s-au scris clipuri noi. Fără notificare acum (situație neschimbată; raportul vine la 20:13).
- Rularea de 20:13: testul de credite întâi; dacă e ok, 26.12 cu clipurile din 18.12; raportul de seară către Mădălin (blocaj ElevenLabs, întrebarea despre test, reînnoirea pe 29.12 → reamintire pe 28.12, colecția „Cadouri de Crăciun”).

## Rularea de 20:13 (25.12) — CREDITELE AU REVENIT; 26.12 programat complet
- STOP.txt: nu există. Test ElevenLabs (25.12 18:14 UTC): `ok: true`, status 200. `istoria.yml` (dispatch 18:14 UTC) a randat cele 4 clipuri din 18.12, fără erori (~1 460 de credite; soldul exact nu se poate citi, `sold_elevenlabs.py` → 401).
- Voce: potrivire 0,905–0,951, diferențele sunt doar de transcriere (cifre, „habarnai”, „atom kit”). Planșele `cadre.jpg` verificate: zona sigură ok, produsul pe pozele de pe site.
- Clipurile NU au fost redenumite (redenumirea = rerandare și credite duble): s-au programat cu ID-urile din 18.12 și data mutată pe 26.12 (`metricool_postare.py … <ora>` + data înlocuită în JSON).
- Programat pe 26.12 (vezi `clipuri/2026-12-26/plan_rulare.md`).
- Notificare trimisă (raportul de seară).
