#!/usr/bin/env python3
"""Analiza videos de referencia para clonador-de-estilo.

Uso:
    python extraer.py CARPETA_CON_VIDEOS
    python extraer.py CARPETA_CON_VIDEOS --umbral 0.25 --idioma en --sin-whisper

Requiere ffmpeg y ffprobe instalados. Whisper es opcional (tambien lee archivos
.srt existentes junto al video o dentro de la carpeta analisis/).
"""
from __future__ import annotations

import argparse
import colorsys
import json
import math
import re
import shutil
import statistics
import struct
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

EXTENSIONES_VIDEO = {".mp4", ".mov", ".webm", ".mkv"}


def run_text(args: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=check,
    )


def run_bytes(args: list[str], check: bool = True) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(args, capture_output=True, check=check)


def verificar_dependencias() -> None:
    faltantes = [cmd for cmd in ("ffmpeg", "ffprobe") if not shutil.which(cmd)]
    if faltantes:
        sys.exit(
            f"Faltan herramientas requeridas en el PATH: {', '.join(faltantes)}.\n"
            "En Windows puedes instalar FFmpeg con: winget install Gyan.FFmpeg"
        )


def nombre_seguro(video: Path) -> str:
    base = f"{video.stem}_{video.suffix[1:].lower()}"
    base = base.replace("%", "pct")
    base = re.sub(r"[<>:\"/\\|?*']+", "", base)
    base = re.sub(r"\s+", "_", base.strip())
    base = re.sub(r"_+", "_", base).strip("._")
    return base or "video"


def formatear_fps(rate_str: str | None) -> tuple[float | None, str]:
    if not rate_str:
        return None, "desconocido"
    if "/" in rate_str:
        num_s, den_s = rate_str.split("/", 1)
        try:
            num, den = float(num_s), float(den_s)
            if den > 0:
                val = num / den
                return val, f"{val:.2f} fps ({rate_str})"
        except ValueError:
            pass
    try:
        val = float(rate_str)
        return val, f"{val:.2f} fps"
    except ValueError:
        return None, rate_str


def detectar_cortes(video: Path, dur: float, umbral: float) -> list[float]:
    proc = run_text(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(video),
            "-an",
            "-vf",
            f"select='gt(scene,{umbral})',showinfo",
            "-f",
            "null",
            "-",
        ],
        check=False,
    )
    crudos = [float(t) for t in re.findall(r"pts_time:(-?[\d.]+(?:[eE][+-]?\d+)?)", proc.stderr)]
    filtrados: list[float] = []
    for t in sorted(crudos):
        if 0.05 < t < dur - 0.05:
            if not filtrados or t - filtrados[-1] >= 0.20:
                filtrados.append(round(t, 2))
    return filtrados


def rgb_a_hex(r: float, g: float, b: float) -> str:
    return f"#{max(0, min(255, round(r))):02X}{max(0, min(255, round(g))):02X}{max(0, min(255, round(b))):02X}"


