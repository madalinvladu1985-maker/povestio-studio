# Plan rulare 18.12 — prima zi a testului „istoria lucrurilor” (4 clipuri)
| Ora | Brand | Clip | Voce | Stare |
|---|---|---|---|---|
| 08:12 | ATOMKIT | `AK_20261218_0812_IST01_UsbDinPrima` | Bogdan Gamaleț | scris, fără voce |
| 08:22 | Atent Ales | `AA_20261218_0822_PrizaDeOSutaDeAni` | Daniel Mihai | scris, fără voce |
| 17:06 | Atent Ales | `AA_20261218_1706_ParulCuAspiratorul` | Gabriela | scris, fără voce |
| 17:20 | ATOMKIT | `AK_20261218_1720_IST02_TeslaFaraFir` | Cristi Romana | scris, fără voce |

## Rularea de 20:13 (17.12) — blocat doar de ElevenLabs; raport de seară trimis
- STOP.txt: nu există. Test ElevenLabs (17.12 20:14): `quota_exceeded`, 0 credite din 90 000 (aceeași cotă ca înainte → cheia din GitHub pare neschimbată). Randarea nu s-a repornit: ar fi căzut la fel.
- Postarea de azi 17:35 (Atent Ales): publicată pe toate cele 6 rețele. Threads la priza de 08:16 rămâne căzut după repostare (nu se mai repostează). ATOMKIT: rețele neschimbate (tiktok, facebook).
- Metricool: NIMIC programat din 18.12 încolo, pe niciun brand.
- Metricile Facebook din 15–16.12 sunt identice cu cele de la 10:13 → neînregistrate din nou.
- La rularea de 00:13: întâi testul de credite; dacă e ok, dispatch `istoria.yml`, verificare (cadre + comparatie.json), programare. Altfel, sloturile de dimineață se pierd și clipurile se mută la primul slot liber; pentru 17:06/17:20 ultima șansă sigură e rularea de 10:13 (15:13 la limită).

## Rularea de 00:13 (18.12) — blocat doar de ElevenLabs
- STOP.txt: nu există. Test ElevenLabs (18.12 00:14): `quota_exceeded`, 0 din 90 000. `istoria.yml` nu a fost repornit (ar fi căzut la fel).
- Metricool: nimic programat din 18.12 încolo, pe niciun brand. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Nu s-au scris clipuri noi pentru 19.12: cele 4 de mai sus așteaptă vocea, iar cele care pierd ora se mută pe sloturile din 19.12 (Atent Ales 08:11 / 17:14, ATOMKIT 08:28 / 17:25), cu ID și `programare` schimbate.
- Rularea de 05:13: ultima șansă pentru 08:12 / 08:22 azi. Întâi testul de credite; dacă e ok, dispatch `istoria.yml`, cadre + comparatie.json, programare.
- De făcut pe 18.12: la 10:13 analiza testului TikTok scurt (_TT, 11–17.12), cu raportul către Mădălin în notificarea de seară.

## Rularea de 05:13 (18.12) — blocat doar de ElevenLabs
- STOP.txt: nu există. Test ElevenLabs (18.12 05:14): `quota_exceeded`, 0 din 90 000. `istoria.yml` nu a fost repornit (ar fi căzut la fel).
- Metricool: nimic programat 18–20.12 pe niciun brand. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Sloturile de azi 08:12 (ATOMKIT) și 08:22 (Atent Ales) sunt pierdute: `AK_…_IST01_UsbDinPrima` și `AA_…_PrizaDeOSutaDeAni` se mută pe sloturile de dimineață din 19.12 (ATOMKIT 08:28, Atent Ales 08:11) când revin creditele (ID și `programare` schimbate atunci).
- Rularea de 10:13: testul de credite întâi; dacă e ok, randare pentru 17:06 / 17:20 azi. Apoi analiza testului TikTok scurt (_TT, 11–17.12).

