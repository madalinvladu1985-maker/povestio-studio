"""Orele variabile de publicare (Mădălin, 12.12.2026), din 14.12.2026.

Atent Ales (AA) și ATOMKIT (AK): câte 2 clipuri pe zi,
  - dimineața, la o oră între 08:00 și 08:59;
  - seara, la o oră între 17:00 și 17:59;
cu altă oră în fiecare zi.

Din 18.12.2026 (Mădălin, 17.12): ferestrele sunt 08:00–08:30 și 17:00–17:30, cu altă oră în fiecare zi
(≥ 5 minute față de ziua precedentă, ≥ 10 minute între branduri, dacă ATOMKIT e activ).

Reguli (deterministe, deci orice rulare a agentului obține aceleași ore pentru aceeași zi):
  - ora unui slot diferă cu cel puțin 10 minute față de același slot din ziua precedentă, pe același brand;
  - în aceeași zi, Atent Ales și ATOMKIT sunt la cel puțin 15 minute distanță în aceeași fereastră.

Folosire: python -m povestio.ore_zilnice 2026-12-14 [nr_zile]
"""
from __future__ import annotations

import json
import random
import sys
from datetime import date, timedelta

START = date(2026, 12, 14)          # prima zi fără nimic programat când s-a cerut schimbarea
FERESTRE = {"dimineata": (8 * 60, 8 * 60 + 59), "seara": (17 * 60, 17 * 60 + 59)}
DIF_ZI = 10                          # minute față de ziua precedentă (același brand, același slot)
DIF_BRAND = 15                       # minute între Atent Ales și ATOMKIT în aceeași zi
START_INGUST = date(2026, 12, 18)
FERESTRE_INGUSTE = {"dimineata": (8 * 60, 8 * 60 + 30), "seara": (17 * 60, 17 * 60 + 30)}
BRANDURI = ("AA", "AK")

_cache: dict[date, dict] = {}


def _hhmm(m: int) -> str:
    return f"{m // 60:02d}:{m % 60:02d}"


def _min(zi: date) -> dict:
    """{'AA': {'dimineata': minute, 'seara': minute}, 'AK': {...}} pentru zi (zi >= START)."""
    if zi in _cache:
        return _cache[zi]
    ieri = _min(zi - timedelta(days=1)) if zi > START else None
    out = {b: {} for b in BRANDURI}
    ingust = zi >= START_INGUST
    dif_zi, dif_brand = (5, 10) if ingust else (DIF_ZI, DIF_BRAND)
    for slot, (a, z) in (FERESTRE_INGUSTE if ingust else FERESTRE).items():
        r = random.Random(f"ore-{zi.isoformat()}-{slot}")
        for b in BRANDURI:
            cand = [m for m in range(a, z + 1)
                    if (ieri is None or abs(m - ieri[b][slot]) >= dif_zi)
                    and all(abs(m - out[o][slot]) >= dif_brand for o in BRANDURI if slot in out[o])]
            out[b][slot] = r.choice(cand)
    _cache[zi] = out
    return out


def ore(zi: date | str, brand: str = "AA") -> dict | None:
    """Orele zilei pentru brand ('AA' = Atent Ales, 'AK' = ATOMKIT): {'dimineata': 'HH:MM', 'seara': 'HH:MM'}.
    Întoarce None pentru zilele de dinainte de START (atunci rămân orele vechi)."""
    zi = date.fromisoformat(zi) if isinstance(zi, str) else zi
    if zi < START:
        return None
    b = {"atentales": "AA", "atomkit": "AK"}.get(brand.lower(), brand.upper())
    return {s: _hhmm(m) for s, m in _min(zi)[b].items()}


if __name__ == "__main__":
    d0 = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else START
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    for i in range(n):
        z = d0 + timedelta(days=i)
        print(json.dumps({"zi": z.isoformat(), "atent_ales": ore(z, "AA"), "atomkit": ore(z, "AK")}, ensure_ascii=False))
