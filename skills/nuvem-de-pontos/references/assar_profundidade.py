"""assar_profundidade.py v0.1 — foto(s) → X-prof.webp ao lado (claro = perto). Local e grátis.

Modelo: Depth Anything V2 SMALL (onnx-community/depth-anything-v2-small, Apache-2.0 — ok para cliente).
Nunca usar Base/Large/Giant em cliente: são CC-BY-NC.

Uso:
  python -I assar_profundidade.py foto.jpg [outra.jpg | pasta/] [--modelo caminho.onnx] [--forca]
  python -I assar_profundidade.py --baixar        # baixa o modelo 1x (99 MB) para ~/.cache/nuvem-modelos/
Saída: para cada foto X.jpg grava X-prof.webp (mesmo tamanho da foto, tons de cinza, sem perda).
Count-check no fim: fotos pedidas = mapas gravados; sai 1 se faltar algum.
"""
import sys
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

URL = "https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx"
MODELO = Path.home() / ".cache" / "nuvem-modelos" / "depth-anything-v2-small" / "model.onnx"
TAMANHO_ESPERADO = 99_000_000            # ~99,1 MB (tamanho publicado no Hugging Face)
LADO = 518                               # resolução de trabalho do modelo (múltiplo de 14)
MEDIA, DESVIO = np.array([.485, .456, .406]), np.array([.229, .224, .225])
EXT = {".jpg", ".jpeg", ".png", ".webp"}


def baixar():
    MODELO.parent.mkdir(parents=True, exist_ok=True)
    tmp = MODELO.with_suffix(".parcial")
    print(f"baixando {URL}\n  → {MODELO}")
    urllib.request.urlretrieve(URL, tmp)
    n = tmp.stat().st_size
    if n < TAMANHO_ESPERADO * .95:
        tmp.unlink()
        sys.exit(f"download incompleto ({n/1e6:.1f} MB); nada foi gravado")
    tmp.replace(MODELO)
    print(f"ok: {n/1e6:.1f} MB")


def caixa(a, r):                         # média em janela (2r+1)² via imagem integral
    s = np.pad(a, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    h, w = a.shape
    y0 = np.clip(np.arange(h) - r, 0, h); y1 = np.clip(np.arange(h) + r + 1, 0, h)
    x0 = np.clip(np.arange(w) - r, 0, w); x1 = np.clip(np.arange(w) + r + 1, 0, w)
    tot = s[y1][:, x1] - s[y0][:, x1] - s[y1][:, x0] + s[y0][:, x0]
    return tot / ((y1 - y0)[:, None] * (x1 - x0)[None, :])


def filtro_guiado(guia, p, r=8, eps=1e-3):   # bordas da profundidade passam a seguir as bordas da foto
    mI, mp = caixa(guia, r), caixa(p, r)
    a = (caixa(guia * p, r) - mI * mp) / (caixa(guia * guia, r) - mI * mI + eps)
    b = mp - a * mI
    return caixa(a, r) * guia + caixa(b, r)


def assar(sess, foto: Path, forca: bool) -> bool:
    saida = foto.with_name(foto.stem + "-prof.webp")
    if saida.exists() and not forca:
        print(f"  já existe: {saida.name}")
        return True
    img = Image.open(foto).convert("RGB")
    W, H = img.size
    esc = LADO / min(W, H)
    w14, h14 = max(14, round(W * esc / 14) * 14), max(14, round(H * esc / 14) * 14)
    x = (np.asarray(img.resize((w14, h14), Image.BICUBIC), dtype=np.float32) / 255 - MEDIA) / DESVIO
    x = x.transpose(2, 0, 1)[None].astype(np.float32)
    d = sess.run(None, {sess.get_inputs()[0].name: x})[0].squeeze().astype(np.float64)
    lo, hi = np.percentile(d, 1), np.percentile(d, 99)            # o modelo dá "disparidade": maior = mais perto
    d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1)
    d = np.asarray(Image.fromarray((d * 65535).astype(np.uint16)).resize((W, H), Image.BICUBIC), dtype=np.float64) / 65535
    lum = np.asarray(img.convert("L"), dtype=np.float64) / 255
    d = np.clip(filtro_guiado(lum, d, r=max(4, min(W, H) // 120)), 0, 1)
    Image.fromarray((d * 255 + .5).astype(np.uint8), "L").save(saida, "WEBP", lossless=True)
    print(f"  ok: {saida.name} ({W}×{H})")
    return True


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")   # console do Windows (cp1252) quebra em "→" e acentos
    except Exception:
        pass
    args = sys.argv[1:]
    if "--baixar" in args:
        return baixar()
    forca = "--forca" in args
    modelo = Path(args[args.index("--modelo") + 1]) if "--modelo" in args else MODELO
    alvos = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] != "--modelo")]
    if not alvos:
        sys.exit(__doc__)
    if not modelo.exists():
        sys.exit(f"modelo não encontrado em {modelo}\nRode 1x: python -I assar_profundidade.py --baixar (99 MB, grátis)")
    fotos = []
    for a in map(Path, alvos):
        fotos += sorted(p for p in a.iterdir() if p.suffix.lower() in EXT and not p.stem.endswith("-prof")) if a.is_dir() else [a]
    import onnxruntime as ort
    sess = ort.InferenceSession(str(modelo), providers=["CPUExecutionProvider"])
    feitos = sum(1 for f in fotos if assar(sess, f, forca))
    print(f"count-check: {feitos}/{len(fotos)} mapas")
    return 0 if feitos == len(fotos) else 1


if __name__ == "__main__":
    sys.exit(main())
