---
name: transcrever-video
description: "Extrai a transcrição de um vídeo público de rede social (TikTok, Instagram Reels, YouTube, X/Twitter, Facebook) a partir do link, de forma local e grátis: primeiro tenta a legenda que a plataforma já tem; se não houver, baixa só o áudio e transcreve com Whisper local. Use quando pedirem para transcrever um vídeo, pegar a fala ou a legenda de um reel, saber o que alguém diz num link ou resumir um vídeo a partir da URL."
license: MIT
---

# Transcrever vídeo de rede social

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Extrai a fala de um vídeo a partir do **link**. Tudo local e grátis (yt-dlp + ffmpeg; Whisper só se não houver
legenda). Nenhuma API paga.

Divisão de trabalho: baixar e converter é tarefa de script (resultado previsível, sem IA). O modelo de linguagem só
entra depois, se pedirem resumo, ganchos ou análise.

## Ferramentas
- `yt-dlp`: resolve o link e baixa legenda ou áudio (TikTok, Instagram, YouTube, X, Facebook e centenas de outros).
- `ffmpeg`: extrai e converte áudio.
- `scripts/vtt2txt.py`: VTT/SRT → texto corrido (tira tempos, tags e linhas repetidas).
- `scripts/whisper_local.py` + `faster-whisper`: só no plano B (instalar sob demanda, ver abaixo).

Instalação (uma vez): `python -m pip install -U yt-dlp` e ffmpeg pelo gerenciador do seu sistema
(`winget install ffmpeg`, `brew install ffmpeg`, `apt install ffmpeg`).

## Fluxo (sempre nesta ordem: o 1º é o mais rápido)

### 1) Legenda que já existe (preferido)
Os comandos abaixo são **bash** (macOS, Linux ou Git Bash no Windows). Onde o PowerShell é diferente, a versão dele
vem logo depois.

Muitos vídeos já têm legenda automática. Confira primeiro quais idiomas existem:
```bash
yt-dlp --list-subs --skip-download "<URL>"
```
Baixe **um idioma por vez**, com nome de arquivo fixo, e converta passando o arquivo exato:
```bash
cd "<PASTA TEMPORÁRIA>"      # nunca dentro da pasta de notas ou do repositório
yt-dlp --write-subs --write-auto-subs --sub-langs "pt.*" --skip-download \
  --sub-format vtt -o "video.%(ext)s" "<URL>"
ls video.*.vtt                # veja o nome que veio (ex.: video.pt.vtt ou video.pt-BR.vtt)
python "<PASTA DA SKILL>/scripts/vtt2txt.py" "video.pt.vtt" transcricao.txt
```
No PowerShell, troque a `\` do fim da linha por `` ` `` (ou escreva o comando numa linha só) e use `dir video.*.vtt`.

- Se não vier nenhum `.vtt` em português, repita com `--sub-langs "en.*"` (ou o idioma que o `--list-subs` mostrou).
- Se vierem dois arquivos (ex.: `video.pt.vtt` e `video.pt-BR.vtt`), escolha um e passe **só ele**. Nunca use
  `video.*.vtt` no comando do script: com dois arquivos o curinga vira três argumentos. O `vtt2txt.py` recusa mais de
  uma entrada e recusa saída `.vtt`/`.srt`, para não gravar por cima de uma legenda.
- `--write-auto-subs` também traz a legenda gerada pela própria plataforma (o YouTube quase sempre tem).

O script tira cabeçalho, blocos `STYLE`/`REGION`/`NOTE`, ids de fala, tempos, tags, repetições da legenda "rolante" e
entidades HTML (`&amp;` vira `&`). Quando a legenda marca quem fala (`<v Ana>`), o nome sai como `Ana:`.

### 2) Plano B: só o áudio + Whisper local (quando não há legenda)
```bash
yt-dlp -f "bestaudio" -x --audio-format mp3 -o "audio.%(ext)s" "<URL>"
python -m pip install -q faster-whisper        # uma vez
python "<PASTA DA SKILL>/scripts/whisper_local.py" audio.mp3 transcricao.txt
```
O modelo `small` (~500 MB) é baixado no primeiro uso e roda na CPU. Em PC fraco: `--modelo base`; para mais
precisão: `--modelo medium`. Para fixar o idioma: `--idioma pt`. Os mesmos comandos rodam no PowerShell.

### 3) Limpeza
Apague só os arquivos desta transcrição, pelo nome (sem curinga):
```bash
rm -f "video.pt.vtt" "audio.mp3"
```
No PowerShell: `Remove-Item "video.pt.vtt", "audio.mp3" -ErrorAction SilentlyContinue`.

## Regras
- **Trabalhe numa pasta temporária.** Vídeo e áudio não vão para a pasta de notas nem para o repositório. Apague os
  temporários no fim.
- **Windows e acentos:** o console pode mostrar acentos quebrados (cp1252), mas o arquivo sai em UTF-8 correto.
  Abra o `.txt` para conferir; não confie no que aparece no terminal. Se quiser o console certo:
  `PYTHONIOENCODING=utf-8` no bash, `$env:PYTHONIOENCODING = "utf-8"` no PowerShell.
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
☐ Tentei a legenda antes do Whisper? ☐ Passei um arquivo de legenda só, pelo nome? ☐ Abri o `.txt` e confirmei os acentos? ☐ Apaguei os temporários?
☐ Se resumi, citei autor, link e data?
