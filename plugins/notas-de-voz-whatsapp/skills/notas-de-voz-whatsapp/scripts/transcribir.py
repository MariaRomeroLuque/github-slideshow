#!/usr/bin/env python3
"""Transcribe notas de voz de WhatsApp (.ogg/.opus/.m4a/.mp3...) en local con faster-whisper.

El audio no sale del ordenador. La primera vez descarga el modelo (~500 MB para "small").

Uso:
  python3 transcribir.py AUDIO [AUDIO ...]
  python3 transcribir.py --carpeta ~/Downloads --desde-minutos 30
Opciones:
  --modelo tiny|base|small|medium|large-v3   (por defecto: small)
  --idioma es                                 (por defecto: es; "auto" para detectar)
  --mover-a CARPETA                           mueve cada audio ya transcrito a esa carpeta

Salida: JSON por stdout, una entrada por audio:
  [{"archivo": ..., "fecha_archivo": ..., "duracion_s": ..., "idioma": ..., "texto": ...}]

Requisito: pip install faster-whisper   (no necesita ffmpeg)
"""
import argparse
import datetime as dt
import json
import shutil
import sys
import time
from pathlib import Path

EXTENSIONES = {".ogg", ".opus", ".oga", ".m4a", ".mp3", ".wav", ".aac", ".webm", ".mp4"}


def buscar_audios(carpeta: Path, desde_minutos: float | None) -> list[Path]:
    limite = time.time() - desde_minutos * 60 if desde_minutos else 0
    audios = [
        p for p in carpeta.expanduser().iterdir()
        if p.is_file() and p.suffix.lower() in EXTENSIONES and p.stat().st_mtime >= limite
    ]
    return sorted(audios, key=lambda p: p.stat().st_mtime)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("audios", nargs="*", type=Path)
    ap.add_argument("--carpeta", type=Path)
    ap.add_argument("--desde-minutos", type=float)
    ap.add_argument("--modelo", default="small")
    ap.add_argument("--idioma", default="es")
    ap.add_argument("--mover-a", type=Path)
    args = ap.parse_args()

    audios = list(args.audios)
    if args.carpeta:
        audios += buscar_audios(args.carpeta, args.desde_minutos)
    if not audios:
        print(json.dumps({"error": "No hay audios que transcribir."}, ensure_ascii=False))
        return 1
    faltan = [str(a) for a in audios if not a.expanduser().is_file()]
    if faltan:
        print(json.dumps({"error": "No existen: " + ", ".join(faltan)}, ensure_ascii=False))
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print(json.dumps({"error": "Falta faster-whisper. Instálalo con: pip install faster-whisper"},
                         ensure_ascii=False))
        return 2

    modelo = WhisperModel(args.modelo, device="auto", compute_type="int8")
    idioma = None if args.idioma == "auto" else args.idioma
    resultados = []
    for audio in audios:
        audio = audio.expanduser()
        segmentos, info = modelo.transcribe(str(audio), language=idioma, vad_filter=True, beam_size=5)
        texto = " ".join(s.text.strip() for s in segmentos).strip()
        resultados.append({
            "archivo": str(audio),
            "fecha_archivo": dt.datetime.fromtimestamp(audio.stat().st_mtime).isoformat(timespec="seconds"),
            "duracion_s": round(info.duration, 1),
            "idioma": info.language,
            "texto": texto,
        })
        if args.mover_a:
            destino = args.mover_a.expanduser()
            destino.mkdir(parents=True, exist_ok=True)
            shutil.move(str(audio), destino / audio.name)
        print(f"Transcrito: {audio.name}", file=sys.stderr)

    print(json.dumps(resultados, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
