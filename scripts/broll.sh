#!/usr/bin/env bash
# Descarcă cadre video Pexels (licență Pexels: folosire comercială gratuită) după ID, fără cheie API.
# Intrare: verificari/cerere_broll.txt, câte un ID Pexels pe linie. Ieșire: verificari/broll/<id>/info.txt + cadre.jpg
set -u
mkdir -p verificari/broll /tmp/broll
grep -Eo '^[0-9]+' verificari/cerere_broll.txt | while read -r id; do
  out="verificari/broll/$id"; mkdir -p "$out"; f="/tmp/broll/$id.mp4"
  code=$(curl -sSL -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36" \
         -o "$f" -w "%{http_code} %{url_effective} %{content_type}" "https://www.pexels.com/download/video/$id/")
  echo "$code" > "$out/info.txt"
  if ffprobe -v error < /dev/null -show_entries stream=width,height:format=duration -of compact "$f" >> "$out/info.txt" 2>&1; then
    ffmpeg -nostdin -loglevel error -y -i "$f" -vf "fps=1/2,scale=-2:320,tile=6x1" -frames:v 1 "$out/cadre.jpg" || true
  fi
  ls -la "$f" >> "$out/info.txt"
done