## Rularea de 10:13 (18.12) — tot blocat (ElevenLabs 0 credite); analiza făcută, Mădălin anunțat
- STOP.txt: nu există. Test ElevenLabs (18.12 10:14): `quota_exceeded`, 0 din 90 000. `istoria.yml` pornit manual (dispatch), cum cere documentul; va cădea la fel până se schimbă cheia.
- Metricool: nimic programat 18–20.12 pe niciun brand. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Azi nu s-a publicat nimic pe niciun brand (08:12/08:22 pierdute). 17:06 / 17:20: ultima șansă e rularea de 15:13 (randare ~10–15 min + programare).
- Metrici înregistrate (20 de măsurători, TikTok + Facebook, postările 15–17.12): `performanta/metrici/2026-12-18.json`.
- **Concluzia testului TikTok scurt (_TT, 11–16.12):**
  - ATOMKIT: _TT 11–14.12 (12 clipuri, 15–19 s) mediana ~684 viz. vs bază 07–10.12 (12 clipuri, 24–31 s) ~676. Timp mediu 3 s vs ~2 s. _TT 15–16.12 au scăzut la 240–253 (tot _TT, deci nu lungimea e cauza).
  - Atent Ales: _TT (16 clipuri) mediana ~73 vs bază ~73,5; timpul mediu nu e raportat de Metricool.
  - Vizionări complete ~0 la ambele. → Clipul scurt e privit cu ~1 s mai mult, dar nu aduce vizualizări în plus. Propunere: renunțăm la versiunea separată _TT (o singură randare pe slot = mai puține credite); formatul nou „istoria” are oricum ≤ 25 s. Raportat lui Mădălin în notificarea de seară.
- Facebook 17.12: priza 08:16 = 0 viz., placa 17:35 = 2 viz. la 16–26 h (la 15–16.12 cadourile de seară aveau 200+) → probabil date nereîmprospătate; reverifică la 10:13 mâine.
- Notificare trimisă la 10:13 (azi nu s-a publicat nimic; fără cheia nouă se pierd și 17:06/17:20). La 15:13: fără notificare dacă situația e neschimbată; la 20:13: raportul de seară cu concluzia _TT.

## Rularea de 15:13 (18.12) — tot blocat (ElevenLabs 0 credite)
- STOP.txt: nu există. Test ElevenLabs (18.12 15:14): `quota_exceeded`, 0 din 90 000. `istoria.yml` pornit manual (dispatch).
- Metricool: nimic programat 18–20.12 pe niciun brand. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Sloturile de azi 17:06 (Atent Ales) și 17:20 (ATOMKIT) sunt pierdute: `AA_…_ParulCuAspiratorul` și `AK_…_IST02_TeslaFaraFir` se mută pe sloturile de seară din 19.12 (Atent Ales 17:14, ATOMKIT 17:25) când revin creditele (ID și `programare` schimbate atunci, ca să nu pornească o randare care cade).
- Fără notificare (situație neschimbată față de 10:13). La 20:13: raportul de seară (fără cheia nouă, nimic programat pe 19.12) + concluzia testului _TT.

## Rularea de 20:13 (18.12) — tot blocat (ElevenLabs 0 credite); raportul de seară trimis
- STOP.txt: nu există. Test ElevenLabs (18.12 20:14): `quota_exceeded`, 0 din 90 000 (aceeași cheie …dd3b). `istoria.yml` pornit manual (dispatch).
- Metricool: nimic programat 18–20.12 pe niciun brand. ATOMKIT: rețele neschimbate (tiktok, facebook).
- Sloturile 19.12: Atent Ales 08:11 / 17:14, ATOMKIT 08:28 / 17:25. Cele 4 clipuri scrise (din 18.12) se mută acolo când revin creditele (ID + `programare` schimbate atunci). Nu s-au scris clipuri noi (ar fi blocate la fel).
- Rularea de 00:13: testul de credite întâi; dacă e ok, mută cele 4 clipuri pe 19.12, push, randare, verificare, programare.
