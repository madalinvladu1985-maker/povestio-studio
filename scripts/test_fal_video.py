"""Test hook animat fal.ai: schema modelului Kling + o generare de 5 s (~0,35 $)."""
import json, os, sys
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from povestio import fal_video
out = Path("verificari/test_fal_video"); out.mkdir(parents=True, exist_ok=True)
rez = {}
try:
    sch = requests.get("https://fal.ai/api/openapi/queue/openapi.json",
                       params={"endpoint_id": fal_video.MODEL_VIDEO}, timeout=30).json()
    comp = sch.get("components", {}).get("schemas", {})
    rez["input_fields"] = {k: list(v.get("properties", {}).keys()) for k, v in comp.items() if "Input" in k}
except Exception as e:
    rez["schema_err"] = str(e)
cfg = {"imagine": "A woman in her thirties in a cream knit sweater sits on a cozy sofa on a winter evening, candles and a Christmas tree with warm lights behind her",
       "miscare": "she smiles softly and wraps herself in a blanket, candle flames flicker, slow camera push-in", "seed": 5}
p = fal_video.hook_animat(cfg, out / "_cache", out / "jurnal.jsonl")
rez["video"] = "OK" if p else "EROARE (vezi logul)"
if p:
    (out / "hook_test.mp4").write_bytes(Path(p).read_bytes())
    os.system(f"ffmpeg -loglevel error -y -i {out/'hook_test.mp4'} -vf fps=1,scale=-2:320,tile=5x1 -frames:v 1 {out/'cadre.jpg'}")
    os.system(f"ffprobe -v error -show_entries stream=width,height:format=duration -of compact {out/'hook_test.mp4'} > {out/'info.txt'}")
for f in (out / "_cache").glob("*"): f.unlink()
(out / "rezultat.json").write_text(json.dumps(rez, ensure_ascii=False, indent=1))
print(json.dumps(rez, ensure_ascii=False, indent=1))
