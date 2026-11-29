"""Hook animat cu fal.ai (cerut de Mădălin pe 29.11: consumăm cei 20 $ încărcați, apoi revenim la Pexels + poze).
Pași: 1) imagine de start cu FLUX schnell (~0,003 $), 2) animare 5 s cu Kling 2.6 Pro image-to-video (~0,07 $/s, fără sunet).
Fără FAL_KEY, fără credit sau la orice eroare -> None (scena folosește rezerva: Pexels / poză)."""
from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path

import requests

MODEL_VIDEO = "fal-ai/kling-video/v2.6/pro/image-to-video"
MODEL_IMAGINE = "fal-ai/flux/schnell"
STIL = ("cinematic photorealistic vertical 9:16 shot, warm natural light, cozy and authentic, shallow depth of field, "
        "no text, no letters, no logos, no brand names, no watermark")


def _h(key):
    return {"Authorization": f"Key {key}", "Content-Type": "application/json"}


def _coada(model, body, key, timp_max=600):
    r = requests.post(f"https://queue.fal.run/{model}", json=body, headers=_h(key), timeout=60)
    r.raise_for_status()
    j = r.json()
    status_url, resp_url = j["status_url"], j["response_url"]
    t0 = time.time()
    while time.time() - t0 < timp_max:
        s = requests.get(status_url, headers=_h(key), timeout=30).json()
        if s.get("status") == "COMPLETED":
            break
        if s.get("status") in ("FAILED", "ERROR"):
            raise RuntimeError(f"fal {model}: {json.dumps(s)[:300]}")
        time.sleep(5)
    else:
        raise TimeoutError(f"fal {model}: peste {timp_max} s")
    rr = requests.get(resp_url, headers=_h(key), timeout=60)
    rr.raise_for_status()
    return rr.json()


def hook_animat(cfg, cache_dir, jurnal=None):
    """cfg = {"imagine": "<prompt scenă>", "miscare": "<ce se mișcă>", "seed": 7, "durata": "5"}.
    Întoarce calea MP4 sau None."""
    key = os.environ.get("FAL_KEY")
    if not key:
        print("[fal_video] FAL_KEY lipsește"); return None
    cache_dir = Path(cache_dir); cache_dir.mkdir(parents=True, exist_ok=True)
    cheie = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:16]
    out = cache_dir / f"falvideo_{cheie}.mp4"
    if out.exists():
        return out
    try:
        im = requests.post(f"https://fal.run/{MODEL_IMAGINE}", headers=_h(key), timeout=180, json={
            "prompt": f"{cfg['imagine']}. {STIL}", "image_size": {"width": 768, "height": 1360},
            "num_images": 1, "seed": cfg.get("seed", 7), "enable_safety_checker": True})
        im.raise_for_status()
        img_url = im.json()["images"][0]["url"]
        rez = _coada(cfg.get("model", MODEL_VIDEO), {
            "prompt": cfg.get("miscare", "gentle natural movement, slow camera push-in"),
            "image_url": img_url, "start_image_url": img_url,
            "duration": str(cfg.get("durata", "5")), "generate_audio": False,
            "negative_prompt": "text, letters, logo, watermark, distorted hands, deformed face"})
        vurl = (rez.get("video") or {}).get("url")
        if not vurl:
            raise RuntimeError(f"fără video în răspuns: {json.dumps(rez)[:300]}")
        out.write_bytes(requests.get(vurl, timeout=180).content)
    except Exception as e:
        print(f"[fal_video] eroare: {e}")
        return None
    if jurnal:
        with open(jurnal, "a", encoding="utf-8") as f:
            f.write(json.dumps({"timp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cfg": cfg,
                                "cost_estimat_usd": round(0.003 + 0.07 * float(cfg.get("durata", 5)), 3)}) + "\n")
    return out
