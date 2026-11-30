#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VTT/SRT -> texto corrido. Remove timestamps, tags e duplicatas consecutivas.
Uso: python vtt2txt.py <ficheiro.vtt> [saida.txt]"""
import re, sys, io

def limpar(path: str) -> str:
    txt = open(path, encoding="utf-8").read().splitlines()
    out = []
    for ln in txt:
        ln = ln.strip()
        if (not ln or ln == "WEBVTT" or "-->" in ln or ln.isdigit()
                or ln.startswith(("Kind:", "Language:", "NOTE"))):
            continue
        ln = re.sub(r"<[^>]+>", "", ln)           # tags <c>, <00:00:00.000>
        ln = re.sub(r"\{\\[^}]+\}", "", ln)        # tags de estilo SRT
        if out and out[-1] == ln:                  # dedup linha repetida seguida
            continue
        out.append(ln)
    return " ".join(out).strip()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("uso: python vtt2txt.py <ficheiro.vtt> [saida.txt]"); sys.exit(1)
    texto = limpar(sys.argv[1])
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")  # Windows: força UTF-8
    if len(sys.argv) >= 3:
        open(sys.argv[2], "w", encoding="utf-8").write(texto)
        print(f"[ok] {len(texto)} chars -> {sys.argv[2]}")
    print(texto)
