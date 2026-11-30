"""auditar_pptx.py — lê o ARQUIVO .pptx e aponta o que costuma quebrar o layout.

Não estima quebra de linha: lê atributos reais do XML e a geometria das formas.
  1. autoajuste ligado (a:spAutoFit ou a:normAutofit) -> a caixa muda de tamanho sozinha
  2. caixa de texto fora da margem de segurança ou fora do slide
  3. caixa de texto encostando em outra caixa de texto (respiro mínimo)
  4. texto sobre forma opaca que foi desenhada DEPOIS dele (fica tapado)
O que este script não vê (quebra de linha real, palavra partida, contraste): só o render mostra.

Uso:  python auditar_pptx.py deck-v3.pptx [--margem 60] [--respiro 8] [--controle]
Sai com código 1 se encontrar problema.   OLI Growth · licença MIT
"""
import argparse
import sys
import tempfile
from itertools import combinations

from pptx import Presentation
from pptx.util import Emu, Pt

NS_A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
TIPOS = ("autoajuste ligado; caixa de texto fora da margem ou do slide; caixa de texto encostando em outra; "
         "texto sob forma opaca desenhada depois")


def pt(v) -> float:
    return Emu(v).pt


def caixa(sh):
    return (pt(sh.left), pt(sh.top), pt(sh.left + sh.width), pt(sh.top + sh.height))


def encosta(a, b, d) -> bool:
    return a[0] < b[2] + d and b[0] < a[2] + d and a[1] < b[3] + d and b[1] < a[3] + d


def autoajuste(sh) -> str | None:
    body = sh.text_frame._txBody.find(f"{NS_A}bodyPr")
    if body is None:
        return None
    if body.find(f"{NS_A}spAutoFit") is not None:
        return "spAutoFit (caixa cresce para caber o texto)"
    if body.find(f"{NS_A}normAutofit") is not None:
        return "normAutofit (fonte encolhe para caber)"
    if body.find(f"{NS_A}noAutofit") is None and sh.is_placeholder:
        return "herdado do layout (placeholder sem regra explícita: conferir)"
    return None


def tem_texto(sh) -> bool:
    return sh.has_text_frame and sh.text_frame.text.strip() != ""


def opaca(sh) -> bool:
    """Forma desenhada com preenchimento sólido (retângulo, cartão, faixa). Imagens não entram aqui."""
    try:
        return sh.shape_type in (1, 5) and sh.fill.type == 1   # AUTO_SHAPE/FREEFORM com MSO_FILL.SOLID
    except Exception:
        return False


def auditar(caminho: str, margem: float, respiro: float) -> list[str]:
    prs = Presentation(caminho)
    W, H = pt(prs.slide_width), pt(prs.slide_height)
    achados = []
    for n, slide in enumerate(prs.slides, 1):
        formas = list(slide.shapes)
        textos = [s for s in formas if tem_texto(s)]
        for s in textos:
            if (motivo := autoajuste(s)):
                achados.append(f"slide {n} · '{s.name}': autoajuste {motivo}")
            x0, y0, x1, y1 = caixa(s)
            if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
                achados.append(f"slide {n} · '{s.name}': caixa sai do slide")
            elif x0 < margem or y0 < margem or x1 > W - margem or y1 > H - margem:
                achados.append(f"slide {n} · '{s.name}': caixa invade a margem de {margem:g} pt")
        for a, b in combinations(textos, 2):
            if encosta(caixa(a), caixa(b), respiro):
                achados.append(f"slide {n} · '{a.name}' x '{b.name}': caixas de texto a menos de {respiro:g} pt")
        for i, s in enumerate(formas):
            if not tem_texto(s):
                continue
            for depois in formas[i + 1:]:          # ordem de desenho: quem vem depois fica por cima
                if opaca(depois) and encosta(caixa(s), caixa(depois), 0):
                    achados.append(f"slide {n} · '{s.name}' fica sob a forma opaca '{depois.name}'")
    return achados


def controle() -> bool:
    """Monta um deck com erros conhecidos e confere se o auditor acusa cada um."""
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    prs = Presentation()
    prs.slide_width, prs.slide_height = Pt(960), Pt(540)
    s = prs.slides.add_slide(prs.slide_layouts[6])
    a = s.shapes.add_textbox(Pt(100), Pt(100), Pt(300), Pt(40)); a.text_frame.text = "autoajuste padrão"
    b = s.shapes.add_textbox(Pt(100), Pt(142), Pt(300), Pt(40)); b.text_frame.text = "colado"
    c = s.shapes.add_textbox(Pt(10), Pt(300), Pt(200), Pt(40)); c.text_frame.text = "na margem"
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Pt(90), Pt(90), Pt(100), Pt(100))
    r.fill.solid(); r.fill.fore_color.rgb = RGBColor(0, 0, 0)
    with tempfile.TemporaryDirectory() as d:
        arq = f"{d}/controle.pptx"
        prs.save(arq)
        texto = "\n".join(auditar(arq, 60, 8))
    esperados = ["spAutoFit", "a menos de", "invade a margem", "forma opaca"]
    faltam = [e for e in esperados if e not in texto]
    print("controle:", "OK, todos os erros plantados foram acusados" if not faltam else f"FALHOU, não acusou {faltam}")
    return not faltam


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx", nargs="?")
    ap.add_argument("--margem", type=float, default=60.0, help="margem de segurança em pt")
    ap.add_argument("--respiro", type=float, default=8.0, help="distância mínima entre caixas de texto, em pt")
    ap.add_argument("--controle", action="store_true", help="testa o próprio auditor com erros plantados")
    a = ap.parse_args()
    if a.controle:
        sys.exit(0 if controle() else 2)
    if not a.pptx:
        ap.error("informe o arquivo .pptx (ou use --controle)")
    resultado = auditar(a.pptx, a.margem, a.respiro)
    for linha in resultado:
        print(linha)
    if resultado:
        print(f"{len(resultado)} problema(s) em {a.pptx}")
    else:
        print(f"{a.pptx}: 0 problemas DOS TIPOS MEDIDOS: {TIPOS}")
    print("ATENÇÃO: este auditor não vê texto estourando a caixa (com autoajuste desligado a caixa não cresce e o\n"
          "texto passa da borda), quebra de linha, palavra partida nem contraste. Isso só aparece no render:\n"
          "rode  python renderizar.py " + a.pptx + "  e olhe cada PNG antes de entregar.")
    sys.exit(1 if resultado else 0)
