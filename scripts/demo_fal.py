"""Demo „istoria lucrurilor”: voci (fal.ai), ilustrații și pozele produsului, cerute în verificari/cerere_demo.json.
Ieșire: verificari/demo/<id>/ (voce_*.mp3 + cuvinte_*.json, img_*.jpg, poza_*.jpg, rezultat.json)."""
import concurrent.futures as cf
import json, os, time
from pathlib import Path
import requests

c = json.load(open("verificari/cerere_demo.json"))
out = Path("verificari/demo") / c["id"]; out.mkdir(parents=True, exist_ok=True)
H = {"Authorization": f"Key {os.environ['FAL_KEY']}", "Content-Type": "application/json"}
rez = {}

def fal(model, corp, cale, camp):
    if cale.exists():
        return "exista"
    r = requests.post(f"https://fal.run/{model}", headers=H, json=corp, timeout=240)
    if r.status_code != 200:
        return f"HTTP {r.status_code}: {r.text[:300]}"
    d = r.json(); d = d[camp][0] if isinstance(d[camp], list) else d[camp]
    cale.write_bytes(requests.get(d["url"], timeout=120).content)
    return "OK"

with cf.ThreadPoolExecutor(6) as ex:
    f = {}
    for n, v in {k: v for k, v in c.get("voci", {}).items() if v}.items():
        f[f"voce_{n}"] = ex.submit(fal, v["model"], v["corp"], out / f"voce_{n}.mp3", "audio")
    for n, v in c.get("imagini", {}).items():
        f[f"img_{n}"] = ex.submit(fal, v["model"], v["corp"], out / f"img_{n}.jpg", "images")
    for n, x in f.items():
        try: rez[n] = x.result()
        except Exception as e: rez[n] = str(e)[:300].replace(os.environ["FAL_KEY"], "***")
for n, u in c.get("poze", {}).items():
    (out / f"poza_{n}.jpg").write_bytes(requests.get(u + "&width=1400", headers={"User-Agent": "Mozilla/5.0"}, timeout=60).content)
if c.get("piper"):   # voce locală open-source, fără credite: fiecare propoziție separat
    import subprocess
    P = c["piper"]; subprocess.run(["python", "-m", "piper.download_voices", P["model"], "--download-dir", "/tmp"], check=True)
    for i, (t, ls) in enumerate(P["propozitii"]):
        subprocess.run(["python", "-m", "piper", "-m", P["model"], "--data-dir", "/tmp", "--length-scale", str(ls), "--noise-scale", "0.6",
                        "--noise-w-scale", "0.7", "-f", str(out / f"voce_{i:02d}.wav"), "--", t], check=True)
if c.get("voci") or c.get("piper"):
    from faster_whisper import WhisperModel
    import subprocess
    import numpy as np
    def audio(p):  # ca în transcrie.py: decodare prin ffmpeg, nu prin PyAV
        b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(b, np.int16).astype(np.float32) / 32768
    m = WhisperModel("medium", device="cpu", compute_type="int8")
    for p in sorted(x for x in out.glob("voce_*") if x.suffix in (".mp3", ".wav")):
        j = out / (p.stem.replace("voce_", "cuvinte_") + ".json")
        if j.exists(): continue
        s, i = m.transcribe(audio(p), language="ro", word_timestamps=True)
        j.write_text(json.dumps({"durata": i.duration, "cuvinte": [[w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)] for x in s for w in x.words]}, ensure_ascii=False))
(out / "rezultat.json").write_text(json.dumps(rez, ensure_ascii=False, indent=1)); print(rez)
