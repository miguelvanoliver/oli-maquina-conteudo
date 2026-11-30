"""iso.py — monta uma figura técnica isométrica em SVG a partir de caixas 3D.

Projeção isométrica (30°): X = (x − y)·cos30 · E,  Y = ((x + y)·sen30 − z) · E
Cada caixa vira três faces (topo, esquerda, direita) com três tons do mesmo material,
desenhadas de trás para a frente. Rótulos ficam em colunas fora do desenho, ligados por
linha-guia. Passar o mouse (ou o foco do teclado) numa peça ou no rótulo destaca os dois.

Uso:  python iso.py [--saida exemplo.svg]
Edite a lista CENA para descrever o seu sistema.   OLI Growth · licença MIT
"""
import argparse
import math
from dataclasses import dataclass
from xml.sax.saxutils import escape

C, S = math.cos(math.radians(30)), 0.5        # isometria verdadeira; para 2:1 "de pixel" use C=1, S=0.5 e escala menor
LARG, ALT = 1200, 760
ORIGEM = (470, 300)                            # onde cai o ponto (0,0,0) na tela
ESCALA = 1.0

MATERIAIS = {                                  # topo (luz), esquerda (meia-luz), direita (sombra), contorno
    "estrutura": ("#e3e7ec", "#c4cbd4", "#a3adb9", "#5b6672"),
    "ativo":     ("#7fd3c4", "#3fae9c", "#2a8576", "#1d5e54"),
    "dado":      ("#f1f3f6", "#d7dce3", "#b9c1cb", "#5b6672"),
}


def proj(x, y, z):
    ox, oy = ORIGEM
    return ox + (x - y) * C * ESCALA, oy + ((x + y) * S - z) * ESCALA


def pts(*p3):
    return " ".join(f"{X:.1f},{Y:.1f}" for X, Y in (proj(*p) for p in p3))


@dataclass
class Caixa:
    id: str
    x: float; y: float; z: float; w: float; d: float; h: float
    material: str = "estrutura"
    rotulo: str = ""
    detalhe: str = ""
    lado: str = "dir"            # coluna do rótulo: "esq" ou "dir"
    ponto: tuple | None = None   # âncora 3D da linha-guia; use quando o centro do topo fica escondido

    def profundidade(self):      # ordem do pintor: menor x+y (mais ao fundo) primeiro, depois a base
        return (self.x + self.w / 2 + self.y + self.d / 2, self.z)

    def ancora(self):            # ponto escolhido ou centro da face de cima
        if self.ponto:
            return proj(*self.ponto)
        return proj(self.x + self.w / 2, self.y + self.d / 2, self.z + self.h)

    def svg(self):
        x, y, z, w, d, h = self.x, self.y, self.z, self.w, self.d, self.h
        topo, esq, dir_, linha = MATERIAIS[self.material]
        faces = [
            (topo, pts((x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h))),
            (esq,  pts((x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h))),
            (dir_, pts((x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h))),
        ]
        polys = "".join(f'<polygon points="{p}" fill="{cor}" stroke="{linha}" stroke-width="1.2" stroke-linejoin="round"/>'
                        for cor, p in faces)
        foco = f' tabindex="0" role="img" aria-label="{escape(self.rotulo)}: {escape(self.detalhe)}"' if self.rotulo else ""
        return f'<g class="parte" data-parte="{self.id}"{foco}>{polys}</g>'


def seta(a, b, cor="#1d5e54"):
    """Seta desenhada no plano z (sobre a base), de a=(x,y,z) até b."""
    (x1, y1), (x2, y2) = proj(*a), proj(*b)
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{cor}" stroke-width="3" '
            f'marker-end="url(#ponta)" stroke-linecap="round"/>')


