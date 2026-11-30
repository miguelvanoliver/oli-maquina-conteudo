"""gerar_deck.py — exemplo de deck 16:9 gerado por código com python-pptx (MIT).

Mostra o método: grade em pt, caixas com tamanho explícito e autoajuste DESLIGADO,
tipografia por papel, imagem em "cover" sem distorcer e saída em cópia versionada.

Uso:  python gerar_deck.py [--pasta saida] [--imagem foto.jpg]
Requer: python-pptx, Pillow.   OLI Growth · licença MIT
"""
import argparse
import pathlib
import re

from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Pt

# ---- unidades e grade (tudo em pt; 1 pt = 12 700 EMU; 16:9 = 960 x 540 pt = 1920 x 1080 px @2x)
LARG, ALT = 960, 540
MARGEM = 60                     # pt (= 120 px @2x)
COLUNAS, CALHA = 12, 16
COL = (LARG - 2 * MARGEM - (COLUNAS - 1) * CALHA) / COLUNAS   # 55,33 pt


def x_col(i: int) -> float:
    """Borda esquerda da coluna i (0..11)."""
    return MARGEM + i * (COL + CALHA)


def w_cols(n: int) -> float:
    """Largura de n colunas somando as calhas internas."""
    return n * COL + (n - 1) * CALHA


# ---- tipografia por papel (tamanho em pt, entrelinha, negrito, cor)
COR = {"fundo": "101318", "texto": "EEF0F2", "apoio": "8F98A3", "acento": "FF5A36"}
FONTE_TITULO, FONTE_TEXTO = "Arial Narrow", "Arial"          # troque pelas fontes de [SUA MARCA]
PAPEIS = {
    "display": dict(tam=60, entre=1.0, negrito=True, fonte=FONTE_TITULO, cor="texto"),
    "titulo":  dict(tam=32, entre=1.05, negrito=True, fonte=FONTE_TITULO, cor="texto"),
    "corpo":   dict(tam=18, entre=1.4, negrito=False, fonte=FONTE_TEXTO, cor="texto"),
    "legenda": dict(tam=12, entre=1.35, negrito=False, fonte=FONTE_TEXTO, cor="apoio"),
    "rotulo":  dict(tam=11, entre=1.2, negrito=True, fonte=FONTE_TEXTO, cor="acento"),
    "numero":  dict(tam=150, entre=0.9, negrito=True, fonte=FONTE_TITULO, cor="acento"),
}


def rgb(hexa: str) -> RGBColor:
    return RGBColor.from_string(hexa)


def fundo(slide, cor: str):
    preench = slide.background.fill
    preench.solid()
    preench.fore_color.rgb = rgb(COR[cor])


def texto(slide, x, y, w, h, conteudo: str, papel: str, alinhar=PP_ALIGN.LEFT, ancora=MSO_ANCHOR.TOP):
    """Caixa de texto com geometria explícita. O autoajuste fica DESLIGADO:
    a caixa não cresce depois de posicionada, então o que você mede é o que vai para a tela."""
    p = PAPEIS[papel]
    caixa = slide.shapes.add_textbox(Pt(x), Pt(y), Pt(w), Pt(h))
    caixa.name = f"{papel}:{conteudo[:20]}"
    tf = caixa.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE   # a caixa nova do python-pptx vem com autoajuste ligado (spAutoFit)
    tf.word_wrap = True
    tf.vertical_anchor = ancora
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, linha in enumerate(conteudo.split("\n")):
        par = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        par.alignment = alinhar
        par.line_spacing = p["entre"]
        run = par.add_run()
        run.text = linha
        f = run.font
        f.size, f.bold, f.name = Pt(p["tam"]), p["negrito"], p["fonte"]
        f.color.rgb = rgb(COR[p["cor"]])
    return caixa


