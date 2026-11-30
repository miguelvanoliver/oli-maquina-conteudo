"""Motion QA: mede movimento no vídeo RENDERIZADO e acusa trechos congelados. Licença MIT.
Quadro parado bem feito passa em checagem de stills; só medir movimento pega filme congelado.
Determinístico, local, custo zero (ffmpeg + numpy).

Uso:
  python motion_qa.py <video.mp4> [--fps 10] [--limiar 0.6] [--min 1.5] [--pausas 92.7-97.6,10-11]
  python motion_qa.py --controle        # prova que o medidor pega o que diz pegar

Como mede (tipos medidos):
- CONGELADO: em cada janela de --min segundos, compara a imagem reduzida a 27x48 (média de 3 quadros,
  o que apaga grão e ruído) com o início da janela e guarda a maior diferença (0-255). Abaixo de
  --limiar, a janela está parada. Isso pega quadro parado puro e quadro parado com grão/ruído animado
  por cima, e aceita câmera lenta (push-in 1,00 -> 1,04), que muda pouco por quadro mas acumula.
- --pausas = trechos onde a pausa é intencional (cartão final, hold): aparecem, mas não reprovam.
Não mede: animação minúscula num canto (um ícone girando conta como parado), corte errado, cor, áudio.

Sai 0 se não há congelamento fora das pausas; 1 se há; 2 se não deu para medir."""
import argparse
import os
import subprocess
import sys
import tempfile

try:
    sys.stdout.reconfigure(encoding="utf-8")   # console do Windows é cp1252; python -I ignora PYTHONIOENCODING
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

try:
    import numpy as np
except ImportError:
    sys.exit("erro: falta numpy. Rode: python -m pip install numpy")

W, H = 270, 480      # para o gráfico por segundo
WP, HP = 27, 48      # para a deriva estrutural (apaga grão)
TIPOS = "quadro parado; quadro parado com grão/ruído animado"


def falha(msg):
    print("erro: " + msg, file=sys.stderr)
    sys.exit(2)


def quadros(video, fps, w, h):
    cmd = ["ffmpeg", "-v", "error", "-i", video, "-vf",
           f"fps={fps},scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"]
    try:
        r = subprocess.run(cmd, capture_output=True)
    except FileNotFoundError:
        falha("ffmpeg não está no PATH")
    if r.returncode != 0:
        falha("ffmpeg não conseguiu ler o vídeo: " + r.stderr.decode("utf-8", "replace").strip()[-300:])
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, h, w).astype(np.float32)


def medir(video, fps=10.0, limiar=0.6, minimo=1.5, pausas_txt="", silencioso=False):
    """Devolve (n_congelados_fora_das_pausas, linhas_do_relatorio)."""
    if not os.path.isfile(video):
        falha(f"arquivo não encontrado: {video}")
    try:
        pausas = [tuple(map(float, p.split("-"))) for p in pausas_txt.split(",") if p.strip()]
    except ValueError:
        falha("--pausas no formato INICIO-FIM,INICIO-FIM (ex.: 10-11.5,92-97.6)")
    g = quadros(video, fps, W, H)
    s = quadros(video, fps, WP, HP)
    dur = len(g) / fps
    n = int(round(minimo * fps))
    if len(s) <= n:
        falha(f"vídeo curto demais para medir ({dur:.1f} s); precisa de mais que --min {minimo:g} s")

    m = np.stack([s[max(0, i - 1):i + 2].mean(axis=0) for i in range(len(s))])  # média de 3 quadros
    parado = np.zeros(len(m), bool)
    for i in range(len(m) - n):
        deriva = np.abs(m[i + 1:i + n + 1] - m[i]).mean(axis=(1, 2)).max()
        if deriva < limiar:
            parado[i:i + n + 1] = True

    trechos, i = [], 0
    while i < len(parado):
        if parado[i]:
            j = i
            while j + 1 < len(parado) and parado[j + 1]:
                j += 1
            ini, fim = i / fps, (j + 1) / fps
            ok = any(p0 - 0.2 <= ini and fim <= p1 + 0.2 for p0, p1 in pausas)
            trechos.append((ini, fim, ok))
            i = j + 1
        else:
            i += 1

    mov = np.abs(np.diff(g, axis=0)).mean(axis=(1, 2))
    linhas = [f"{video}",
              f"  {len(g)} quadros a {fps:g} fps ({dur:.1f} s) · movimento médio entre quadros {mov.mean():.2f}"]
    seg = []
    for k in range(int(dur)):
        a, b = int(k * fps), int((k + 1) * fps)
        if b <= len(parado):
            seg.append(None if parado[a:b].all() else float(mov[a:max(a + 1, b - 1)].mean()))
    validos = [v for v in seg if v is not None]
    if validos:
        topo = max(validos) or 1
        barras = " ▁▂▃▄▅▆▇█"
        linhas.append("  por segundo: " + "".join(
            "·" if v is None else barras[max(1, min(8, int(8 * v / topo + 0.5)))] for v in seg)
            + "   (· = parado)")
    ruins = [x for x in trechos if not x[2]]
    for ini, fim, ok in trechos:
        linhas.append(f"  {'pausa ok ' if ok else 'CONGELADO'} {ini:6.1f}–{fim:6.1f} s ({fim - ini:.1f} s)")
    if ruins:
        linhas.append(f"  resultado: REPROVA ({len(ruins)} trecho(s) congelado(s) fora das pausas)")
    else:
        linhas.append(f"  resultado: APROVA · 0 problemas DOS TIPOS MEDIDOS: {TIPOS}")
    if not silencioso:
        print("\n".join(linhas))
    return len(ruins), linhas


