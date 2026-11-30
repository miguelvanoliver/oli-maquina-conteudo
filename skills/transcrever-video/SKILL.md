---
name: transcrever-video
description: "Extrai a transcrição de um vídeo público de rede social (TikTok, Instagram Reels, YouTube, X/Twitter, Facebook) a partir do link, de forma local e grátis: primeiro tenta a legenda que a plataforma já tem; se não houver, baixa só o áudio e transcreve com Whisper local. Use quando pedirem para transcrever um vídeo, pegar a fala ou a legenda de um reel, saber o que alguém diz num link ou resumir um vídeo a partir da URL."
license: MIT
---

# Transcrever vídeo de rede social

Extrai a fala de um vídeo a partir do **link**. Tudo local e grátis (yt-dlp + ffmpeg; Whisper só se não houver
legenda). Nenhuma API paga.

Divisão de trabalho: baixar e converter é tarefa de script (resultado previsível, sem IA). O modelo de linguagem só
entra depois, se pedirem resumo, ganchos ou análise.

## Ferramentas
- `yt-dlp`: resolve o link e baixa legenda ou áudio (TikTok, Instagram, YouTube, X, Facebook e centenas de outros).
- `ffmpeg`: extrai e converte áudio.
- `scripts/vtt2txt.py`: VTT/SRT → texto corrido (tira tempos, tags e linhas repetidas).
- `faster-whisper`: só no plano B (instalar sob demanda, ver abaixo).

Instalação (uma vez): `python -m pip install -U yt-dlp` e ffmpeg pelo gerenciador do seu sistema
(`winget install ffmpeg`, `brew install ffmpeg`, `apt install ffmpeg`).

## Fluxo (sempre nesta ordem: o 1º é o mais rápido)

### 1) Legenda que já existe (preferido)
Muitos vídeos já têm legenda automática. Confira primeiro:
```bash
yt-dlp --list-subs --skip-download "<URL>"
```
Se aparecer algum idioma (ex.: `pt`, `por-PT`, `en`, ou `*-orig`/`auto`), baixe e converta:
```bash
cd "<PASTA TEMPORÁRIA>"      # nunca dentro da pasta de notas ou do repositório
yt-dlp --write-subs --write-auto-subs --sub-langs "pt,pt-BR,por-PT,en" --skip-download \
  --sub-format vtt -o "video.%(ext)s" "<URL>"
python "<PASTA DA SKILL>/scripts/vtt2txt.py" video.*.vtt transcricao.txt
```
`--write-auto-subs` também traz a legenda gerada pela própria plataforma (o YouTube quase sempre tem).

### 2) Plano B: só o áudio + Whisper local (quando não há legenda)
```bash
yt-dlp -f "bestaudio" -x --audio-format mp3 -o "audio.%(ext)s" "<URL>"
```
Transcrever (instalar o faster-whisper uma vez; o modelo `small` tem ~500 MB e roda na CPU):
```bash
python -m pip install -q faster-whisper
python - <<'PY'
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")  # 'base' em PC fraco; 'medium' para mais precisão
segs, info = m.transcribe("audio.mp3", language=None)          # None = detecta o idioma
txt = " ".join(s.text.strip() for s in segs)
open("transcricao.txt", "w", encoding="utf-8").write(txt); print(txt)
PY
```

## Regras
- **Trabalhe numa pasta temporária.** Vídeo e áudio não vão para a pasta de notas nem para o repositório. Apague os
  temporários no fim.
- **Windows e acentos:** o console pode mostrar acentos quebrados (cp1252), mas o arquivo sai em UTF-8 correto.
  Abra o `.txt` para conferir; não confie no que aparece no terminal. Se quiser o console certo:
  `PYTHONIOENCODING=utf-8`.
- **Link encurtado** (vt.tiktok.com, vm.tiktok.com, youtu.be): o yt-dlp resolve sozinho.
- **Aviso de "impersonation" do TikTok:** costuma ser só aviso. Se falhar de verdade, instale `curl_cffi`
  (`pip install curl_cffi`) no mesmo Python do yt-dlp e use `--impersonate chrome`.
- **"Sign in", "age-restricted" ou "private":** vídeo privado não dá. Peça o link público. Não contorne login.
- **Entregue a transcrição limpa** (texto corrido). Resumo, ganchos ou nota de referência só se pedirem, sempre com
  @autor + link + data como fonte.

## Usos comuns
- Estudar ganchos e estrutura de vídeos que performaram no seu nicho.
- Virar nota de referência na sua base de conhecimento, citando autor e link.
- Junto com `baixar-referencia`, para estudar o vídeo quadro a quadro com a fala ao lado.

## Gate antes de entregar
☐ Tentei a legenda antes do Whisper? ☐ Abri o `.txt` e confirmei os acentos? ☐ Apaguei os temporários?
☐ Se resumi, citei autor, link e data?
