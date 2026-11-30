"""checar_svg.py — confere no render (Chrome) uma figura gerada pelo iso.py.

Tipos medidos:
  1. texto fora do quadro (viewBox)
  2. texto sobre texto
  3. texto sobre peça (rótulo, título ou legenda caindo em cima do desenho)
  4. linha-guia atravessando peça (fora a base e a própria peça)
Não mede: contraste, ponta de seta escondida, ordem de desenho errada, sentido do texto.

Uso:  python checar_svg.py figura.svg [--canal chrome|msedge|chromium]
      python checar_svg.py --controle     (planta um defeito de cada tipo e confere que acusa)
Sai 0 sem problema, 1 com problema, 2 se não conseguiu medir.   OLI Growth · licença MIT
"""
import argparse
import os
import pathlib
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iso import segmento_cruza_poligono  # noqa: E402  (mesma geometria do gerador)

TIPOS = "texto fora do quadro; texto sobre texto; texto sobre peça; linha-guia atravessando peça"

JS = """() => {
  const svg = document.querySelector('svg');
  const vb = svg.viewBox.baseVal;
  svg.setAttribute('width', vb.width); svg.setAttribute('height', vb.height);
  svg.style.width = vb.width + 'px'; svg.style.height = vb.height + 'px';
  const m0 = svg.getScreenCTM().inverse();
  const pt = (x, y, el) => { const p = svg.createSVGPoint(); p.x = x; p.y = y;
    const q = p.matrixTransform(el.getScreenCTM()).matrixTransform(m0); return [q.x, q.y]; };
  const textos = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => {
    const b = t.getBBox(); const a = pt(b.x, b.y, t), c = pt(b.x + b.width, b.y + b.height, t);
    return {txt: t.textContent.trim().slice(0, 40), r: [a[0], a[1], c[0], c[1]]}; });
  const pecas = [...svg.querySelectorAll('.parte')].map(g => ({id: g.dataset.parte, base: g.dataset.base === '1',
    polis: [...g.querySelectorAll('polygon')].map(p => [...p.points].map(q => pt(q.x, q.y, p)))}));
  const guias = [...svg.querySelectorAll('.rotulo polyline')].map(l => ({id: l.closest('.rotulo').dataset.parte,
    pts: [...l.points].map(q => pt(q.x, q.y, l))}));
  return {w: vb.width, h: vb.height, textos, pecas, guias};
}"""


def medir(caminho, canal="chrome"):
    from playwright.sync_api import sync_playwright
    fonte = pathlib.Path(caminho).read_text(encoding="utf-8")
    with sync_playwright() as p:
        nav = p.chromium.launch(**({} if canal == "chromium" else {"channel": canal}))
        pg = nav.new_page(viewport={"width": 1600, "height": 1200})
        pg.set_content("<!doctype html><html><body style='margin:0'>" + fonte + "</body></html>")
        d = pg.evaluate(JS)
        nav.close()
    return d


def _rect_poli(r, poli):
    x0, y0, x1, y1 = r[0] + 1, r[1] + 1, r[2] - 1, r[3] - 1
    cantos = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    lados = list(zip(cantos, cantos[1:] + cantos[:1]))
    if any(x0 <= px <= x1 and y0 <= py <= y1 for px, py in poli):
        return True
    return any(segmento_cruza_poligono(a, b, poli) for a, b in lados)


