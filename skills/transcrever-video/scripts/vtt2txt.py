#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VTT/SRT -> texto corrido. Remove cabeçalho, blocos STYLE/REGION/NOTE, ids de fala,
tempos, tags e linhas repetidas em sequência; desfaz entidades HTML (&amp; -> &).

Uso: python vtt2txt.py <legenda.vtt|legenda.srt> [saida.txt]

Recebe UMA legenda. A saída, se vier, tem de ser .txt (ou outro nome que não seja
legenda): o script recusa gravar por cima de .vtt/.srt.
"""
import html
import re
import sys

BLOCOS_IGNORADOS = ("WEBVTT", "STYLE", "REGION", "NOTE")


def limpar(path: str) -> str:
    # utf-8-sig tira o BOM do início, que de outro jeito vaza grudado no "WEBVTT"
    linhas = open(path, encoding="utf-8-sig").read().splitlines()

    # separa em blocos pela linha vazia (linha só com espaço faz parte do bloco)
    blocos, atual = [], []
    for ln in linhas:
        if ln == "":
            if atual:
                blocos.append(atual)
            atual = []
        else:
            atual.append(ln)
    if atual:
        blocos.append(atual)

    out = []
    for bloco in blocos:
        primeira = bloco[0].strip()
        if primeira.startswith(BLOCOS_IGNORADOS):
            continue  # cabeçalho (WEBVTT/Kind/Language) e blocos de estilo/região/nota
        tempo = next((i for i, ln in enumerate(bloco) if "-->" in ln), None)
        if tempo is None:
            continue  # bloco sem marcação de tempo não é fala
        # tudo antes do tempo é id de fala (numérico ou não): descartado
        for ln in bloco[tempo + 1:]:
            ln = re.sub(r"<v(?:\.[^ >]+)?\s+([^>]+)>", r"\1: ", ln)  # <v Ana> -> "Ana: "
            ln = re.sub(r"<[^>]+>", "", ln)            # <c>, <i>, <00:00:00.000>
            ln = re.sub(r"\{\\[^}]+\}", "", ln)         # estilo SRT {\an8}
            ln = html.unescape(ln).strip()
            if not ln:
                continue
            if out and out[-1] == ln:                   # legenda "rolante" repete a linha
                continue
            out.append(ln)
    return " ".join(out).strip()


def main(argv):
    for fluxo in (sys.stdout, sys.stderr):  # Windows: acentos certos no console
        try:
            fluxo.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    uso = "uso: python vtt2txt.py <legenda.vtt|legenda.srt> [saida.txt]"
    if len(argv) < 2:
        print(uso, file=sys.stderr)
        return 1
    if len(argv) > 3:
        # caso típico: glob video.*.vtt expandiu para várias legendas
        print("erro: recebi mais de uma legenda. Passe UM arquivo de entrada e, se quiser, "
              "UM .txt de saída.\n" + uso, file=sys.stderr)
        return 2
    if len(argv) == 3 and argv[2].lower().endswith((".vtt", ".srt")):
        print(f"erro: a saída '{argv[2]}' é uma legenda; eu gravaria por cima dela. "
              "Use um nome .txt.\n" + uso, file=sys.stderr)
        return 2
    try:
        texto = limpar(argv[1])
    except FileNotFoundError:
        print(f"erro: arquivo não encontrado: {argv[1]}", file=sys.stderr)
        return 1
    if len(argv) == 3:
        with open(argv[2], "w", encoding="utf-8") as f:
            f.write(texto)
        print(f"[ok] {len(texto)} caracteres -> {argv[2]}")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
