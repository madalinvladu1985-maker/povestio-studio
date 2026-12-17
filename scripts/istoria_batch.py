"""GitHub Actions: pentru fiecare istoria/<id>.json nerandat (sau cu v mai mare): voce → randare → transcriere → release → publicat/<id>.json.
Verdict voce: verificari/istoria/<id>/comparatie.json (ok / de_ascultat / respins); planșa: verificari/istoria/<id>/cadre.jpg"""
import difflib, json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path[:0] = [".", "scripts"]
from istoria import cuvinte, rostit
from povestio.compara_voce import _cuvinte
REPO = os.environ["GITHUB_REPOSITORY"]; OUT = Path("iesire"); OUT.mkdir(exist_ok=True); m = None
def ruleaza(*a):
    r = subprocess.run(a, capture_output=True, text=True); print(r.stdout)
    if r.returncode: raise RuntimeError((r.stderr or r.stdout)[-400:])
erori = []
for f in sorted(Path("istoria").glob("*.json")):
    sp = json.loads(f.read_text()); cid = sp["id"]; man = Path("publicat") / f"{cid}.json"
    if sp.get("stop") or (man.exists() and json.loads(man.read_text()).get("v", 0) >= sp["v"]): continue
    try:
        ruleaza(sys.executable, "scripts/istoria.py", "voce", str(f)); mp4 = OUT / f"{cid}.mp4"
        ruleaza(sys.executable, "scripts/istoria.py", "render", str(f), str(mp4)); d = Path("verificari/istoria") / cid
        ruleaza(sys.executable, "scripts/istoria.py", "cadre", str(f), str(d / "cadre.jpg"), "24")
        if m is None:
            from faster_whisper import WhisperModel
            m = WhisperModel("medium", device="cpu", compute_type="int8")
        import numpy as np
        pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(d / "voce.wav"), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
        seg, _ = m.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, language="ro", word_timestamps=True)
        w = [x for s in seg for x in s.words]; tr = "".join(x.word for x in w).strip(); a, b = _cuvinte(rostit(cuvinte(sp["scene"])).replace("u-se-be", "USB").replace("U-se-be", "USB")), _cuvinte(tr)
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False); dif = [[" ".join(a[i:j]), " ".join(b[k:l])] for o, i, j, k, l in sm.get_opcodes() if o != "equal"]
        r = round(sm.ratio(), 3); slabe = [[x.word.strip(), round(x.probability, 2)] for x in w if x.probability < .5]
        (d / "comparatie.json").write_text(json.dumps(dict(verdict="ok" if not dif else "de_ascultat" if r > .9 else "respins", potrivire=r, diferente=dif, incredere_mica=slabe, transcriere=tr), ensure_ascii=False, indent=1))
        tag = "clipuri-" + sp["programare"]["data"]
        if subprocess.run(["gh", "release", "view", tag], capture_output=True).returncode: ruleaza("gh", "release", "create", tag, "--title", f"Povestio {tag[8:]}", "--notes", "Clipuri generate automat de Povestio.")
        ruleaza("gh", "release", "upload", tag, *[str(mp4.with_suffix(e)) for e in (".mp4", ".jpg", ".srt")], "--clobber")
        u = f"https://github.com/{REPO}/releases/download/{tag}/{cid}"; inf = json.loads(mp4.with_suffix(".info.json").read_text())
        man.write_text(json.dumps(dict(id=cid, v=sp["v"], format="istoria", spec=str(f), programare=sp["programare"], platforme=sp["platforme"], produs=sp["produs"], voce=["elevenlabs", sp["voce_nume"]], status="gata_de_programat",
            **inf, video_url=u + ".mp4", coperta_url=u + ".jpg", srt_url=u + ".srt", actualizat=datetime.now(timezone.utc).isoformat(timespec="seconds")), ensure_ascii=False, indent=2)); print(cid, "OK", r, dif)
    except Exception as e: erori.append(f"{cid}: {e}"); print("EROARE", erori[-1])
Path("verificari/istoria").mkdir(parents=True, exist_ok=True); Path("verificari/istoria/erori.json").write_text(json.dumps(dict(data=datetime.now(timezone.utc).isoformat(timespec="seconds"), erori=erori), ensure_ascii=False, indent=1))
