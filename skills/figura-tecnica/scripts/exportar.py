"""exportar.py — exporta um SVG para PNG (em alta) e PDF usando um navegador Chromium.

Usa o Playwright com o Chrome/Edge já instalado (channel) ou o Chromium do Playwright.
O tamanho sai do viewBox do SVG.

Uso:  python exportar.py figura.svg [--escala 2] [--canal chrome|msedge|chromium]
OLI Growth · licença MIT
"""
import argparse
import pathlib
import re

from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("svg")
ap.add_argument("--escala", type=float, default=2.0, help="2 = PNG com o dobro de pixels do viewBox")
ap.add_argument("--canal", default="chrome")
a = ap.parse_args()

arq = pathlib.Path(a.svg).resolve()
fonte = arq.read_text(encoding="utf-8")
m = re.search(r'viewBox="\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+([\d.]+)"', fonte)
if not m:
    raise SystemExit("SVG sem viewBox: defina viewBox para exportar com tamanho previsível.")
w, h = (round(float(v)) for v in m.groups())
# svg como bloco e no tamanho exato: inline, ele ganha o espaço da linha de base e o PDF vira 2 páginas
estilo = f"@page{{margin:0}} html,body{{margin:0}} svg{{display:block;width:{w}px;height:{h}px}}"
pagina = f"<!doctype html><html><head><style>{estilo}</style></head><body>{fonte}</body></html>"

with sync_playwright() as p:
    nav = p.chromium.launch(**({} if a.canal == "chromium" else {"channel": a.canal}))
    pg = nav.new_page(viewport={"width": w, "height": h}, device_scale_factor=a.escala)
    pg.set_content(pagina)
    pg.screenshot(path=str(arq.with_suffix(".png")), clip={"x": 0, "y": 0, "width": w, "height": h})
    pg.pdf(path=str(arq.with_suffix(".pdf")), width=f"{w}px", height=f"{h}px", print_background=True)
    nav.close()

print("gravado:", arq.with_suffix(".png").name, f"({int(w * a.escala)}x{int(h * a.escala)})", "e", arq.with_suffix(".pdf").name)