def imagem_cover(slide, caminho, x, y, w, h, ancora="centro"):
    """Preenche a área w x h sem distorcer: escala pela dimensão que falta e recorta o excesso.
    ancora: 'centro' ou 'topo' (rostos e horizontes costumam pedir 'topo')."""
    with Image.open(caminho) as im:
        iw, ih = im.size
    foto = slide.shapes.add_picture(str(caminho), Pt(x), Pt(y), Pt(w), Pt(h))
    r_img, r_area = iw / ih, w / h
    if r_img > r_area:                       # imagem mais larga: corta laterais
        sobra = 1 - r_area / r_img
        foto.crop_left = foto.crop_right = sobra / 2
    elif r_img < r_area:                     # imagem mais alta: corta topo/base
        sobra = 1 - r_img / r_area
        if ancora == "topo":
            foto.crop_top, foto.crop_bottom = 0.0, sobra
        else:
            foto.crop_top = foto.crop_bottom = sobra / 2
    return foto


def proxima_versao(pasta: pathlib.Path, base: str) -> pathlib.Path:
    """deck-v1.pptx, deck-v2.pptx... nunca sobrescreve uma versão anterior."""
    usadas = [int(m.group(1)) for f in pasta.glob(f"{base}-v*.pptx") if (m := re.search(r"-v(\d+)\.pptx$", f.name))]
    return pasta / f"{base}-v{max(usadas, default=0) + 1}.pptx"


def imagem_de_teste(destino: pathlib.Path) -> pathlib.Path:
    """Gera uma imagem 3:2 com grade, para conferir no render que o recorte não distorceu (quadrados continuam quadrados)."""
    im = Image.new("RGB", (1500, 1000), (40, 46, 56))
    d = ImageDraw.Draw(im)
    for c in range(0, 1500, 100):
        d.line([(c, 0), (c, 1000)], fill=(90, 98, 110), width=3)
    for r in range(0, 1000, 100):
        d.line([(0, r), (1500, r)], fill=(90, 98, 110), width=3)
    d.ellipse([600, 350, 900, 650], outline=(255, 90, 54), width=12)   # círculo: se virar elipse, distorceu
    im.save(destino)
    return destino


def montar(pasta: pathlib.Path, imagem: pathlib.Path | None) -> pathlib.Path:
    pasta.mkdir(parents=True, exist_ok=True)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Pt(LARG), Pt(ALT)
    vazio = prs.slide_layouts[6]                      # layout em branco: nada herdado de placeholder
    imagem = imagem or imagem_de_teste(pasta / "imagem-teste.png")

    # 1. capa
    s = prs.slides.add_slide(vazio); fundo(s, "fundo")
    texto(s, x_col(0), MARGEM, w_cols(6), 16, "[SUA MARCA]", "rotulo")
    texto(s, x_col(0), 250, w_cols(10), 140, "[TÍTULO DA\nAPRESENTAÇÃO]", "display", ancora=MSO_ANCHOR.BOTTOM)
    texto(s, x_col(0), 410, w_cols(8), 20, "[QUEM APRESENTA] · [EVENTO] · [DATA]", "legenda")

    # 2. texto em 6 colunas + imagem sangrando a direita (cover)
    s = prs.slides.add_slide(vazio); fundo(s, "fundo")
    texto(s, x_col(0), MARGEM, w_cols(6), 16, "[ETAPA 2 DE 3]", "rotulo")
    texto(s, x_col(0), 92, w_cols(6), 72, "[TÍTULO CURTO EM\nATÉ DUAS LINHAS]", "titulo")
    texto(s, x_col(0), 190, w_cols(6), 160,
          "[Duas ou três frases de apoio. O slide dá o gancho visual; a explicação fica na fala.]", "corpo")
    inicio = x_col(7)
    imagem_cover(s, imagem, inicio, 0, LARG - inicio, ALT, ancora="centro")

    # 3. número grande + o que ele mede
    s = prs.slides.add_slide(vazio); fundo(s, "fundo")
    texto(s, x_col(0), 200, w_cols(7), 150, "[42%]", "numero", ancora=MSO_ANCHOR.BOTTOM)
    texto(s, x_col(8), 260, w_cols(4), 60, "[O que esse número mede, em uma frase]", "corpo")
    texto(s, x_col(8), 330, w_cols(4), 20, "Fonte: [ORIGEM, ANO DA PUBLICAÇÃO]", "legenda")

    saida = proxima_versao(pasta, "deck")
    prs.save(saida)
    return saida


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pasta", default="saida")
    ap.add_argument("--imagem", type=pathlib.Path)
    a = ap.parse_args()
    print("gravado:", montar(pathlib.Path(a.pasta), a.imagem))
