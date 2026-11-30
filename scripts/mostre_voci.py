"""Genereaza aceeasi fraza in romana cu mai multe voci feminine ElevenLabs si le noteaza dupa transcriere (claritate)."""
import json, os, subprocess, urllib.request
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
K = os.environ["ELEVENLABS_API_KEY"]
VOCI = {"Corina (actuala)": "gbLy9ep70G3JW53cTzFC", "Sarah": "EXAVITQu4vr4xnSDxMaL", "Laura": "FGY2WhTYpPnrIDTdsKH5",
        "Alice": "Xb7hH8MSUJpSbSDYk0k2", "Matilda": "XrExE9yKIg1WjnnlVkGX", "Jessica": "cgSgspJ2msm6clMCkdW9",
        "Lily": "pFZP5JQG7iQjIQuC4Bku", "Charlotte": "XB0fDUnXU5powFXDhCwa", "Aria": "9BWtsMINqrJLrRacOk9x"}
GEN = os.environ.get("GEN", "female")
if GEN == "male":
    # voci masculine standard ElevenLabs; genul se verifica prin frecventa vocii (F0), nu se presupune
    VOCI = {"Adam": "pNInz6obpgDQGcFmaJgB", "Brian": "nPczCjzI2devNBz1zQrb", "Daniel": "onwK4e9ZLuTAKqWW03F9",
            "George": "JBFqnCBsd6RMkjVDRZzb", "Callum": "N2lVS1w4EtoT3dr4eOWO", "Charlie": "IKne3meq5aSn9XLyUdCD",
            "Chris": "iP95p4xoKVk53GoZ742B", "Eric": "cjVigY5qzO86Huf0OWal", "Liam": "TX3LPaxmHKxFdv7VdQ7U",
            "Roger": "CwhRBWXzGAHq8TQ4Fs5s", "Will": "bIHbv24MWmeRgasZH58o", "Bill": "pqHfZKP75CvOlQylNhV4"}
if GEN == "ro":
    # 30.11 (Mădălin): voci ROMÂNEȘTI native din biblioteca publică ElevenLabs, adăugate în cont și testate pe Multilingual
    VOCI = {}
    for gen in ("male", "female"):
        u = f"https://api.elevenlabs.io/v1/shared-voices?page_size=12&language=ro&gender={gen}&sort=usage_character_count_1y"
        try:
            lst = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"xi-api-key": K}), timeout=60)).get("voices", [])
        except Exception as e:
            print("shared-voices", gen, e); lst = []
        for v in lst[:6]:
            nume = f"{gen[0].upper()}_{v.get('name','?')[:24]}"
            vid = v["voice_id"]
            try:
                body = json.dumps({"new_name": f"RO {v.get('name','')[:30]}"}).encode()
                r = json.load(urllib.request.urlopen(urllib.request.Request(
                    f"https://api.elevenlabs.io/v1/voices/add/{v['public_owner_id']}/{vid}", data=body,
                    headers={"xi-api-key": K, "Content-Type": "application/json"}), timeout=60))
                vid = r.get("voice_id", vid)
            except Exception as e:
                print("add", nume, e)
            VOCI[nume] = vid
            print(nume, vid, v.get("accent"), v.get("descriptive"), v.get("use_case"), v.get("description", "")[:80])
TEXT_B = "Știai că priza poate sta ascunsă chiar în blat? Iese când ai nevoie și coboară la loc când termini. Vezi toate prizele încorporabile pe Atent Ales punct ro."
TEXT = "Seara asta e doar despre tine. Lasă telefonul deoparte, aprinde o lumină caldă și fă-ți un ceai. Găsește aparate de masaj pe Atent Ales punct ro."
if GEN == "male":
    TEXT = TEXT_B
if GEN == "ro":
    TEXT = "Clientul intră în două minute. Laptopul are trei la sută. Mama nu-ți cere niciodată asta de Crăciun. Alege o priză pentru blat pe Atent Ales punct ro."
out = Path("verificari/mostre_voci" + {"male": "_barbati", "ro": "_romanesti"}.get(GEN, "")); out.mkdir(parents=True, exist_ok=True)
m = WhisperModel("medium", device="cpu", compute_type="int8")
rez = []
for nume, vid in VOCI.items():
    body = json.dumps({"text": TEXT, "model_id": "eleven_multilingual_v2" if GEN == "ro" else "eleven_flash_v2_5", **({} if GEN == "ro" else {"language_code": "ro"}),
                       "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "speed": 1.0}}).encode()
    try:
        r = urllib.request.urlopen(urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                                   data=body, headers={"xi-api-key": K, "Content-Type": "application/json"}), timeout=60)
        f = out / ("".join(c for c in nume.lower() if c.isalnum() or c == "_")[:30] + ".mp3"); f.write_bytes(r.read())
    except Exception as e:
        rez.append({"nume": nume, "id": vid, "eroare": str(e)}); continue
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(a, language="ro", word_timestamps=True)
    cuv = [w for s in segs for w in s.words]
    # frecventa fundamentala mediana (autocorelatie pe cadre sonore): barbati ~85-165 Hz, femei ~165-255 Hz
    f0 = []
    for i in range(0, len(a) - 1024, 512):
        x = a[i:i + 1024]
        if np.sqrt(np.mean(x ** 2)) < 0.02:
            continue
        x = x - x.mean(); c = np.correlate(x, x, "full")[1023:]
        lo, hi = 16000 // 300, 16000 // 70
        k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > 0.3 * c[0]:
            f0.append(16000 / k)
    rez.append({"f0_hz": round(float(np.median(f0)), 1) if f0 else None})
    rez[-1].update({"nume": nume, "id": vid, "fisier": f.name, "claritate": round(float(np.mean([w.probability for w in cuv])), 3),
                "transcriere": " ".join(w.word.strip() for w in cuv), "durata_s": round(len(a) / 16000, 1)})
    print(rez[-1])
(out / "rezultate.json").write_text(json.dumps(sorted(rez, key=lambda x: -x.get("claritate", 0)), ensure_ascii=False, indent=1))
