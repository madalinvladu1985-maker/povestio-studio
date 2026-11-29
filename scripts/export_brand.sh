#!/usr/bin/env bash
# Povestio - exportă motorul curat pentru un alt brand, într-un depozit nou.
# Uz: bash scripts/export_brand.sh <brand> <domeniu> <director_destinatie>
#   ex: bash scripts/export_brand.sh klastep klastep.ro ../klastep-studio
# Copiază: motorul (povestio/, studio.py, scripts/ fără clipurile Atent Ales), fonturile, workflow-urile,
# brands/<brand>/, docs/<brand>/ (devine docs/), catalog/<brand>.json.
# NU copiază: clipurile, catalogul, statisticile, verificările, pozele sau documentele Atent Ales.
set -euo pipefail
BRAND="$1"; DOMENIU="$2"; DEST="$3"
SRC="$(cd "$(dirname "$0")/.." && pwd)"
[ -e "$DEST" ] && { echo "Destinația $DEST există deja; alege alt director."; exit 1; }
[ -f "$SRC/brands/$BRAND/brand.json" ] || { echo "Lipsește brands/$BRAND/brand.json"; exit 1; }
mkdir -p "$DEST"
cd "$SRC"
git ls-files povestio studio.py requirements.txt .gitignore fonts .github scripts \
  | grep -v '^scripts/clipuri_compacte/' \
  | grep -v '^\.github/workflows/test_gemini.yml$' \
  | grep -v -e '^scripts/spec_din_py.py$' -e '^scripts/export_brand.sh$' \
  | while read -r f; do mkdir -p "$DEST/$(dirname "$f")"; cp "$f" "$DEST/$f"; done
mkdir -p "$DEST/brands" "$DEST/docs" "$DEST/catalog" "$DEST/clipuri/demo" "$DEST/publicat" \
         "$DEST/verificari" "$DEST/performanta/metrici" "$DEST/scripts/clipuri_compacte" "$DEST/broll"
cp -r "brands/$BRAND" "$DEST/brands/$BRAND"
cp docs/"$BRAND"/*.md "$DEST/docs/"
[ -f "catalog/$BRAND.json" ] && cp "catalog/$BRAND.json" "$DEST/catalog/"
[ -d "scripts/clipuri_compacte/$BRAND" ] && cp scripts/clipuri_compacte/"$BRAND"/*.py "$DEST/scripts/clipuri_compacte/" || true
touch "$DEST/performanta/metrici/.gitkeep" "$DEST/publicat/.gitkeep" "$DEST/verificari/.gitkeep" "$DEST/clipuri/demo/.gitkeep" "$DEST/broll/.gitkeep"
date -u +%FT%TZ > "$DEST/catalog/cerere.txt"
# brandul implicit al motorului devine brandul nou
python3 - "$DEST" "$BRAND" "$DOMENIU" <<'PY'
import re, sys, pathlib
d, brand, dom = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
for p in list(d.rglob("*.py")) + list(d.rglob("*.yml")):
    s = p.read_text(encoding="utf-8"); o = s
    s = s.replace('"POVESTIO_BRAND", "atentales"', f'"POVESTIO_BRAND", "{brand}"')
    s = s.replace("'POVESTIO_BRAND', 'atentales'", f"'POVESTIO_BRAND', '{brand}'")
    s = s.replace('spec.get("brand", "atentales")', f'spec.get("brand", "{brand}")')
    s = s.replace('sp.get("brand", "atentales")', f'sp.get("brand", "{brand}")')
    s = s.replace('C.get("brand", "atentales")', f'C.get("brand", "{brand}")')
    s = s.replace("python scripts/catalog.py atentales.ro atentales", f"python scripts/catalog.py {dom} {brand}")
    s = re.sub(r'\n      - name: Catalog Klastep.*?\n        run: python scripts/catalog.py klastep.ro klastep\n', "\n", s, flags=re.S)
    s = s.replace('paths: ["catalog/cerere.txt", "catalog/cerere_klastep.txt"]', 'paths: ["catalog/cerere.txt"]')
    if p.name in ("mostre_voci.py",):
        s = s.replace("Vezi toate prizele încorporabile pe Atent Ales punct ro.", "Vezi toate sonarele pe site.").replace("Găsește aparate de masaj pe Atent Ales punct ro.", "Găsește echipamentele pe site.")
    s = s.replace("Mădălin", "proprietarul").replace("Madalin", "proprietarul")
    s = s.replace("https://atentales.ro", f"https://{dom}").replace('"atentales.ro"', f'"{dom}"')
    if s != o:
        p.write_text(s, encoding="utf-8")
(d / "README.md").write_text(f"# Povestio — {brand}\n\nMotorul de clipuri scurte Povestio, configurat pentru {dom}.\nPornire: `docs/PORNIRE.md`. Reguli zilnice: `docs/AGENT_ZILNIC.md`. Ghidul de conținut: `docs/GHID_NISA.md`.\n", encoding="utf-8")
PY
# verificare: nu trebuie să rămână date Atent Ales
if grep -rIl --exclude-dir=fonts -e "8391098" -e "6257903" -e "Mădălin" -e "Madalin" "$DEST" ; then
  echo "ATENȚIE: au rămas referințe la Atent Ales în fișierele de mai sus."; exit 2
fi
echo "Gata: $DEST"
