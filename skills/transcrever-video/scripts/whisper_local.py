#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Plano B: transcreve um arquivo de áudio com faster-whisper, local e grátis.

Uso: python whisper_local.py <audio.mp3> [saida.txt] [--modelo small|base|medium] [--idioma pt]

Instale uma vez: python -m pip install faster-whisper
O modelo "small" (~500 MB) é baixado no primeiro uso e roda na CPU. "base" para PC fraco,
"medium" para mais precisão.
"""
import argparse
import sys


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Transcreve áudio com faster-whisper (local).")
    ap.add_argument("audio", help="arquivo de áudio (mp3, m4a, wav...)")
    ap.add_argument("saida", nargs="?", default="transcricao.txt", help="arquivo .txt de saída")
    ap.add_argument("--modelo", default="small", help="tiny, base, small, medium (padrão: small)")
    ap.add_argument("--idioma", default=None, help="código do idioma (pt, en...); vazio = detecta")
    a = ap.parse_args()

    if a.saida.lower().endswith((".mp3", ".m4a", ".wav", ".vtt", ".srt")):
        sys.exit(f"erro: a saída '{a.saida}' não é .txt; eu gravaria por cima de mídia ou legenda.")
    import os
    if not os.path.isfile(a.audio):
        sys.exit(f"erro: áudio não encontrado: {a.audio}")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("erro: faster-whisper não instalado. Rode: python -m pip install faster-whisper")
    try:
        m = WhisperModel(a.modelo, device="cpu", compute_type="int8")
        segs, info = m.transcribe(a.audio, language=a.idioma)
        texto = " ".join(s.text.strip() for s in segs).strip()
    except Exception as e:  # arquivo ausente, áudio ilegível, falta de memória
        sys.exit(f"erro ao transcrever: {e}")
    with open(a.saida, "w", encoding="utf-8") as f:
        f.write(texto)
    print(f"[ok] idioma detectado: {info.language} · {len(texto)} caracteres -> {a.saida}")
    print(texto)


if __name__ == "__main__":
    main()
