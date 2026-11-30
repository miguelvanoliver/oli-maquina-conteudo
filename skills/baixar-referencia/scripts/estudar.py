"""Kit de estudo quadro a quadro de um vídeo de referência.
Gera, ao lado do vídeo: folhas de contato (4 quadros/s), cortes detectados, quadros-chave em resolução alta,
tiras de movimento nas transições e um ESTUDO.md com a tabela pronta para preencher.
Uso: python estudar.py <video.mp4 | pasta da referência> [--limiar 0.2]"""
import argparse, json, subprocess, sys
from pathlib import Path


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def dur(v):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                                capture_output=True, text=True).stdout.strip() or 0)


def cortes(v, limiar):
    r = subprocess.run(["ffmpeg", "-i", str(v), "-vf", f"select='gt(scene,{limiar})',metadata=print", "-an", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    ts = []
    for linha in r.stderr.splitlines():
        if "pts_time:" in linha:
            try: ts.append(round(float(linha.split("pts_time:")[1].split()[0]), 2))
            except ValueError: pass
    return ts


def main(alvo, limiar=0.2):
    alvo = Path(alvo)
    v = alvo if alvo.is_file() else next(alvo.glob("video.*"))
    pasta = v.parent / "estudo"; pasta.mkdir(exist_ok=True)
    d = dur(v)
    # folhas de contato: 30 quadros por folha (10×3), 4 por segundo → cada folha = 7,5 s
    ff("-i", v, "-vf", "fps=4,scale=200:-1,tile=10x3", pasta / "folha_%02d.jpg")
    cs = cortes(v, limiar)
    # quadros-chave: meio de cada plano (entre cortes) em resolução alta
    marcas = [0] + cs + [d]
    meios = [round((marcas[i] + marcas[i + 1]) / 2, 2) for i in range(len(marcas) - 1) if marcas[i + 1] - marcas[i] > .3]
    for i, t in enumerate(meios[:40]):
        ff("-ss", t, "-i", v, "-frames:v", 1, pasta / f"chave_{i + 1:02d}.png")
    # tiras de movimento: 0,6 s ao redor de cada corte, 9 quadros
    for i, c in enumerate(cs[:15]):
        ff("-ss", max(0, c - .3), "-t", .6, "-i", v, "-vf", "fps=15,scale=180:-1,tile=9x1", "-frames:v", 1, pasta / f"mov_{i + 1:02d}.jpg")
    linhas = "\n".join(f"| {i + 1:02d} | {marcas[i]:.2f}–{marcas[i + 1]:.2f} | | | | |" for i in range(len(marcas) - 1))
    ficha = v.parent / "ficha.json"
    f = json.loads(ficha.read_text(encoding="utf-8")) if ficha.exists() else {}
    (pasta / "ESTUDO.md").write_text(f"""# Estudo quadro a quadro: {f.get('titulo') or v.name}
**Fonte:** {f.get('autor', '?')} · {f.get('rede', '?')} · {f.get('url_canonica') or f.get('url', '')} · publicado {f.get('publicado_em', '?')}
**Duração:** {d:.1f} s · **cortes detectados (limiar {limiar}):** {', '.join(f'{c:.2f}' for c in cs) or 'nenhum'}
Uso: referência de estudo. Copiar atributos, nunca marca, telas ou texto.

Arquivos: `folha_*.jpg` (4 quadros/s; cada folha 7,5 s, linha = 2,5 s) · `chave_*.png` (meio de cada plano) · `mov_*.jpg` (0,6 s em volta de cada corte).

## Planos
| # | Tempo (s) | Câmera | Diagramação / réguas | Tipografia | Transição de saída |
|---|---|---|---|---|---|
{linhas}

## O que levar (atributo → versão da sua marca)
| Atributo | Versão da sua marca |
|---|---|
""", encoding="utf-8")
    print(f"OK estudo em {pasta} | {d:.1f}s | {len(cs)} cortes | {len(meios[:40])} quadros-chave")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("alvo"); ap.add_argument("--limiar", type=float, default=0.2)
    a = ap.parse_args(); main(a.alvo, a.limiar)
