"""iso.py — monta uma figura técnica isométrica em SVG a partir de caixas 3D.

Projeção isométrica (30°): X = (x − y)·cos30 · E,  Y = ((x + y)·sen30 − z) · E
Cada caixa vira três faces (topo, esquerda, direita) com três tons do mesmo material,
desenhadas de trás para a frente. Rótulos ficam em colunas fora do desenho, ligados por
linha-guia. Passar o mouse (ou o foco do teclado) numa peça destaca a peça e o rótulo.

O quadro se ajusta à cena: a escala e a origem saem da caixa que envolve todos os vértices,
as colunas de rótulo ficam fora do desenho, rótulo longo quebra em linhas e a altura cresce
para caber tudo. Textos (título, subtítulo, desc, legenda) e idioma ficam em TEXTOS ou no JSON.

Uso:  python iso.py [--saida figura.svg]                 (cena de exemplo, abaixo)
      python iso.py --cena cena.json --saida figura.svg  (sua cena; veja --modelo-json)
      python iso.py --modelo-json > cena.json            (ponto de partida para editar)
Depois: python checar_svg.py figura.svg                   OLI Growth · licença MIT
"""
import argparse
import json
import math
import sys
from dataclasses import dataclass, asdict
from xml.sax.saxutils import escape

# ---- controles do quadro (todos em px do viewBox) -----------------------------------------
C, S = math.cos(math.radians(30)), 0.5   # isometria verdadeira; para 2:1 "de pixel" use C=1, S=0.5
LARG = 1200            # largura do quadro; a altura é calculada
MARGEM = 48            # borda externa
TOPO_DESENHO = 140     # onde começa o desenho (abaixo do título e do subtítulo)
ESCALA_MAX = 1.0       # nunca amplia além disto
ESCALA_MIN = 0.35      # abaixo disto o texto do desenho fica pequeno demais: aviso
COL_TEXTO_MAX = 280    # largura máxima do texto de um rótulo; acima disso quebra a linha
FOLGA_COLUNA = 40      # distância entre o desenho e o fim da linha-guia
PX_NOME, PX_DET = 10.6, 8.3   # largura média estimada por caractere (18 px negrito, 15 px)

TEXTOS = {
    "idioma": "pt-BR",
    "titulo": "[TÍTULO DA FIGURA]",
    "subtitulo": "[Uma frase: o que a figura explica e por onde começar a ler]",
    "desc": "Figura isométrica de um sistema em três etapas sobre uma base comum: [ENTRADA] alimenta "
            "[PROCESSAMENTO], que entrega para [SAÍDA]. Setas indicam o sentido do fluxo.",
    "legenda": {"ativo": "parte que transforma", "dado": "dado (entra ou sai)", "fluxo": "sentido do fluxo"},
}

MATERIAIS = {                                  # topo (luz), esquerda (meia-luz), direita (sombra), contorno
    "estrutura": ("#e3e7ec", "#c4cbd4", "#a3adb9", "#5b6672"),
    "ativo":     ("#7fd3c4", "#3fae9c", "#2a8576", "#1d5e54"),
    "dado":      ("#f1f3f6", "#d7dce3", "#b9c1cb", "#5b6672"),
}

ORIGEM, ESCALA = (0.0, 0.0), 1.0               # calculados por enquadrar()


def proj(x, y, z):
    ox, oy = ORIGEM
    return ox + (x - y) * C * ESCALA, oy + ((x + y) * S - z) * ESCALA


def pts(*p3):
    return " ".join(f"{X:.1f},{Y:.1f}" for X, Y in (proj(*p) for p in p3))


def quebrar(texto, px_char, largura):
    """Quebra o texto em linhas que caibam em `largura` (estimativa por caractere)."""
    max_c = max(8, int(largura / px_char))
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = (atual + " " + palavra).strip()
        if len(teste) <= max_c or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas or [""]


