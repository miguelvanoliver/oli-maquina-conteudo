"""Motion QA: mede movimento no vídeo RENDERIZADO e acusa trechos congelados. Licença MIT.
Quadro parado bem feito passa em checagem de stills; só medir movimento pega filme congelado.
Determinístico, local, custo zero (ffmpeg + numpy).

Uso: python motion_qa.py <video.mp4> [--fps 10] [--limiar 0.8] [--min 1.5] [--pausas 92.7-97.6,10-11]
- movimento = diferença média absoluta entre quadros vizinhos (0–255), em cinza 270x480;
- congelado = trecho com movimento < limiar por >= --min segundos;
- --pausas = trechos onde a pausa é intencional (cartão final, hold): aparecem no relatório, mas não reprovam.
Sai 0 se não há congelamento fora das pausas; 1 se há (falha nunca passa calada)."""
import argparse, subprocess, sys
import numpy as np

W, H = 270, 480
try:
    sys.stdout.reconfigure(encoding="utf-8")   # console do Windows é cp1252; python -I ignora PYTHONIOENCODING
except Exception:
    pass


def quadros(video, fps):
    cmd = ["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={fps},scale={W}:{H},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--fps", type=float, default=10)
    ap.add_argument("--limiar", type=float, default=0.8); ap.add_argument("--min", type=float, default=1.5)
    ap.add_argument("--pausas", default="")
    a = ap.parse_args()
    q = quadros(a.video, a.fps)
    mov = np.abs(np.diff(q, axis=0)).mean(axis=(1, 2))          # mov[i] = entre quadro i e i+1
    t = (np.arange(len(mov)) + 1) / a.fps
    pausas = [tuple(map(float, p.split("-"))) for p in a.pausas.split(",") if p]
    parado = mov < a.limiar
    trechos, i = [], 0
    while i < len(parado):
        if parado[i]:
            j = i
            while j + 1 < len(parado) and parado[j + 1]:
                j += 1
            ini, fim = i / a.fps, (j + 1) / a.fps
            if fim - ini >= a.min:
                ok = any(p0 - 0.2 <= ini and fim <= p1 + 0.2 for p0, p1 in pausas)
                trechos.append((ini, fim, ok))
            i = j + 1
        else:
            i += 1
    dur = len(q) / a.fps
    print(f"{a.video}\n  {len(q)} quadros a {a.fps:g} fps ({dur:.1f} s) · movimento médio {mov.mean():.2f} · mediana {np.median(mov):.2f}")
    # gráfico de 1 linha por segundo: média do movimento naquele segundo
    seg = [mov[int(s * a.fps):int((s + 1) * a.fps)].mean() for s in range(int(dur)) if len(mov[int(s * a.fps):int((s + 1) * a.fps)])]
    barras = " ▁▂▃▄▅▆▇█"
    m = max(seg) or 1
    print("  por segundo: " + "".join(barras[min(8, int(8 * v / m + 0.5))] if v >= a.limiar else "·" for v in seg))
    ruins = [x for x in trechos if not x[2]]
    for ini, fim, ok in trechos:
        print(f"  {'pausa ok ' if ok else 'CONGELADO'} {ini:6.1f}–{fim:6.1f} s ({fim - ini:.1f} s)")
    print(f"  resultado: {'REPROVA' if ruins else 'APROVA'} ({len(ruins)} trecho(s) congelado(s) fora das pausas)")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