def analizar_paleta(video: Path, dur: float, num_muestras: int = 24) -> dict:
    """Extrae paleta dominante, acentos saturados, brillo y oscuridad con ffmpeg + k-means puro."""
    fps = num_muestras / max(dur, 1.0)
    fps = min(2.0, max(0.05, fps))
    proc = run_bytes(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(video),
            "-an",
            "-vf",
            f"fps={fps:.4f},scale=48:48:flags=area",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-",
        ],
        check=False,
    )
    raw = proc.stdout
    total_pixeles = len(raw) // 3
    if total_pixeles == 0:
        return {"error": "No se pudieron muestrear pixeles."}

    # Cuantizacion previa en cubos de 16 niveles para acelerar k-means en Python puro
    cubos: Counter[tuple[int, int, int]] = Counter()
    luma_sum = 0.0
    sat_sum = 0.0
    pixeles_oscuros = 0
    pixeles_muy_claros = 0
    acentos: Counter[tuple[int, int, int]] = Counter()
    acentos_suma: dict[tuple[int, int, int], list[int]] = {}

    for i in range(0, total_pixeles * 3, 3):
        r, g, b = raw[i], raw[i + 1], raw[i + 2]
        luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
        luma_sum += luma
        if luma < 45:
            pixeles_oscuros += 1
        elif luma > 210:
            pixeles_muy_claros += 1

        max_c = max(r, g, b)
        min_c = min(r, g, b)
        sat = 0.0 if max_c == 0 else (max_c - min_c) / max_c
        sat_sum += sat

        q = ((r // 16) * 16 + 8, (g // 16) * 16 + 8, (b // 16) * 16 + 8)
        cubos[q] += 1
        if sat >= 0.40 and 45 <= luma <= 245:
            acentos[q] += 1
            if q in acentos_suma:
                acentos_suma[q][0] += r
                acentos_suma[q][1] += g
                acentos_suma[q][2] += b
            else:
                acentos_suma[q] = [r, g, b]

    # Agrupar colores dominantes (k-means ponderado con semillas deterministicas mas lejanas)
    puntos = list(cubos.items())
    k = min(6, len(puntos))
    puntos_ord = sorted(puntos, key=lambda kv: kv[1], reverse=True)
    centroides: list[tuple[float, float, float]] = [tuple(float(c) for c in puntos_ord[0][0])]
    while len(centroides) < k:
        mejor_c = None
        mejor_score = -1.0
        for color, peso in puntos_ord[:120]:
            dist_min = min(
                (color[0] - cx) ** 2 + (color[1] - cy) ** 2 + (color[2] - cz) ** 2
                for cx, cy, cz in centroides
            )
            score = dist_min * (peso ** 0.5)
            if score > mejor_score:
                mejor_score = score
                mejor_c = color
        if mejor_c is None:
            break
        centroides.append(tuple(float(c) for c in mejor_c))

    for _ in range(8):
        grupos: list[list[float]] = [[0.0, 0.0, 0.0, 0.0] for _ in centroides]
        for (r, g, b), peso in puntos:
            idx = min(
                range(len(centroides)),
                key=lambda j: (r - centroides[j][0]) ** 2
                + (g - centroides[j][1]) ** 2
                + (b - centroides[j][2]) ** 2,
            )
            grupos[idx][0] += r * peso
            grupos[idx][1] += g * peso
            grupos[idx][2] += b * peso
            grupos[idx][3] += peso
        for j, (sr, sg, sb, sw) in enumerate(grupos):
            if sw > 0:
                centroides[j] = (sr / sw, sg / sw, sb / sw)

    # Reconteo final por centroide
    conteos = [0] * len(centroides)
    for (r, g, b), peso in puntos:
        idx = min(
            range(len(centroides)),
            key=lambda j: (r - centroides[j][0]) ** 2
            + (g - centroides[j][1]) ** 2
            + (b - centroides[j][2]) ** 2,
        )
        conteos[idx] += peso

    dominantes = sorted(
        [
            {
                "hex": rgb_a_hex(*c),
                "porcentaje": round(100.0 * w / total_pixeles, 1),
            }
            for c, w in zip(centroides, conteos)
            if w > 0
        ],
        key=lambda d: d["porcentaje"],
        reverse=True,
    )

    # Filtrar acentos distintos entre si (color promedio real del cubo, distancia > 50)
    top_acentos: list[dict] = []
    elegidos_rgb: list[tuple[float, float, float]] = []
    for color, peso in acentos.most_common(40):
        pct = 100.0 * peso / total_pixeles
        if pct < 0.2:
            continue
        sr, sg, sb = acentos_suma[color]
        real_rgb = (sr / peso, sg / peso, sb / peso)
        if all(
            ((real_rgb[0] - e[0]) ** 2 + (real_rgb[1] - e[1]) ** 2 + (real_rgb[2] - e[2]) ** 2) ** 0.5 > 50
            for e in elegidos_rgb
        ):
            h, s, v = colorsys.rgb_to_hsv(real_rgb[0] / 255.0, real_rgb[1] / 255.0, real_rgb[2] / 255.0)
            top_acentos.append(
                {
                    "hex": rgb_a_hex(*real_rgb),
                    "porcentaje": round(pct, 2),
                    "sat_pct": round(s * 100, 1),
                    "tono_deg": round(h * 360),
                }
            )
            elegidos_rgb.append(real_rgb)
        if len(top_acentos) >= 4:
            break

    brillo_medio = luma_sum / total_pixeles
    pct_oscuro = 100.0 * pixeles_oscuros / total_pixeles
    pct_claro = 100.0 * pixeles_muy_claros / total_pixeles
    sat_media = 100.0 * sat_sum / total_pixeles

    if brillo_medio < 75 or pct_oscuro >= 55:
        tono_general = "oscuro"
    elif brillo_medio > 165:
        tono_general = "brillante"
    else:
        tono_general = "neutro/contrastado"

    return {
        "tono_general": tono_general,
        "brillo_medio_0_255": round(brillo_medio, 1),
        "saturacion_media_pct": round(sat_media, 1),
        "pixeles_oscuros_pct": round(pct_oscuro, 1),
        "pixeles_muy_claros_pct": round(pct_claro, 1),
        "dominantes": dominantes,
        "acentos_saturados": top_acentos,
    }


def analizar_audio(video: Path, sr: int = 4000, ventana_s: float = 0.25) -> dict:
    """Detecta volumen medio, pico, silencios/pausas adaptativos y picos bruscos."""
    proc = run_bytes(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(video),
            "-vn",
            "-ac",
            "1",
            "-ar",
            str(sr),
            "-f",
            "s16le",
            "-",
        ],
        check=False,
    )
    raw = proc.stdout
    n_muestras = len(raw) // 2
    if n_muestras == 0:
        return {"error": "No se pudo decodificar audio."}

    muestras = struct.unpack(f"<{n_muestras}h", raw[: n_muestras * 2])
    escala = 32768.0
    paso = max(1, int(sr * ventana_s))

    rms_ventanas: list[float] = []
    db_ventanas: list[float] = []
    pico_abs = 0.0
    suma_sq_total = 0.0

    for i in range(0, n_muestras, paso):
        bloque = muestras[i : i + paso]
        if not bloque:
            continue
        sq = 0.0
        for s in bloque:
            val = abs(s) / escala
            if val > pico_abs:
                pico_abs = val
            sq += val * val
        suma_sq_total += sq
        rms = math.sqrt(sq / len(bloque))
        db = 20.0 * math.log10(max(rms, 1e-6))
        rms_ventanas.append(rms)
        db_ventanas.append(db)

    rms_global = math.sqrt(suma_sq_total / n_muestras)
    db_medio = 20.0 * math.log10(max(rms_global, 1e-6))
    db_pico = 20.0 * math.log10(max(pico_abs, 1e-6))

    # Umbral adaptativo para silencios/pausas (util tanto en masters bajos como altos)
    umbral_silencio_db = max(-45.0, min(-28.0, db_medio - 15.0))
    pausas: list[dict] = []
    inicio_pausa: float | None = None
    for idx, db in enumerate(db_ventanas):
        t = idx * ventana_s
        if db < umbral_silencio_db:
            if inicio_pausa is None:
                inicio_pausa = t
        else:
            if inicio_pausa is not None:
                dur_p = t - inicio_pausa
                if dur_p >= 0.40:
                    pausas.append(
                        {
                            "inicio": round(inicio_pausa, 2),
                            "fin": round(t, 2),
                            "duracion": round(dur_p, 2),
                        }
                    )
                inicio_pausa = None
    if inicio_pausa is not None:
        fin_total = len(db_ventanas) * ventana_s
        dur_p = fin_total - inicio_pausa
        if dur_p >= 0.40:
            pausas.append(
                {
                    "inicio": round(inicio_pausa, 2),
                    "fin": round(fin_total, 2),
                    "duracion": round(dur_p, 2),
                }
            )

    # Detectar caidas de energia (util cuando hay musica/ambiente continuo de fondo)
    db_ord = sorted(db_ventanas)
    p15_db = db_ord[max(0, int(len(db_ord) * 0.15) - 1)]
    umbral_caida_db = min(db_medio - 6.0, p15_db)
    caidas: list[dict] = []
    inicio_caida: float | None = None
    for idx, db in enumerate(db_ventanas):
        t = idx * ventana_s
        if db <= umbral_caida_db:
            if inicio_caida is None:
                inicio_caida = t
        else:
            if inicio_caida is not None:
                dur_c = t - inicio_caida
                if dur_c >= 0.50:
                    caidas.append(
                        {
                            "inicio": round(inicio_caida, 2),
                            "fin": round(t, 2),
                            "duracion": round(dur_c, 2),
                        }
                    )
                inicio_caida = None
    if inicio_caida is not None:
        fin_total = len(db_ventanas) * ventana_s
        dur_c = fin_total - inicio_caida
        if dur_c >= 0.50:
            caidas.append(
                {
                    "inicio": round(inicio_caida, 2),
                    "fin": round(fin_total, 2),
                    "duracion": round(dur_c, 2),
                }
            )

    # Detectar picos bruscos (ej. golpes, sustos, transiciones sonoras)
    picos_bruscos: list[dict] = []
    ventanas_previas = max(2, int(1.5 / ventana_s))
    for idx in range(ventanas_previas, len(db_ventanas)):
        db_actual = db_ventanas[idx]
        base = statistics.median(db_ventanas[idx - ventanas_previas : idx])
        salto = db_actual - base
        if salto >= 10.0 and db_actual >= max(-20.0, db_medio + 2.0):
            t = round(idx * ventana_s, 2)
            if not picos_bruscos or t - picos_bruscos[-1]["tiempo"] >= 1.0:
                picos_bruscos.append(
                    {
                        "tiempo": t,
                        "db": round(db_actual, 1),
                        "salto_db": round(salto, 1),
                    }
                )

    dur_total = n_muestras / sr
    tiempo_silencio = sum(p["duracion"] for p in pausas)
    pausas_ord = sorted(pausas, key=lambda p: p["duracion"], reverse=True)

    return {
        "db_medio": round(db_medio, 1),
        "db_pico": round(db_pico, 1),
        "rango_dinamico_db": round(db_pico - db_medio, 1),
        "umbral_silencio_db": round(umbral_silencio_db, 1),
        "cantidad_pausas": len(pausas),
        "silencio_total_s": round(tiempo_silencio, 2),
        "silencio_pct": round(100.0 * tiempo_silencio / max(dur_total, 0.1), 1),
        "pausas_principales": pausas_ord[:10],
        "umbral_caida_db": round(umbral_caida_db, 1),
        "caidas_energia": sorted(caidas, key=lambda p: p["duracion"], reverse=True)[:8],
        "picos_bruscos": sorted(picos_bruscos, key=lambda p: p["salto_db"], reverse=True)[:10],
    }


def _srt_a_segundos(ts: str) -> float:
    h, m, rest = ts.strip().replace(".", ",").split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def analizar_srt(srt_path: Path, dur_video: float) -> dict:
    texto = srt_path.read_text(encoding="utf-8-sig", errors="replace")
    bloques = re.split(r"\r?\n\s*\r?\n", texto.strip())
    patron_ts = re.compile(r"(\d{2}:\d{2}:\d{2}[,.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,.]\d{3})")

    cues: list[dict] = []
    for bloque in bloques:
        lineas = [ln.strip() for ln in bloque.splitlines() if ln.strip()]
        if not lineas:
            continue
        idx_ts = next((i for i, ln in enumerate(lineas) if patron_ts.search(ln)), None)
        if idx_ts is None:
            continue
        m = patron_ts.search(lineas[idx_ts])
        assert m is not None
        ini = _srt_a_segundos(m.group(1))
        fin = _srt_a_segundos(m.group(2))
        contenido = " ".join(lineas[idx_ts + 1 :])
        contenido = re.sub(r"<[^>]+>", "", contenido)
        contenido = re.sub(r"\s+", " ", contenido).strip()
        if not contenido or fin <= ini:
            continue
        palabras = re.findall(r"[\w'’-]+", contenido, flags=re.UNICODE)
        cues.append(
            {
                "inicio": ini,
                "fin": fin,
                "palabras": len(palabras),
                "texto": contenido,
            }
        )

    if not cues:
        return {"archivo": srt_path.name, "error": "SRT sin subtitulos validos."}

    total_palabras = sum(c["palabras"] for c in cues)
    dur_habla = sum(c["fin"] - c["inicio"] for c in cues)
    span_habla = max(c["fin"] for c in cues) - min(c["inicio"] for c in cues)
    prom_palabras_bloque = total_palabras / len(cues)

    pausas_texto: list[dict] = []
    for prev, curr in zip(cues, cues[1:]):
        hueco = curr["inicio"] - prev["fin"]
        if hueco >= 0.6:
            pausas_texto.append(
                {
                    "inicio": round(prev["fin"], 2),
                    "fin": round(curr["inicio"], 2),
                    "duracion": round(hueco, 2),
                }
            )

    return {
        "archivo": srt_path.name,
        "bloques": len(cues),
        "total_palabras": total_palabras,
        "duracion_habla_s": round(dur_habla, 2),
        "wps_global": round(total_palabras / max(dur_video, 0.1), 2),
        "wps_span": round(total_palabras / max(span_habla, 0.1), 2),
        "wps_habla_activa": round(total_palabras / max(dur_habla, 0.1), 2),
        "palabras_por_bloque": round(prom_palabras_bloque, 1),
        "pausas_mayores_0_6s": sorted(pausas_texto, key=lambda p: p["duracion"], reverse=True)[:8],
    }


def localizar_o_generar_srt(
    video: Path,
    salida: Path,
    nombre: str,
    modelo: str,
    idioma: str | None,
    sin_whisper: bool,
) -> Path | None:
    candidatos = [
        salida / f"{nombre}.srt",
        salida / f"{video.stem}.srt",
        video.with_suffix(".srt"),
    ]
    for c in candidatos:
        if c.exists():
            return c

    if sin_whisper or not shutil.which("whisper"):
        return None

    with tempfile.TemporaryDirectory() as tmp:
        cmd = [
            "whisper",
            str(video),
            "--model",
            modelo,
            "--output_format",
            "srt",
            "--output_dir",
            tmp,
        ]
        if idioma:
            cmd.extend(["--language", idioma])
        try:
            run_text(cmd)
        except subprocess.CalledProcessError as e:
            print("  No se pudo transcribir:", e.stderr[-300:])
            return None

        generado = Path(tmp) / f"{video.stem}.srt"
        if not generado.exists():
            srts = list(Path(tmp).glob("*.srt"))
            generado = srts[0] if srts else generado
        if generado.exists():
            destino = salida / f"{nombre}.srt"
            shutil.copy2(generado, destino)
            return destino
    return None


def generar_hojas_planos(video: Path, salida: Path, nombre: str, cortes: list[float], dur: float) -> int:
    limites = [0.0] + cortes + [dur]
    planos = [(ini, fin) for ini, fin in zip(limites, limites[1:]) if fin - ini >= 0.05]
    if not planos:
        planos = [(0.0, dur)]
    paso_planos = max(1, -(-len(planos) // 30))
    planos = planos[::paso_planos]

    with tempfile.TemporaryDirectory() as tmp:
        n = 0
        for ini, fin in planos:
            margen = min(0.15, (fin - ini) / 4.0)
            tiempos = (ini + margen, fin - margen) if fin - ini >= 0.30 else ((ini + fin) / 2.0,)
            for t in tiempos:
                t_clamp = max(0.0, min(max(0.0, dur - 0.05), t))
                destino = Path(tmp) / f"{n:03d}.jpg"
                run_text(
                    [
                        "ffmpeg",
                        "-v",
                        "error",
                        "-y",
                        "-ss",
                        f"{t_clamp:.3f}",
                        "-i",
                        str(video),
                        "-frames:v",
                        "1",
                        "-vf",
                        "scale=360:-2",
                        str(destino),
                    ],
                    check=False,
                )
                if destino.exists() and destino.stat().st_size > 0:
                    n += 1

        if n > 0:
            run_text(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-y",
                    "-i",
                    str(Path(tmp) / "%03d.jpg"),
                    "-vf",
                    "tile=4x5",
                    "-q:v",
                    "3",
                    str(salida / f"{nombre}_planos%02d.jpg"),
                ]
            )
        return n


def analizar(
    video: Path,
    salida: Path,
    umbral: float,
    modelo_whisper: str,
    idioma: str | None,
    sin_whisper: bool,
) -> dict:
    info = json.loads(
        run_text(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_format",
                "-show_streams",
                "-of",
                "json",
                str(video),
            ]
        ).stdout
    )
    dur = float(info["format"]["duration"])
    v_stream = next((s for s in info["streams"] if s.get("codec_type") == "video"), None)
    if v_stream is None:
        raise RuntimeError(f"El archivo no contiene pista de video: {video.name}")
    tiene_audio = any(s.get("codec_type") == "audio" for s in info["streams"])

    nombre = nombre_seguro(video)
    fps_num, fps_texto = formatear_fps(v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate"))
    ancho = int(v_stream["width"])
    alto = int(v_stream["height"])

    # Deteccion de cortes (con reintento suave si el video es oscuro y salen muy pocos cortes)
    umbral_usado = umbral
    cortes = detectar_cortes(video, dur, umbral)
    cortes_reintento = None
    if len(cortes) < max(2, int(dur / 12)) and umbral > 0.15:
        umbral_suave = 0.15
        candidatos = detectar_cortes(video, dur, umbral_suave)
        if len(candidatos) > len(cortes):
            cortes_reintento = {"umbral_inicial": umbral, "cortes_iniciales": len(cortes)}
            cortes = candidatos
            umbral_usado = umbral_suave

    # Hojas de contacto generales (hasta ~3 hojas de 5x4)
    paso = max(1.0, dur / 60.0)
    run_text(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            str(video),
            "-an",
            "-vf",
            f"fps=1/{paso:.4f},scale=360:-2,tile=5x4",
            "-q:v",
            "3",
            str(salida / f"{nombre}_hoja%02d.jpg"),
        ]
    )

    # Hojas de inicio/final por plano
    frames_planos = generar_hojas_planos(video, salida, nombre, cortes, dur)

    # Estadisticas de planos
    limites = [0.0] + cortes + [dur]
    dur_planos = [round(b - a, 2) for a, b in zip(limites, limites[1:]) if b - a > 0.01]
    plano_medio = dur / (len(cortes) + 1)
    cortes_por_min = len(cortes) / max(dur / 60.0, 0.01)

    # Paleta hex + iluminacion
    paleta = analizar_paleta(video, dur)

    # Audio: volumen, pausas y picos bruscos
    audio = analizar_audio(video) if tiene_audio else {"sin_audio": True}

    # Subtitulos / Whisper / WPS
    srt_path = localizar_o_generar_srt(video, salida, nombre, modelo_whisper, idioma, sin_whisper)
    subtitulos = analizar_srt(srt_path, dur) if srt_path else {"disponible": False}

    resumen = {
        "video": video.name,
        "id": nombre,
        "duracion_s": round(dur, 2),
        "resolucion": f"{ancho}x{alto}",
        "aspecto": f"{ancho}:{alto}",
        "fps": round(fps_num, 2) if fps_num else None,
        "fps_texto": fps_texto,
        "tiene_audio": tiene_audio,
        "paso_hoja_s": round(paso, 2),
        "frames_planos": frames_planos,
        "umbral_cortes": umbral_usado,
        "cortes_reintento": cortes_reintento,
        "cortes_count": len(cortes),
        "cortes_por_min": round(cortes_por_min, 1),
        "plano_medio_s": round(plano_medio, 2),
        "plano_min_s": min(dur_planos) if dur_planos else round(dur, 2),
        "plano_mediana_s": round(statistics.median(dur_planos), 2) if dur_planos else round(dur, 2),
        "plano_max_s": max(dur_planos) if dur_planos else round(dur, 2),
        "cortes_segundos": cortes,
        "paleta": paleta,
        "audio": audio,
        "subtitulos": subtitulos,
    }

    (salida / f"{nombre}_resumen.json").write_text(
        json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (salida / f"{nombre}_datos.txt").write_text(formatear_reporte(resumen), encoding="utf-8")
    return resumen


def formatear_reporte(r: dict) -> str:
    lineas = [
        f"Video: {r['video']}",
        f"ID salida: {r['id']}",
        f"Duracion: {r['duracion_s']:.2f} s",
        f"Resolucion: {r['resolucion']}",
        f"FPS: {r['fps_texto']}",
        f"Audio: {'Si' if r['tiene_audio'] else 'No'}",
        f"Un cuadro cada {r['paso_hoja_s']:.2f} s (izq. a der., arriba a abajo)",
        "",
        "--- Cortes y ritmo ---",
        f"Umbral de escena usado: {r['umbral_cortes']}"
        + (
            f" (reintento automatico desde {r['cortes_reintento']['umbral_inicial']} "
            f"por {r['cortes_reintento']['cortes_iniciales']} cortes iniciales)"
            if r["cortes_reintento"]
            else ""
        ),
        f"Cortes detectados (aprox.): {r['cortes_count']} ({r['cortes_por_min']:.1f} cortes/min)",
        f"Plano medio: {r['plano_medio_s']:.2f} s | min: {r['plano_min_s']:.2f} s | "
        f"mediana: {r['plano_mediana_s']:.2f} s | max: {r['plano_max_s']:.2f} s",
        f"Segundos de corte: {r['cortes_segundos']}",
        f"Cuadros extraidos en _planos: {r['frames_planos']}",
        "",
        "--- Paleta de colores (HEX) ---",
    ]

    pal = r["paleta"]
    if "error" in pal:
        lineas.append(f"Error: {pal['error']}")
    else:
        lineas.append(
            f"Tono general: {pal['tono_general']} | brillo medio: {pal['brillo_medio_0_255']}/255 | "
            f"saturacion media: {pal['saturacion_media_pct']}% | "
            f"oscuros: {pal['pixeles_oscuros_pct']}% | muy claros: {pal['pixeles_muy_claros_pct']}%"
        )
        dom = ", ".join(f"{c['hex']} ({c['porcentaje']}%)" for c in pal["dominantes"])
        lineas.append(f"Dominantes: {dom}")
        if pal["acentos_saturados"]:
            ace = ", ".join(f"{c['hex']} ({c['porcentaje']}%, sat {c['sat_pct']}%)" for c in pal["acentos_saturados"])
            lineas.append(f"Acentos saturados: {ace}")
        else:
            lineas.append("Acentos saturados: ninguno relevante")

    lineas.extend(["", "--- Audio, silencios y picos ---"])
    aud = r["audio"]
    if aud.get("sin_audio"):
        lineas.append("Sin pista de audio.")
    elif "error" in aud:
        lineas.append(f"Error: {aud['error']}")
    else:
        lineas.append(
            f"Volumen medio: {aud['db_medio']} dBFS | pico: {aud['db_pico']} dBFS | "
            f"rango dinamico: {aud['rango_dinamico_db']} dB"
        )
        lineas.append(
            f"Pausas/silencios (< {aud['umbral_silencio_db']} dBFS, >= 0.40s): "
            f"{aud['cantidad_pausas']} ({aud['silencio_total_s']} s, {aud['silencio_pct']}% del video)"
        )
        if aud["pausas_principales"]:
            p_txt = ", ".join(
                f"{p['inicio']:.2f}-{p['fin']:.2f}s ({p['duracion']:.2f}s)"
                for p in aud["pausas_principales"]
            )
            lineas.append(f"Pausas mas largas: {p_txt}")
        if aud.get("caidas_energia"):
            c_txt = ", ".join(
                f"{p['inicio']:.2f}-{p['fin']:.2f}s ({p['duracion']:.2f}s)"
                for p in aud["caidas_energia"]
            )
            lineas.append(f"Caidas de energia (<= {aud['umbral_caida_db']} dBFS, >= 0.50s): {c_txt}")
        if aud["picos_bruscos"]:
            k_txt = ", ".join(
                f"{p['tiempo']:.2f}s ({p['db']} dBFS, +{p['salto_db']} dB)"
                for p in aud["picos_bruscos"]
            )
            lineas.append(f"Picos bruscos: {k_txt}")
        else:
            lineas.append("Picos bruscos: ninguno >= +10 dB")

    lineas.extend(["", "--- Subtitulos y velocidad (SRT) ---"])
    sub = r["subtitulos"]
    if sub.get("disponible") is False:
        lineas.append("No disponible (Whisper no instalado o desactivado, y no se encontro .srt).")
    elif "error" in sub:
        lineas.append(f"{sub['archivo']}: {sub['error']}")
    else:
        lineas.append(f"Archivo: {sub['archivo']}")
        lineas.append(
            f"Palabras: {sub['total_palabras']} en {sub['bloques']} bloques "
            f"({sub['palabras_por_bloque']} palabras/bloque)"
        )
        lineas.append(
            f"WPS global: {sub['wps_global']} | WPS span voz: {sub['wps_span']} | "
            f"WPS habla activa: {sub['wps_habla_activa']}"
        )
        if sub["pausas_mayores_0_6s"]:
            pt = ", ".join(
                f"{p['inicio']:.2f}-{p['fin']:.2f}s ({p['duracion']:.2f}s)"
                for p in sub["pausas_mayores_0_6s"]
            )
            lineas.append(f"Pausas en guion (>= 0.6s): {pt}")

    return "\n".join(lineas) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extrae fotogramas, cortes, paleta HEX, silencios/picos y metricas SRT de videos de referencia."
    )
    parser.add_argument("carpeta", help="Carpeta que contiene los videos (.mp4, .mov, .webm, .mkv)")
    parser.add_argument(
        "--umbral",
        type=float,
        default=0.25,
        help="Umbral inicial de deteccion de corte de escena (default: 0.25; baja a 0.15 si el video es muy oscuro)",
    )
    parser.add_argument(
        "--idioma",
        default=None,
        help="Codigo de idioma para Whisper (ej. es, en). Si se omite, autodetecta.",
    )
    parser.add_argument(
        "--modelo-whisper",
        default="small",
        help="Modelo de Whisper a usar si esta instalado (default: small)",
    )
    parser.add_argument(
        "--sin-whisper",
        action="store_true",
        help="No ejecutar Whisper (sigue leyendo archivos .srt si ya existen).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    verificar_dependencias()

    carpeta = Path(args.carpeta)
    if not carpeta.is_dir():
        sys.exit(f"La carpeta no existe: {carpeta}")

    videos = [
        p for p in sorted(carpeta.iterdir())
        if p.is_file() and p.suffix.lower() in EXTENSIONES_VIDEO
    ]
    if not videos:
        sys.exit("No encontre videos (.mp4, .mov, .webm, .mkv) en esa carpeta.")

    salida = carpeta / "analisis"
    salida.mkdir(exist_ok=True)

    resumenes: list[dict] = []
    for video in videos:
        print(f"Analizando: {video.name}")
        resumenes.append(
            analizar(
                video=video,
                salida=salida,
                umbral=args.umbral,
                modelo_whisper=args.modelo_whisper,
                idioma=args.idioma,
                sin_whisper=args.sin_whisper,
            )
        )

    (salida / "resumen_comparativo.json").write_text(
        json.dumps(resumenes, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Listo ({len(resumenes)} videos): {salida}")


if __name__ == "__main__":
    main()