def rotulos(caixas, col_esq=250, col_dir=950, passo=64):
    """Rótulos em duas colunas. Dentro de cada coluna, ordena pela altura da âncora e empurra
    para baixo o que ficaria a menos de `passo` px do anterior: as linhas-guia nunca se cruzam."""
    saida = []
    for lado, xcol in (("esq", col_esq), ("dir", col_dir)):
        grupo = sorted((c for c in caixas if c.rotulo and c.lado == lado), key=lambda c: c.ancora()[1])
        ultimo = -1e9
        for c in grupo:
            ax, ay = c.ancora()
            ly = max(ay, ultimo + passo)
            ultimo = ly
            ancora_txt = "end" if lado == "esq" else "start"
            tx = xcol - 12 if lado == "esq" else xcol + 12
            saida.append(
                f'<g class="rotulo" data-parte="{c.id}">'
                f'<polyline points="{ax:.1f},{ay:.1f} {ax:.1f},{ly:.1f} {xcol},{ly:.1f}" fill="none" stroke="#3b4652" stroke-width="1.2"/>'
                f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="#3b4652"/>'
                f'<text x="{tx}" y="{ly - 4:.1f}" text-anchor="{ancora_txt}" class="nome">{escape(c.rotulo)}</text>'
                f'<text x="{tx}" y="{ly + 18:.1f}" text-anchor="{ancora_txt}" class="det">{escape(c.detalhe)}</text></g>')
    return "".join(saida)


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


# ---- a cena: descreva aqui o seu sistema -------------------------------------------------
CENA = [
    Caixa("base", 0, 0, 0, 520, 200, 16, "estrutura", "[BASE]", "[onde tudo roda]", "esq", ponto=(40, 175, 16)),
    Caixa("a", 30, 50, 16, 120, 100, 80, "dado", "[ENTRADA]", "[o que chega]", "esq"),
    Caixa("b", 200, 40, 16, 120, 120, 120, "ativo", "[PROCESSAMENTO]", "[o que transforma]", "dir"),
    Caixa("c", 370, 50, 16, 120, 100, 56, "dado", "[SAÍDA]", "[o que entrega]", "dir"),
]
# setas no piso, À FRENTE das caixas (y maior que a face da frente), para nenhuma caixa tapar a ponta
FLUXO = [((150, 180, 16), (196, 180, 16)), ((320, 180, 16), (366, 180, 16))]


def montar() -> str:
    base, pecas = CENA[0], sorted(CENA[1:], key=Caixa.profundidade)
    ids = [c.id for c in CENA]
    corpo = base.svg() + "".join(seta(a, b) for a, b in FLUXO) + "".join(c.svg() for c in pecas)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LARG} {ALT}" width="100%" role="group" aria-labelledby="fig-titulo fig-desc" font-family="'Segoe UI', Roboto, Arial, sans-serif">
<title id="fig-titulo">[TÍTULO DA FIGURA]</title>
<desc id="fig-desc">Figura isométrica de um sistema em três etapas sobre uma base comum: [ENTRADA] alimenta [PROCESSAMENTO], que entrega para [SAÍDA]. Setas indicam o sentido do fluxo.</desc>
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
<rect width="{LARG}" height="{ALT}" fill="#f6f7f9"/>
<text x="48" y="64" class="titulo">[TÍTULO DA FIGURA]</text>
<text x="48" y="92" class="sub">[Uma frase: o que a figura explica e por onde começar a ler]</text>
<g id="camada-desenho">{corpo}</g>
<g id="camada-rotulos">{rotulos(CENA)}</g>
<g id="camada-legenda" transform="translate(48 {ALT - 64})">
  <rect width="18" height="18" fill="{MATERIAIS['ativo'][1]}" stroke="{MATERIAIS['ativo'][3]}"/><text x="28" y="14" class="leg">parte que transforma</text>
  <rect x="220" width="18" height="18" fill="{MATERIAIS['dado'][1]}" stroke="{MATERIAIS['dado'][3]}"/><text x="248" y="14" class="leg">dado (entra ou sai)</text>
  <line x1="420" y1="9" x2="458" y2="9" stroke="#1d5e54" stroke-width="3" marker-end="url(#ponta)"/><text x="470" y="14" class="leg">sentido do fluxo</text>
</g>
</svg>
'''


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", default="exemplo.svg")
    a = ap.parse_args()
    with open(a.saida, "w", encoding="utf-8") as f:
        f.write(montar())
    print("gravado:", a.saida)