def gerar(destino, filtro, dur):
    cmd = ["ffmpeg", "-v", "error", "-y", "-filter_complex", filtro, "-t", str(dur),
           "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "20", destino]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        falha("não consegui gerar o vídeo de controle: " + r.stderr.decode("utf-8", "replace")[-300:])


def controle():
    """Planta cada tipo de defeito que o medidor diz pegar e confere o veredito."""
    base = "testsrc2=s=540x960:r=30"
    casos = [
        # nome, filtro, duração, deve reprovar?
        ("movimento contínuo", f"{base}:d=6", 6, False),
        ("push-in lento 1,00→1,04 (câmera lenta)",
         f"{base}:d=0.04,loop=loop=-1:size=1,zoompan=z='1+0.04*on/180':d=1:s=540x960:fps=30"
         ":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'", 6, False),
        ("3 s de quadro parado no meio",
         f"{base}:d=1.5[a];{base}:d=0.04,loop=loop=89:size=1[b];{base}:d=1.5[c];[a][b][c]concat=n=3", 6, True),
        ("quadro parado com grão animado por cima",
         f"{base}:d=0.04,loop=loop=-1:size=1,noise=alls=30:allf=t+u", 6, True),
    ]
    tmp = tempfile.mkdtemp(prefix="motion_qa_controle_")
    erros = 0
    for k, (nome, filtro, dur, deve_reprovar) in enumerate(casos):
        arq = os.path.join(tmp, f"caso{k}.mp4")
        gerar(arq, filtro, dur)
        ruins, _ = medir(arq, silencioso=True)
        obtido = ruins > 0
        certo = obtido == deve_reprovar
        erros += not certo
        print(f"  [{'ok' if certo else 'FALHOU'}] {nome}: esperado {'REPROVA' if deve_reprovar else 'APROVA'}, "
              f"obtido {'REPROVA' if obtido else 'APROVA'}")
        os.remove(arq)
    # vídeo curto: tem de dar mensagem, não traceback
    arq = os.path.join(tmp, "curto.mp4")
    gerar(arq, f"{base}:d=0.5", 0.5)
    r = subprocess.run([sys.executable, os.path.abspath(__file__), arq], capture_output=True)
    certo = r.returncode == 2 and b"Traceback" not in r.stderr
    erros += not certo
    print(f"  [{'ok' if certo else 'FALHOU'}] vídeo de 0,5 s: esperado mensagem e saída 2, obtido saída {r.returncode}")
    os.remove(arq)
    os.rmdir(tmp)
    if erros:
        print(f"controle: FALHOU ({erros} caso(s)); não confie no medidor até corrigir.")
        sys.exit(1)
    print(f"controle: ok · o medidor acusa {TIPOS} e aceita câmera lenta.")


def main():
    ap = argparse.ArgumentParser(description="Acusa trechos congelados num vídeo renderizado.")
    ap.add_argument("video", nargs="?", help="vídeo a medir")
    ap.add_argument("--fps", type=float, default=10, help="quadros por segundo da amostra (padrão 10)")
    ap.add_argument("--limiar", type=float, default=0.6,
                    help="deriva mínima (0-255) numa janela para contar como movimento (padrão 0.6)")
    ap.add_argument("--min", type=float, default=1.5, help="duração mínima de um trecho parado, em s (padrão 1.5)")
    ap.add_argument("--pausas", default="", help="pausas intencionais, ex.: 10-11.5,92-97.6")
    ap.add_argument("--controle", action="store_true", help="roda os casos plantados e confere o medidor")
    a = ap.parse_args()
    if a.controle:
        controle()
        return
    if not a.video:
        ap.error("informe o vídeo ou use --controle")
    ruins, _ = medir(a.video, a.fps, a.limiar, a.min, a.pausas)
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