@dataclass
class Caixa:
    id: str
    x: float; y: float; z: float; w: float; d: float; h: float
    material: str = "estrutura"
    rotulo: str = ""
    detalhe: str = ""
    lado: str = "auto"           # coluna do rótulo: "esq", "dir" ou "auto" (a que cruza menos peças)
    ponto: tuple | None = None   # âncora 3D da linha-guia; use quando o centro do topo fica escondido

    def profundidade(self):      # ordem do pintor: menor x+y (mais ao fundo) primeiro, depois a base
        return (self.x + self.w / 2 + self.y + self.d / 2, self.z)

    def ancora(self):            # ponto escolhido ou centro da face de cima
        if self.ponto:
            return proj(*self.ponto)
        return proj(self.x + self.w / 2, self.y + self.d / 2, self.z + self.h)

    def vertices3d(self):
        x, y, z, w, d, h = self.x, self.y, self.z, self.w, self.d, self.h
        return [(x + i * w, y + j * d, z + k * h) for i in (0, 1) for j in (0, 1) for k in (0, 1)]

    def faces3d(self):
        x, y, z, w, d, h = self.x, self.y, self.z, self.w, self.d, self.h
        return [((x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)),
                ((x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)),
                ((x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h))]

    def poligonos(self):         # as três faces visíveis em coordenada de tela
        return [[proj(*p) for p in f] for f in self.faces3d()]

    def svg(self, base=False):
        topo, esq, dir_, linha = MATERIAIS[self.material]
        polys = "".join(f'<polygon points="{pts(*f)}" fill="{cor}" stroke="{linha}" stroke-width="1.2" '
                        f'stroke-linejoin="round"/>' for cor, f in zip((topo, esq, dir_), self.faces3d()))
        foco = (f' tabindex="0" role="img" aria-label="{escape(self.rotulo)}: {escape(self.detalhe)}"'
                if self.rotulo else "")
        marca = ' data-base="1"' if base else ""
        return f'<g class="parte" data-parte="{self.id}"{marca}{foco}>{polys}</g>'


def seta(a, b, cor="#1d5e54"):
    """Seta desenhada no plano z (sobre a base), de a=(x,y,z) até b."""
    (x1, y1), (x2, y2) = proj(*a), proj(*b)
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{cor}" stroke-width="3" '
            f'marker-end="url(#ponta)" stroke-linecap="round"/>')


# ---- geometria 2D para evitar e acusar cruzamentos -----------------------------------------
def _cruza(p1, p2, q1, q2):
    def o(a, b, c):
        v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return (v > 1e-9) - (v < -1e-9)
    return o(p1, p2, q1) * o(p1, p2, q2) < 0 and o(q1, q2, p1) * o(q1, q2, p2) < 0


