"""Baixa vídeo de referência (YouTube, TikTok, Instagram, Pinterest, X, Facebook, LinkedIn, Vimeo…) com ficha de crédito.
Local e grátis: usa o yt-dlp (o mesmo motor que os apps de download usam por baixo). Só conteúdo PÚBLICO.
Uso: python baixar.py <url> [url...] [--saida PASTA] [--trecho 0-15] [--so-info] [--cookies-chrome]
  --saida           pasta de destino (padrão: variável REFERENCIAS_DIR ou ~/Videos/Referencias)
  --trecho          baixa só um pedaço (segundos, ex. 0-15)
  --so-info         não baixa: só mostra/grava a ficha (teste rápido)
  --cookies-chrome  usa a sessão do seu Chrome (SÓ quando você decidir, para post que exige login e que você pode ver)
Saída: <saida>/<AAAA-MM-DD>_<rede>_<id>/video.mp4 + ficha.json
Fim: "N/M ok" (count-check: link que falhou aparece, nunca some calado)."""
import argparse, datetime, json, os, shutil, subprocess, sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # console cp1252 do Windows quebra em "→" e acentos
except Exception:
    pass

PADRAO = Path(os.environ.get("REFERENCIAS_DIR") or (Path.home() / "Videos" / "Referencias"))


def ytdlp():
    c = shutil.which("yt-dlp")
    if c:
        return [c]
    return [sys.executable, "-m", "yt_dlp"]


def rodar(args):
    return subprocess.run(ytdlp() + args, capture_output=True, text=True, encoding="utf-8", errors="replace")


def ficha_de(info, url):
    def data(d):
        return f"{d[:4]}-{d[4:6]}-{d[6:]}" if d and len(d) == 8 else None
    return {
        "url": url,
        "url_canonica": info.get("webpage_url"),
        "rede": (info.get("extractor_key") or info.get("extractor") or "?").lower(),
        "id": info.get("id"),
        "titulo": info.get("title"),
        "autor": info.get("uploader") or info.get("channel") or info.get("creator"),
        "perfil": info.get("uploader_url") or info.get("channel_url"),
        "publicado_em": data(info.get("upload_date")),
        "duracao_s": info.get("duration"),
        "resolucao": f'{info.get("width")}x{info.get("height")}' if info.get("width") else None,
        "fps": info.get("fps"),
        "licenca": info.get("license"),
        "baixado_em": datetime.date.today().isoformat(),
        "uso": "referência de estudo interno. NÃO repostar, NÃO usar trecho em entrega sem licença. "
               "Copiar atributos (ritmo, câmera, diagramação), nunca marca, telas ou texto.",
    }


def baixar(url, saida, trecho=None, so_info=False, cookies=False):
    extra = ["--cookies-from-browser", "chrome"] if cookies else []
    r = rodar(["-J", "--no-warnings", "--no-playlist", *extra, url])
    if r.returncode != 0:
        msg = (r.stderr or "").strip().splitlines()[-1:] or ["?"]
        dica = ""
        low = msg[0].lower()
        if "login" in low or "sign in" in low or "private" in low or "cookies" in low:
            dica = " → o post pede login ou é privado. Use o link público (ou decida usar --cookies-chrome)."
        elif "impersonat" in low:
            dica = " → instale curl_cffi no Python do yt-dlp e repita."
        print(f"FALHOU {url}: {msg[0]}{dica}")
        return None
    info = json.loads(r.stdout)
    if info.get("_type") == "playlist" and info.get("entries"):
        info = info["entries"][0]   # carrossel/coleção: pega o 1º vídeo
    f = ficha_de(info, url)
    pasta = Path(saida) / f'{f["baixado_em"]}_{f["rede"]}_{f["id"]}'
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "ficha.json").write_text(json.dumps(f, ensure_ascii=False, indent=1), encoding="utf-8")
    if so_info:
        print(f"INFO {f['rede']} · {f['autor']} · {f['duracao_s']}s · {f['resolucao']} → {pasta}")
        return pasta
    args = ["-f", "bv*+ba/b", "--merge-output-format", "mp4", "--no-playlist", "--no-warnings",
            "-o", str(pasta / "video.%(ext)s"), *extra]
    if trecho:
        args += ["--download-sections", f"*{trecho}", "--force-keyframes-at-cuts"]
    r = rodar(args + [url])
    vids = list(pasta.glob("video.*"))
    if r.returncode != 0 or not vids:
        print(f"FALHOU download {url}: {(r.stderr or '').strip().splitlines()[-1:]}")
        return None
    print(f"OK {f['rede']} · {f['autor']} · {vids[0].name} ({vids[0].stat().st_size / 1e6:.1f} MB) → {pasta}")
    return pasta


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Baixa vídeo público de referência com ficha de crédito.")
    ap.add_argument("urls", nargs="+", help="um ou mais links públicos")
    ap.add_argument("--saida", default=str(PADRAO), help="pasta de destino (padrão: REFERENCIAS_DIR ou ~/Videos/Referencias)")
    ap.add_argument("--trecho", help="só um pedaço, em segundos: INICIO-FIM (ex.: 0-15)")
    ap.add_argument("--so-info", action="store_true",
                    help="só a ficha, sem baixar o vídeo (ainda consulta a página na rede e cria a pasta)")
    ap.add_argument("--cookies-chrome", action="store_true",
                    help="usa os cookies do seu Chrome; só para post que você pode ver logado, e só se decidir usar")
    a = ap.parse_args()
    ok = [baixar(u, a.saida, a.trecho, a.so_info, a.cookies_chrome) for u in a.urls]
    n_ok = sum(1 for x in ok if x)
    print(f"{n_ok}/{len(ok)} ok")   # count-check: falha nunca passa calada
    sys.exit(0 if n_ok == len(ok) else 1)
