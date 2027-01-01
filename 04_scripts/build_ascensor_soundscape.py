#!/usr/bin/env python3
"""Prepara audio maestro (voz + drone ascensor + SFX + caidas) y captions para Remotion."""
from __future__ import annotations

import json
import math
import pathlib
import random
import re
import shutil
import struct
import subprocess
import wave

WORKSPACE = pathlib.Path(r"c:\Users\maria\Documents\Mis Proyectos\Tiktok Terror\Nuevo Estilo Terror + Interactivo")
STUDIO = pathlib.Path(r"C:\Users\maria\Documents\Mis Proyectos\Tiktok Terror\remotion-studio")
REAL_SFX = STUDIO / "public" / "audio" / "sfx" / "real"

EP_DIR = WORKSPACE / "05_piloto" / "el_tecnico_del_ascensor" / "audio"
VO_WAV = EP_DIR / "ascensor_p1_voiceover.wav"
META_JSON = EP_DIR / "ascensor_p1_voiceover_meta.json"

OUT_AUDIO_DIR = STUDIO / "public" / "audio" / "ascensor_p1"
OUT_DATA_DIR = STUDIO / "src" / "data"

OUT_AUDIO_DIR.mkdir(parents=True, exist_ok=True)
OUT_DATA_DIR.mkdir(parents=True, exist_ok=True)

SR = 48000
TAIL_S = 1.2

HIGHLIGHT_RED = {
    "emergencia", "nunca", "arañazo", "bajes", "sótano", "menos", "dos",
    "botas", "limpia", "cero", "grasa", "no", "toques", "tirón", "cae",
    "solos", "cuatro", "tres", "uno", "muere", "mira", "arriba", "puerta",
    "freno", "manual", "oscuras", "baja", "cruza", "precio", "bajas",
}
HIGHLIGHT_GOLD = {
    "tres", "siete", "seis", "b", "técnico", "llave", "roja", "etiqueta",
    "linterna", "regla", "veinte", "segundos", "bomberos", "trampilla",
    "opción", "a", "comenta", "radio", "real", "planta", "dos", "piso",
    "nuevas", "panel", "encerrado", "espejo", "rendija",
}


def generar_drone_y_hum(path: pathlib.Path, dur_s: float, dips: list[tuple[float, float]]) -> None:
    """Drone oscuro continuo de ascensor + leve zumbido electrico 60Hz con caidas de tension."""
    n = int(dur_s * SR)
    rng = random.Random(42)
    lp = 0.0
    frames = bytearray()
    for i in range(n):
        t = i / SR
        # Evaluar envolvente de caida de tension (baja a 0.22 justo antes de impactos)
        dip_gain = 1.0
        for a, b in dips:
            if a <= t <= b:
                dip_gain = 0.22
                break
            elif a - 0.18 <= t < a:
                u = (t - (a - 0.18)) / 0.18
                dip_gain = min(dip_gain, 1.0 - 0.78 * u)
            elif b < t <= b + 0.18:
                u = (t - b) / 0.18
                dip_gain = min(dip_gain, 0.22 + 0.78 * u)

        # Fade in/out suave
        edge = 1.0
        if t < 0.8:
            edge = t / 0.8
        elif t > dur_s - 1.2:
            edge = max(0.0, (dur_s - t) / 1.2)

        # Sub drone + quinta inquietante + hum electrico 60Hz/120Hz + ruido filtrado
        lfo = 0.82 + 0.18 * math.sin(2.0 * math.pi * 0.09 * t)
        sub = 0.42 * math.sin(2.0 * math.pi * 46.0 * t + 0.3 * math.sin(2.0 * math.pi * 0.17 * t))
        fifth = 0.22 * math.sin(2.0 * math.pi * 69.5 * t)
        tension_rise = 0.08 * math.sin(2.0 * math.pi * (110.0 + 14.0 * (t / dur_s)) * t)
        hum = 0.09 * math.sin(2.0 * math.pi * 60.0 * t) + 0.04 * math.sin(2.0 * math.pi * 120.0 * t)
        noise = rng.uniform(-1.0, 1.0)
        lp = lp * 0.965 + noise * 0.035
        # Ligero pulso en el ultimo minuto (climax)
        pulse = 1.0 + (0.28 * max(0.0, math.sin(2.0 * math.pi * 1.15 * t)) ** 6 if t > 88.0 else 0.0)

        sample = (sub + fifth + tension_rise + hum + 0.45 * lp) * 0.14 * lfo * pulse * dip_gain * edge
        val = max(-32767, min(32767, int(sample * 32767)))
        frames += struct.pack("<h", val)

    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(frames)