def _dentro(p, poli):
    x, y, dentro = p[0], p[1], False
    for (x1, y1), (x2, y2) in zip(poli, poli[1:] + poli[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            dentro = not dentro
    return dentro


def segmento_cruza_poligono(a, b, poli):
    if _dentro(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), poli):
        return True
    return any(_cruza(a, b, p, q) for p, q in zip(poli, poli[1:] + poli[:1]))


def cruzamentos(cx, segs, pecas):
    """Peças (fora a base e a própria) que os segmentos da linha-guia de `cx` atravessam."""
    return sorted({p.id for p in pecas if p.id != cx.id
                   for a, b in segs for poli in p.poligonos() if segmento_cruza_poligono(a, b, poli)})


# ---- enquadramento e rótulos ----------------------------------------------------------------
def enquadrar(cena, fluxo):
    """Define ORIGEM e ESCALA para a cena caber entre as colunas de rótulo. Devolve o layout."""
    global ORIGEM, ESCALA
    ORIGEM, ESCALA = (0.0, 0.0), 1.0
    base, pecas = cena[0], cena[1:]
    vs = [proj(*v) for c in cena for v in c.vertices3d()] + [proj(*p) for f in fluxo for p in f]
    x0, x1 = min(v[0] for v in vs), max(v[0] for v in vs)
    y0, y1 = min(v[1] for v in vs), max(v[1] for v in vs)
    # lado automático: a coluna cuja linha horizontal atravessa menos peças
    for c in cena:
        if c.rotulo and c.lado == "auto":
            ax, ay = c.ancora()
            n = {lado: len(cruzamentos(c, [((ax, ay), (col, ay))], pecas))
                 for lado, col in (("esq", x0 - FOLGA_COLUNA), ("dir", x1 + FOLGA_COLUNA))}
            c.lado = min(n, key=lambda k: (n[k], 0 if (k == "esq") == (ax < (x0 + x1) / 2) else 1))
    # texto de cada rótulo quebrado na largura máxima
    textos = {c.id: (quebrar(c.rotulo, PX_NOME, COL_TEXTO_MAX), quebrar(c.detalhe, PX_DET, COL_TEXTO_MAX))
              for c in cena if c.rotulo}
    larg = {lado: max([max(len(l) * PX_NOME for l in textos[c.id][0]) for c in cena
                       if c.rotulo and c.lado == lado] +
                      [max(len(l) * PX_DET for l in textos[c.id][1]) for c in cena
                       if c.rotulo and c.lado == lado] + [0])
            for lado in ("esq", "dir")}
    esq = MARGEM + (larg["esq"] + 12 + FOLGA_COLUNA if larg["esq"] else 0)
    dir_ = LARG - MARGEM - (larg["dir"] + 12 + FOLGA_COLUNA if larg["dir"] else 0)
    ESCALA = min(ESCALA_MAX, (dir_ - esq) / max(1.0, x1 - x0))
    esq += ((dir_ - esq) - (x1 - x0) * ESCALA) / 2           # centraliza a sobra
    ORIGEM = (esq - x0 * ESCALA, TOPO_DESENHO - y0 * ESCALA)
    largura_desenho = (x1 - x0) * ESCALA
    return {"textos": textos, "col": {"esq": esq - FOLGA_COLUNA, "dir": esq + largura_desenho + FOLGA_COLUNA},
            "fundo_desenho": TOPO_DESENHO + (y1 - y0) * ESCALA}


def rotulos(cena, lay):
    """Rótulos em duas colunas. Em cada coluna, ordena pela altura da âncora e empurra para baixo
    o que encostaria no anterior (pela altura real do bloco de texto). Devolve (svg, fundo, avisos)."""
    saida, fundo, avisos, pecas = [], 0.0, [], cena[1:]
    for lado in ("esq", "dir"):
        xcol = lay["col"][lado]
        grupo = sorted((c for c in cena if c.rotulo and c.lado == lado), key=lambda c: c.ancora()[1])
        livre = -1e9                                  # primeira altura livre abaixo do rótulo anterior
        for c in grupo:
            nome, det = lay["textos"][c.id]
            ax, ay = c.ancora()
            ly = max(ay, livre + 24)
            abaixo = (len(nome) - 1) * 22 + len(det) * 19 + 6
            livre = ly + abaixo + 8
            fundo = max(fundo, ly + abaixo)
            anc = "end" if lado == "esq" else "start"
            tx = xcol - 12 if lado == "esq" else xcol + 12
            linhas = [(ly - 4 + i * 22, "nome", t) for i, t in enumerate(nome)]
            y_det = ly - 4 + (len(nome) - 1) * 22 + 22
            linhas += [(y_det + i * 19, "det", t) for i, t in enumerate(det) if t]
            txt = "".join(f'<text x="{tx}" y="{y:.1f}" text-anchor="{anc}" class="{cl}">{escape(t)}</text>'
                          for y, cl, t in linhas)
            saida.append(f'<g class="rotulo" data-parte="{c.id}">'
                         f'<polyline points="{ax:.1f},{ay:.1f} {ax:.1f},{ly:.1f} {xcol:.1f},{ly:.1f}" fill="none" '
                         f'stroke="#3b4652" stroke-width="1.2"/>'
                         f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="#3b4652"/>{txt}</g>')
            segs = [((ax, ay), (ax, ly)), ((ax, ly), (xcol, ly))]
            for outro in cruzamentos(c, segs, pecas):
                avisos.append(f"a linha-guia de '{c.id}' cruza a peça '{outro}': mude 'lado' ou 'ponto' de '{c.id}'")
    return "".join(saida), fundo, avisos


def legenda(cena, fluxo, textos_leg, y0):
    """Uma amostra por código usado na cena; quebra em mais de uma linha se não couber."""
    itens = [(m, t) for m, t in textos_leg.items() if t and (m in {c.material for c in cena[1:]} or
                                                           (m == "fluxo" and fluxo))]
    partes, x, y = [], MARGEM, y0
    for chave, texto in itens:
        larg = 28 + len(texto) * 7.8 + 40
        if x + larg > LARG - MARGEM and x > MARGEM:
            x, y = MARGEM, y + 30
        if chave == "fluxo":
            partes.append(f'<line x1="{x:.0f}" y1="{y + 9}" x2="{x + 22:.0f}" y2="{y + 9}" stroke="#1d5e54" '
                          f'stroke-width="3" marker-end="url(#ponta)"/>')
        else:
            mat = MATERIAIS[chave]
            partes.append(f'<rect x="{x:.0f}" y="{y}" width="18" height="18" fill="{mat[1]}" stroke="{mat[3]}"/>')
        partes.append(f'<text x="{x + 30:.0f}" y="{y + 14}" class="leg">{escape(texto)}</text>')
        x += larg
    return "".join(partes), (y + 18 if itens else y0 - 30)


def destaque_css(ids):
    """Uma regra por peça: ao passar o mouse ou focar a peça OU o rótulo, o resto esmaece.
    Peça esmaece por filtro e continua opaca; com opacidade, apareceria o que está atrás dela."""
    regras = []
    for i in ids:
        sel = f'[data-parte="{i}"]'
        ativo = f'svg:has({sel}:hover, {sel}:focus-visible)'
        regras.append(f'{ativo} .parte:not({sel}) {{ filter: grayscale(1) contrast(.35) brightness(1.6); }}')
        regras.append(f'{ativo} .rotulo:not({sel}) {{ opacity: .3; }}')
    return "\n".join(regras)


# ---- a cena de exemplo (ou use --cena cena.json) -------------------------------------------
CENA = [
    Caixa("base", 0, 0, 0, 520, 200, 16, "estrutura", "[BASE]", "[onde tudo roda]", "esq", ponto=(40, 175, 16)),
    Caixa("a", 30, 50, 16, 120, 100, 80, "dado", "[ENTRADA]", "[o que chega]", "esq"),
    Caixa("b", 200, 40, 16, 120, 120, 120, "ativo", "[PROCESSAMENTO]", "[o que transforma]", "dir"),
    Caixa("c", 370, 50, 16, 120, 100, 56, "dado", "[SAÍDA]", "[o que entrega]", "dir"),
]
# setas no piso, À FRENTE das caixas (y maior que a face da frente), para nenhuma caixa tapar a ponta
FLUXO = [((150, 180, 16), (196, 180, 16)), ((320, 180, 16), (366, 180, 16))]


def montar(cena=None, fluxo=None, textos=None):
    """Devolve (svg, avisos)."""
    cena, fluxo, textos = cena or CENA, FLUXO if fluxo is None else fluxo, textos or TEXTOS
    avisos = []
    lay = enquadrar(cena, fluxo)
    if ESCALA < ESCALA_MIN:
        avisos.append(f"escala {ESCALA:.2f}: a cena é larga demais para LARG={LARG}; aumente LARG, "
                      "encurte os rótulos ou divida a figura")
    base, pecas = cena[0], sorted(cena[1:], key=Caixa.profundidade)
    corpo = base.svg(base=True) + "".join(seta(a, b) for a, b in fluxo) + "".join(c.svg() for c in pecas)
    rot, fundo_rot, av = rotulos(cena, lay)
    avisos += av
    y_leg = max(lay["fundo_desenho"], fundo_rot) + 48
    leg, fundo_leg = legenda(cena, fluxo, textos.get("legenda", {}), y_leg)
    alt = int(math.ceil(fundo_leg + MARGEM))
    ids = [c.id for c in cena]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LARG} {alt}" width="100%" lang="{escape(textos.get("idioma", ""))}" role="group" aria-labelledby="fig-titulo fig-desc" font-family="'Segoe UI', Roboto, Arial, sans-serif">
<title id="fig-titulo">{escape(textos["titulo"])}</title>
<desc id="fig-desc">{escape(textos["desc"])}</desc>
<defs>
  <marker id="ponta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="#1d5e54"/>
  </marker>
  <style>
    .parte, .rotulo {{ transition: opacity 180ms ease-out, filter 180ms ease-out; }}
    .parte:focus-visible {{ outline: none; }}
    .parte:focus-visible polygon {{ stroke: #111; stroke-width: 2.5; }}
    .nome {{ font-size: 18px; font-weight: 700; fill: #1e2731; }}
    .det  {{ font-size: 15px; fill: #55616e; }}
    .titulo {{ font-size: 26px; font-weight: 700; fill: #1e2731; }}
    .sub {{ font-size: 16px; fill: #55616e; }}
    .leg {{ font-size: 14px; fill: #3b4652; }}
    {destaque_css(ids)}
    @media (prefers-reduced-motion: reduce) {{ .parte, .rotulo {{ transition: none; }} }}
  </style>
</defs>
<rect width="{LARG}" height="{alt}" fill="#f6f7f9"/>
<text x="{MARGEM}" y="64" class="titulo">{escape(textos["titulo"])}</text>
<text x="{MARGEM}" y="92" class="sub">{escape(textos.get("subtitulo", ""))}</text>
<g id="camada-desenho">{corpo}</g>
<g id="camada-rotulos">{rot}</g>
<g id="camada-legenda">{leg}</g>
</svg>
'''
    return svg, avisos


def carregar(caminho):
    """Lê a cena de um JSON: {"textos": {...}, "caixas": [...], "fluxo": [[[x,y,z],[x,y,z]], ...]}.
    A primeira caixa é a base."""
    try:
        dados = json.load(open(caminho, encoding="utf-8"))
        cena = [Caixa(**{**c, "ponto": tuple(c["ponto"]) if c.get("ponto") else None}) for c in dados["caixas"]]
        fluxo = [(tuple(a), tuple(b)) for a, b in dados.get("fluxo", [])]
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.exit(f"erro ao ler a cena '{caminho}': {e}")
    for c in cena:
        if c.material not in MATERIAIS:
            sys.exit(f"erro: material '{c.material}' da peça '{c.id}' não existe ({', '.join(MATERIAIS)})")
        if c.lado not in ("esq", "dir", "auto"):
            sys.exit(f"erro: lado '{c.lado}' da peça '{c.id}' deve ser esq, dir ou auto")
    textos = {**TEXTOS, **dados.get("textos", {})}
    return cena, fluxo, textos


def main():
    for fluxo_saida in (sys.stdout, sys.stderr):
        try:
            fluxo_saida.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Figura isométrica em SVG a partir de caixas 3D.")
    ap.add_argument("--cena", help="arquivo JSON com textos, caixas e fluxo (sem ele: cena de exemplo)")
    ap.add_argument("--saida", default="exemplo.svg")
    ap.add_argument("--modelo-json", action="store_true", help="imprime a cena de exemplo em JSON e sai")
    a = ap.parse_args()
    if a.modelo_json:
        print(json.dumps({"textos": TEXTOS, "caixas": [asdict(c) for c in CENA],
                          "fluxo": [list(map(list, f)) for f in FLUXO]}, ensure_ascii=False, indent=2))
        return
    cena, fluxo, textos = carregar(a.cena) if a.cena else (CENA, FLUXO, TEXTOS)
    svg, avisos = montar(cena, fluxo, textos)
    with open(a.saida, "w", encoding="utf-8") as f:
        f.write(svg)
    print("gravado:", a.saida, f"(escala {ESCALA:.2f})")
    for av in avisos:
        print("aviso:", av)
    print("confira no render: python checar_svg.py", a.saida)


if __name__ == "__main__":
    main()