def problemas(d):
    out = []
    for t in d["textos"]:
        x0, y0, x1, y1 = t["r"]
        if x0 < -0.5 or y0 < -0.5 or x1 > d["w"] + 0.5 or y1 > d["h"] + 0.5:
            out.append(("texto fora do quadro", f"'{t['txt']}'"))
    ts = d["textos"]
    for i in range(len(ts)):
        for j in range(i + 1, len(ts)):
            a, b = ts[i]["r"], ts[j]["r"]
            if min(a[2], b[2]) - max(a[0], b[0]) > 3 and min(a[3], b[3]) - max(a[1], b[1]) > 3:
                out.append(("texto sobre texto", f"'{ts[i]['txt']}' x '{ts[j]['txt']}'"))
    for t in ts:
        for p in d["pecas"]:
            if any(_rect_poli(t["r"], poli) for poli in p["polis"]):
                out.append(("texto sobre peça", f"'{t['txt']}' sobre '{p['id']}'"))
                break
    for g in d["guias"]:
        segs = list(zip(g["pts"], g["pts"][1:]))
        for p in d["pecas"]:
            if p["base"] or p["id"] == g["id"]:
                continue
            if any(segmento_cruza_poligono(a, b, poli) for a, b in segs for poli in p["polis"]):
                out.append(("linha-guia atravessando peça", f"'{g['id']}' cruza '{p['id']}'"))
    return out


def relatorio(caminho, canal):
    try:
        d = medir(caminho, canal)
    except Exception as e:  # arquivo ausente, SVG inválido, navegador ausente
        print(f"erro: não consegui medir '{caminho}': {e}", file=sys.stderr)
        sys.exit(2)
    ps = problemas(d)
    for tipo, det in ps:
        print(f"  [{tipo}] {det}")
    if ps:
        print(f"{caminho}: {len(ps)} problema(s)")
    else:
        print(f"{caminho}: 0 problemas DOS TIPOS MEDIDOS: {TIPOS}")
    return ps


def controle(canal):
    """Gera a figura de exemplo, planta um defeito de cada tipo e confere que cada um é acusado."""
    import iso
    limpo, _ = iso.montar()
    plantas = {
        "texto fora do quadro": '<text x="1150" y="200" class="nome">rótulo comprido que sai do quadro</text>',
        "texto sobre texto": '<text x="48" y="64" class="titulo">TÍTULO DUPLICADO</text>',
        "texto sobre peça": f'<text x="{iso.proj(260, 100, 136)[0]:.0f}" y="{iso.proj(260, 100, 136)[1]:.0f}" class="nome">X</text>',
        "linha-guia atravessando peça": ('<g class="rotulo" data-parte="a"><polyline points="'
                                         f'{iso.proj(90, 100, 96)[0]:.0f},{iso.proj(90, 100, 96)[1]:.0f} '
                                         f'{iso.LARG - 60},{iso.proj(90, 100, 96)[1]:.0f}"/></g>'),
    }
    tmp = tempfile.mkdtemp(prefix="checar_svg_")
    erros = 0
    casos = [("limpo", limpo, None)] + [(k, limpo.replace("</svg>", v + "</svg>"), k) for k, v in plantas.items()]
    for nome, svg, esperado in casos:
        arq = os.path.join(tmp, "caso.svg")
        open(arq, "w", encoding="utf-8").write(svg)
        tipos = {t for t, _ in problemas(medir(arq, canal))}
        certo = (not tipos) if esperado is None else (esperado in tipos)
        erros += not certo
        print(f"  [{'ok' if certo else 'FALHOU'}] {nome}: esperado "
              f"{'nenhum problema' if esperado is None else esperado}, obtido {sorted(tipos) or 'nenhum'}")
        os.remove(arq)
    os.rmdir(tmp)
    if erros:
        print(f"controle: FALHOU ({erros}); não confie no checador até corrigir.")
        sys.exit(1)
    print(f"controle: ok · acusa {TIPOS}.")


def main():
    for f in (sys.stdout, sys.stderr):
        try:
            f.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Confere no render uma figura isométrica em SVG.")
    ap.add_argument("svg", nargs="?")
    ap.add_argument("--canal", default="chrome", help="chrome, msedge ou chromium")
    ap.add_argument("--controle", action="store_true", help="planta um defeito de cada tipo e confere")
    a = ap.parse_args()
    if a.controle:
        controle(a.canal)
        return
    if not a.svg:
        ap.error("informe o SVG ou use --controle")
    sys.exit(1 if relatorio(a.svg, a.canal) else 0)


if __name__ == "__main__":
    main()
