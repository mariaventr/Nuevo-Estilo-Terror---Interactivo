#!/usr/bin/env python3
"""Generador reutilizable multi-voz Fish Audio (48 kHz) para estilo-terror-cutout-interactivo.

Uso:
    py -3.12 04_scripts/generar_audio_fish.py RUTA_JSON_SEGMENTOS [--force s01,s02]

Lee FISH_AUDIO_API_KEY desde el entorno o archivos .env conocidos (sin imprimirla).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

import requests

FISH_API_URL = "https://api.fish.audio/v1/tts"
DEFAULT_MODEL = "s2.1-pro-free"
KEEP_UPPER = {"GPS", "SMS", "WIFI", "CCTV", "SOS", "LED", "ADN", "PDF", "URL"}

EMOTION_PRESETS = {
    "calm": {
        "default_tag": "",
        "atempo": 1.00,
        "temperature": 0.65,
        "top_p": 0.70,
        "dsp": "highpass=f=70,equalizer=f=180:t=q:w=1.2:g=1.2",
    },
    "suspense": {
        "default_tag": "[tense]",
        "atempo": 0.98,
        "temperature": 0.72,
        "top_p": 0.75,
        "dsp": "highpass=f=65,equalizer=f=150:t=q:w=1.1:g=2.0,acompressor=threshold=-20dB:ratio=2.2:attack=15:release=140",
    },
    "dread": {
        "default_tag": "[serious]",
        "atempo": 0.96,
        "temperature": 0.70,
        "top_p": 0.72,
        "dsp": "highpass=f=60,equalizer=f=135:t=q:w=1.0:g=2.6,acompressor=threshold=-20dB:ratio=2.4:attack=15:release=160",
    },
    "whisper": {
        "default_tag": "[whispering] [scared]",
        "atempo": 0.95,
        "temperature": 0.78,
        "top_p": 0.78,
        "dsp": "highpass=f=125,equalizer=f=3400:t=q:w=1.2:g=3.2,acompressor=threshold=-24dB:ratio=3.0:attack=8:release=120,volume=1.15",
    },
    "fear": {
        "default_tag": "[scared]",
        "atempo": 1.03,
        "temperature": 0.80,
        "top_p": 0.80,
        "dsp": "highpass=f=85,equalizer=f=2400:t=q:w=1.2:g=1.8,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=110",
    },
    "shock": {
        "default_tag": "[surprised]",
        "atempo": 1.04,
        "temperature": 0.84,
        "top_p": 0.82,
        "dsp": "highpass=f=85,equalizer=f=2800:t=q:w=1.1:g=2.2,acompressor=threshold=-16dB:ratio=2.8:attack=6:release=90",
    },
    "relief": {
        "default_tag": "[relieved]",
        "atempo": 0.98,
        "temperature": 0.70,
        "top_p": 0.72,
        "dsp": "highpass=f=75,equalizer=f=240:t=q:w=1.2:g=1.0",
    },
}

RADIO_FX = "highpass=f=380,lowpass=f=3100,acompressor=threshold=-22dB:ratio=4.0:attack=5:release=60,volume=1.18"


def load_env(extra_dir: Path | None = None) -> None:
    rutas = [
        Path.cwd() / ".env",
        Path(r"C:\Users\maria\Documents\Mis Proyectos\Tiktok Terror\remotion-studio\.env"),
        Path(r"C:\Users\maria\Documents\Mis Proyectos\Tiktok\remotion-studio\.env"),
        Path(r"C:\Apps\smilemateapp\remotion-studio\.env"),
    ]
    if extra_dir:
        rutas.insert(0, extra_dir / ".env")
    for env_path in rutas:
        if not env_path.exists():
            continue
        for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v


def normalize_tts(text: str) -> str:
    parts = re.split(r"(\[[^\]]+\])", text)
    out = []
    for p in parts:
        if p.startswith("[") and p.endswith("]"):
            out.append(p)
        else:
            out.append(
                re.sub(
                    r"\b[A-ZÁÉÍÓÚÑ]{4,}\b",
                    lambda m: m.group(0) if m.group(0) in KEEP_UPPER else m.group(0).lower(),
                    p,
                )
            )
    return "".join(out)


def strip_tags(text: str) -> str:
    return re.sub(r"\s{2,}", " ", re.sub(r"\[[^\]]+\]\s*", "", text)).strip()


def get_dur(path: Path) -> float:
    return float(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(path),
            ],
            text=True,
        ).strip()
    )


def call_fish(text: str, out_mp3: Path, api_key: str, voice_id: str, model: str, temp: float, top_p: float) -> None:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "model": model,
    }
    payload = {
        "text": normalize_tts(text),
        "format": "mp3",
        "reference_id": voice_id,
        "temperature": temp,
        "top_p": top_p,
    }
    r = requests.post(FISH_API_URL, headers=headers, json=payload, timeout=120)
    if not r.ok:
        raise RuntimeError(f"Fish Audio HTTP {r.status_code}: {r.text[:300]}")
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    out_mp3.write_bytes(r.content)


def make_silence(path: Path, dur_s: float) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=r=48000:cl=mono",
            "-t",
            f"{dur_s:.3f}",
            "-acodec",
            "pcm_s16le",
            str(path),
        ],
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Genera audio multi-voz 48 kHz con Fish Audio.")
    parser.add_argument("json_path", help="Ruta al archivo JSON de segmentos")
    parser.add_argument("--force", default="", help="IDs separados por coma para regenerar (ej. s01,s05)")
    parser.add_argument("--tempo-scale", type=float, default=1.0, help="Multiplicador global de velocidad (ej. 0.86 = mas lento y tenso)")
    parser.add_argument("--pause-scale", type=float, default=1.0, help="Multiplicador global de pausas entre lineas (ej. 1.5)")
    parser.add_argument("--out-dir", default="", help="Carpeta de salida (por defecto <json_dir>/audio)")
    args = parser.parse_args()

    script_path = Path(args.json_path).resolve()
    if not script_path.exists():
        sys.exit(f"No existe el archivo: {script_path}")

    load_env(script_path.parent)
    api_key = os.environ.get("FISH_AUDIO_API_KEY", "").strip()
    if not api_key:
        sys.exit("ERROR: No se encontro FISH_AUDIO_API_KEY en el entorno ni en .env.")

    data = json.loads(script_path.read_text(encoding="utf-8"))
    ep_id = data.get("episode_id", script_path.stem)
    model = os.environ.get("FISH_AUDIO_MODEL", data.get("model", DEFAULT_MODEL))
    voices = data.get("voices", {})
    segments = data["segments"]
    force_set = {x.strip() for x in args.force.split(",") if x.strip()}

    out_dir = Path(args.out_dir).resolve() if args.out_dir else (script_path.parent / "audio")
    segs_dir = out_dir / f"{ep_id}_segs"
    segs_dir.mkdir(parents=True, exist_ok=True)

    fps = 30
    t = 0.0
    concat_entries: list[Path] = []
    timeline: list[dict] = []

    print(f"Generando {len(segments)} segmentos para '{ep_id}' (modelo: {model})...")
    for idx, seg in enumerate(segments, 1):
        sid = seg["id"]
        emotion = seg.get("emotion", "suspense")
        preset = EMOTION_PRESETS.get(emotion, EMOTION_PRESETS["suspense"])
        voice_name = seg.get("voice", "relator_terror")
        voice_id = voices.get(voice_name, voice_name)
        if voice_id == "1f39b8071f734af29212f752a81d5cd4" or voice_name == "mila_fija":
            sys.exit("BLOQUEADO: no se permite usar mila_fija fuera de la saga Sofia y Mila.")

        raw_tts = seg.get("ttsText") or seg["text"]
        if preset["default_tag"] and "[" not in raw_tts:
            raw_tts = f"{preset['default_tag']} {raw_tts}".strip()

        mp3_path = segs_dir / f"{sid}.mp3"
        wav_path = segs_dir / f"{sid}.wav"
        if sid in force_set or not mp3_path.exists() or mp3_path.stat().st_size == 0:
            last_err = None
            for attempt in range(3):
                try:
                    call_fish(raw_tts, mp3_path, api_key, voice_id, model, preset["temperature"], preset["top_p"])
                    last_err = None
                    break
                except Exception as exc:
                    last_err = exc
                    print(f"  Reintento {attempt + 1}/3 en {sid}: {exc}")
            if last_err is not None:
                raise last_err

        atempo = max(0.76, min(1.18, float(seg.get("speed", preset["atempo"])) * args.tempo_scale))
        filters = [
            "silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.42:stop_threshold=-42dB"
        ]
        if abs(atempo - 1.0) > 0.01:
            filters.append(f"atempo={atempo:.3f}")
        if preset["dsp"]:
            filters.append(preset["dsp"])
        if seg.get("radio_fx"):
            filters.append(RADIO_FX)

        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-i",
                str(mp3_path),
                "-af",
                ",".join(filters),
                "-ar",
                "48000",
                "-ac",
                "1",
                "-acodec",
                "pcm_s16le",
                str(wav_path),
            ],
            check=True,
        )

        dur = get_dur(wav_path)
        pause = max(0.0, float(seg.get("pause_after_s", 0.35)) * args.pause_scale)
        concat_entries.append(wav_path)

        timeline.append(
            {
                "id": sid,
                "voice": voice_name,
                "emotion": emotion,
                "radio_fx": bool(seg.get("radio_fx", False)),
                "text": strip_tags(seg["text"]),
                "start": round(t, 3),
                "end": round(t + dur, 3),
                "duration": round(dur, 3),
                "startFrame": int(round(t * fps)),
                "endFrame": int(round((t + dur) * fps)),
                "pause_after_s": round(pause, 3),
            }
        )
        t += dur

        if pause > 0.01:
            sil_path = segs_dir / f"sil_{sid}.wav"
            make_silence(sil_path, pause)
            concat_entries.append(sil_path)
            t += pause

        print(f"  [{idx:02d}/{len(segments):02d}] {sid} ({voice_name}/{emotion}{' +radio' if seg.get('radio_fx') else ''}) -> {dur:.2f}s")

    concat_txt = segs_dir / "concat.txt"
    concat_txt.write_text(
        "\n".join(f"file '{p.resolve().as_posix()}'" for p in concat_entries) + "\n",
        encoding="utf-8",
    )

    out_wav = out_dir / f"{ep_id}_voiceover.wav"
    out_mp3 = out_dir / f"{ep_id}_voiceover.mp3"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_txt),
            "-ar",
            "48000",
            "-ac",
            "1",
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-acodec",
            "pcm_s16le",
            str(out_wav),
        ],
        check=True,
    )
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            str(out_wav),
            "-ar",
            "48000",
            "-b:a",
            "192k",
            str(out_mp3),
        ],
        check=True,
    )

    total_dur = get_dur(out_wav)
    words = sum(len(re.findall(r"[\wáéíóúüñÁÉÍÓÚÜÑ-]+", item["text"])) for item in timeline)
    meta = {
        "episode_id": ep_id,
        "title": data.get("title", ep_id),
        "model": model,
        "fps": fps,
        "duration_s": round(total_dur, 3),
        "durationInFrames": int(math.ceil(total_dur * fps)),
        "total_words": words,
        "wps_global": round(words / max(total_dur, 0.1), 2),
        "segments": timeline,
    }
    meta_path = out_dir / f"{ep_id}_voiceover_meta.json"
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\nLISTO: {out_mp3}")
    print(f"Duracion total: {total_dur:.2f} s | Palabras: {words} | WPS global: {meta['wps_global']}")
    print(f"Metadata: {meta_path}")


if __name__ == "__main__":
    main()
