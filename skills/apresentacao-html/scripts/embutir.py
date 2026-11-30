"""embutir.py — transforma um deck HTML em arquivo único para rodar offline.

Troca cada url(...) do CSS e cada src="..."/poster="..." que aponta para arquivo LOCAL
por um data: URI em base64. Endereços http(s), data: e âncoras ficam como estão.
Grava <nome>-offline.html ao lado do original. Só biblioteca padrão.

Uso:  python embutir.py deck.html [--limite-mb 15]
OLI Growth · licença MIT
"""
import argparse
import base64
import mimetypes
import pathlib
import re
import sys

TIPOS_EXTRA = {".woff2": "font/woff2", ".woff": "font/woff", ".otf": "font/otf", ".ttf": "font/ttf",
               ".svg": "image/svg+xml", ".webp": "image/webp", ".mp4": "video/mp4", ".webm": "video/webm"}
PADRAO_CSS = re.compile(r"""url\(\s*(['"]?)([^'")]+)\1\s*\)""")
PADRAO_ATR = re.compile(r"""\b(src|poster|href)=(["'])([^"']+)\2""")


def local(ref: str) -> bool:
    return not re.match(r"^(https?:|data:|#|mailto:|javascript:)", ref.strip(), re.I)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--limite-mb", type=float, default=15.0, help="acima disso o arquivo fica de fora (deixe ao lado do HTML)")
    a = ap.parse_args()

    origem = pathlib.Path(a.html).resolve()
    if not origem.is_file():
        print(f"erro: arquivo não encontrado: {a.html}", file=sys.stderr)
        return 2
    base = origem.parent
    texto = origem.read_text(encoding="utf-8")
    embutidos, avisos, faltas = [], [], []

    def para_data_uri(ref: str):
        caminho = (base / ref.split("?")[0].split("#")[0]).resolve()
        if base not in caminho.parents and caminho != base:
            faltas.append(f"fora da pasta do deck, ignorado: {ref}")
            return None
        if not caminho.is_file():
            faltas.append(f"não encontrado: {ref}")
            return None
        mb = caminho.stat().st_size / 1_048_576
        if mb > a.limite_mb:
            avisos.append(f"{ref} tem {mb:.1f} MB: deixado como arquivo; leve a pasta junto")
            return None
        tipo = TIPOS_EXTRA.get(caminho.suffix.lower()) or mimetypes.guess_type(caminho.name)[0] or "application/octet-stream"
        embutidos.append(f"{ref} ({mb:.2f} MB)")
        return f"data:{tipo};base64," + base64.b64encode(caminho.read_bytes()).decode("ascii")

    def troca_css(m):
        ref = m.group(2)
        uri = para_data_uri(ref) if local(ref) else None
        return f'url("{uri}")' if uri else m.group(0)

    def troca_atr(m):
        nome, aspas, ref = m.groups()
        if nome == "href" and not re.search(r"\.(css|woff2?|ttf|otf)$", ref, re.I):
            return m.group(0)  # links de navegação ficam como estão
        uri = para_data_uri(ref) if local(ref) else None
        return f"{nome}={aspas}{uri}{aspas}" if uri else m.group(0)

    saida_txt = PADRAO_ATR.sub(troca_atr, PADRAO_CSS.sub(troca_css, texto))
    destino = origem.with_name(origem.stem + "-offline.html")
    destino.write_text(saida_txt, encoding="utf-8")

    print(f"gravado: {destino.name} ({destino.stat().st_size / 1_048_576:.2f} MB)")
    for e in embutidos:
        print("  embutido:", e)
    for v in avisos:
        print("  AVISO:", v)
    for v in faltas:
        print("  FALTA:", v)
    print("Teste final: abra o arquivo com a internet desligada, a partir de outra pasta.")
    if faltas:
        print(f"FALHOU: {len(faltas)} arquivo(s) referenciado(s) não entraram; o deck offline vai abrir sem eles.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