def construir_captions(meta: dict) -> list[dict]:
    """Reparte timestamps palabra por palabra dentro de cada segmento real con pesos de puntuacion."""
    words_out: list[dict] = []
    for seg in meta["segments"]:
        tokens = seg["text"].split()
        if not tokens:
            continue
        weights: list[float] = []
        for tok in tokens:
            clean = re.sub(r"[^\wáéíóúüñÁÉÍÓÚÜÑ]", "", tok)
            w = max(2.2, len(clean) * 0.55 + 1.4)
            if tok.endswith((".", "?", "!", "...")):
                w += 1.9
            elif tok.endswith((",", ":")):
                w += 1.0
            weights.append(w)

        total_w = sum(weights)
        start_ms = seg["start"] * 1000.0
        dur_ms = (seg["end"] - seg["start"]) * 1000.0
        cur_ms = start_ms
        for tok, w in zip(tokens, weights):
            step = dur_ms * (w / total_w)
            norm = re.sub(r"[^\wáéíóúüñÁÉÍÓÚÜÑ]", "", tok).lower()
            tone = "white"
            if norm in HIGHLIGHT_RED:
                tone = "red"
            elif norm in HIGHLIGHT_GOLD:
                tone = "gold"
            words_out.append(
                {
                    "text": tok,
                    "startMs": round(cur_ms),
                    "endMs": round(cur_ms + step),
                    "segId": seg["id"],
                    "voice": seg["voice"],
                    "tone": tone,
                }
            )
            cur_ms += step
    return words_out


def main() -> None:
    meta = json.loads(META_JSON.read_text(encoding="utf-8"))
    dur_total = round(meta["duration_s"] + TAIL_S, 3)

    # 1. Copiar voiceover y metadata limpia
    dst_vo = OUT_AUDIO_DIR / "ascensor_p1_voiceover.wav"
    shutil.copy2(VO_WAV, dst_vo)

    seg_by_id = {s["id"]: s for s in meta["segments"]}

    # 2. Generar cama sonora continua con caidas de tension antes de impactos
    dips = [
        (seg_by_id["s09"]["start"] - 0.7, seg_by_id["s09"]["start"] + 0.1),   # No bajes
        (seg_by_id["s18"]["start"] - 0.6, seg_by_id["s18"]["start"] + 0.1),   # Botas limpias
        (seg_by_id["s22"]["end"] - 0.2, seg_by_id["s23"]["start"] + 0.08),    # Antes del tiron de cable
        (seg_by_id["s34"]["start"] - 0.7, seg_by_id["s34"]["start"] + 0.1),   # Radio real
    ]
    drone_path = OUT_AUDIO_DIR / "ascensor_p1_bed.wav"
    generar_drone_y_hum(drone_path, dur_total, dips)

    # 3. Guardar captions y metadata enriquecida
    captions = construir_captions(meta)
    (OUT_DATA_DIR / "ascensor_p1_captions.json").write_text(
        json.dumps(captions, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    meta_out = dict(meta)
    meta_out["totalDuration_s"] = dur_total
    meta_out["totalFrames"] = int(math.ceil(dur_total * 30))
    (OUT_DATA_DIR / "ascensor_p1_meta.json").write_text(
        json.dumps(meta_out, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # 4. Copiar solo los SFX necesarios al folder del episodio (ordenado)
    sfx_map = {
        "sfx_impact.wav": "horror_impact.wav",
        "sfx_sweep.wav": "horror_sweep.wav",
        "sfx_keys.wav": "keys_jingle.wav",
        "sfx_knock.wav": "door_knock_urgent.wav",
        "sfx_heartbeat.wav": "heartbeat_fast.wav",
        "sfx_slam.wav": "door_slam.wav",
        "sfx_scrape.wav": "wood_scrape.wav",
    }
    for dst_name, src_name in sfx_map.items():
        src = REAL_SFX / src_name
        if src.exists():
            shutil.copy2(src, OUT_AUDIO_DIR / dst_name)

    print(f"OK! Total duration: {dur_total:.2f}s ({meta_out['totalFrames']} frames @ 30fps)")
    print(f"Captions: {len(captions)} palabras -> {OUT_DATA_DIR / 'ascensor_p1_captions.json'}")
    print(f"Audio bed + voice + SFX -> {OUT_AUDIO_DIR}")


if __name__ == "__main__":
    main()
