"""renderizar.py — exporta cada slide de um .pptx para PNG, para conferir com os olhos.

Tenta, nesta ordem:
  1. LibreOffice (soffice) -> PDF -> PNG (pdftoppm ou PyMuPDF, o que existir)
  2. PowerPoint instalado no Windows, via automação COM chamada pelo PowerShell
O render do LibreOffice pode diferir do PowerPoint em fonte e quebra de linha: confira
no programa em que o deck vai ser apresentado.

Uso:  python renderizar.py deck-v3.pptx [--saida pasta] [--largura 1920]
OLI Growth · licença MIT
"""
import argparse
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

PS_EXPORTAR = r"""
$ErrorActionPreference = 'Stop'
$app = New-Object -ComObject PowerPoint.Application
$abertas = $app.Presentations.Count
$p = $app.Presentations.Open($env:DECK_ARQ, $true, $false, $false)   # só leitura, sem janela
try { $p.Export($env:DECK_SAIDA, 'PNG', [int]$env:DECK_LARG, [int]$env:DECK_ALT) }
finally { $p.Close(); if ($abertas -eq 0) { $app.Quit() } }
"""


def via_libreoffice(arq: pathlib.Path, saida: pathlib.Path, largura: int) -> bool:
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return False
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", tmp, str(arq)], check=True,
                       capture_output=True)
        pdf = pathlib.Path(tmp) / (arq.stem + ".pdf")
        if shutil.which("pdftoppm"):
            subprocess.run(["pdftoppm", "-png", "-scale-to-x", str(largura), "-scale-to-y", "-1", str(pdf),
                            str(saida / "slide")], check=True)
            return True
        try:
            import fitz  # PyMuPDF
        except ImportError:
            shutil.copy(pdf, saida / pdf.name)
            print("PDF gerado; instale pdftoppm ou PyMuPDF para virar PNG:", saida / pdf.name)
            return True
        doc = fitz.open(pdf)
        for i, pagina in enumerate(doc, 1):
            zoom = largura / pagina.rect.width
            pagina.get_pixmap(matrix=fitz.Matrix(zoom, zoom)).save(saida / f"slide-{i:02d}.png")
        return True


def via_powerpoint(arq: pathlib.Path, saida: pathlib.Path, largura: int) -> bool:
    if os.name != "nt":
        return False
    env = dict(os.environ, DECK_ARQ=str(arq), DECK_SAIDA=str(saida), DECK_LARG=str(largura),
               DECK_ALT=str(round(largura * 9 / 16)))
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", PS_EXPORTAR],
                       env=env, capture_output=True, text=True)
    if r.returncode != 0:
        print("PowerPoint indisponível:", r.stderr.strip()[:300])
        return False
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx")
    ap.add_argument("--saida")
    ap.add_argument("--largura", type=int, default=1920)
    a = ap.parse_args()
    arq = pathlib.Path(a.pptx).resolve()
    saida = pathlib.Path(a.saida or arq.with_name(arq.stem + "-png")).resolve()
    saida.mkdir(parents=True, exist_ok=True)
    if via_libreoffice(arq, saida, a.largura) or via_powerpoint(arq, saida, a.largura):
        print("PNGs em:", saida, "->", sorted(p.name for p in saida.glob("*.png")))
        sys.exit(0)
    print("Nenhum renderizador encontrado. Instale o LibreOffice ou abra no PowerPoint e exporte como PNG.")
    sys.exit(1)
