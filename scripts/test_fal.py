"""Test fal.ai: cheia există? Generează 3 ilustrații de probă (2 scene cu aceeași protagonistă + 1 cu obiecte),
exact cum le cere motorul (povestio/ai_imagini.py), ca să comparăm calitatea cu Figma. Cheia nu se scrie nicăieri."""
import json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from povestio import ai_imagini

out = Path("verificari/test_fal"); out.mkdir(parents=True, exist_ok=True)
rez = {"cheie": "exista" if os.environ.get("FAL_KEY") else "LIPSESTE secretul FAL_KEY", "imagini": {}}
pers = ("a woman about 55 years old with shoulder-length auburn-brown hair, wearing a cream knit sweater")
scene = {
    "1_masa_craciun": {"ilustratie": "She sets a festive Christmas dinner table for the whole family in a cozy dining room, tired but smiling"},
    "2_oglinda_dimineata": {"ilustratie": "In the morning she stands at a bathroom mirror with damp hair, a plain unbranded rose-gold hair styling tool on the counter"},
    "3_cutie_sub_brad": {"ilustratie": "An elegant rose-gold gift box with a satin ribbon under a decorated Christmas tree with warm lights, no people",
                          "ilustratie_personaj": False},
}
if os.environ.get("FAL_KEY"):
    cfg = {"model": "fal-ai/flux/schnell", "seed": 11}
    (out / "_cache").mkdir(exist_ok=True)
    for nume, sc in scene.items():
        t = time.time()
        p = ai_imagini.genereaza(sc, cfg, out / "_cache", pers)
        if p:
            (out / f"{nume}.png").write_bytes(Path(p).read_bytes())
            rez["imagini"][nume] = f"OK ({time.time() - t:.1f} s)"
        else:
            rez["imagini"][nume] = "EROARE (vezi logul workflow-ului)"
    for f in (out / "_cache").glob("*"):
        f.unlink()
    (out / "_cache").rmdir()
rez["aprobat"] = False  # devine true doar după verificarea vizuală (Claude / Mădălin)
(out / "rezultat.json").write_text(json.dumps(rez, ensure_ascii=False, indent=1))
print(json.dumps(rez, ensure_ascii=False, indent=1))
