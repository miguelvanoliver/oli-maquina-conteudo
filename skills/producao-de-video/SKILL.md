---
name: producao-de-video
description: "Pipeline técnico de produção de vídeo: reels e vídeos curtos (ffmpeg pronto para cortar, juntar voz, música, loudness, legenda, cor), vídeo narrado em motion (vendas, explicativo, manifesto), reel de dados contado com personagem e super-edição de gravação de tela com Remotion (zoom-câmera, chips, callouts, máscaras). Inclui contrato de cena para motion e um QA que reprova trecho congelado. Use quando for editar vídeo, renderizar reel, animar imagem, montar cortes, legendas, color grade, juntar áudio e vídeo, editar demo de tela/tutorial ou escrever prompt de movimento para Veo/Seedance."
license: MIT
---

# Produção de vídeo: pipeline técnico

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Comandos e templates prontos. Quase tudo é local e gratuito (ffmpeg, Remotion, HyperFrames/GSAP, Playwright, Whisper
local). Onde houver ferramenta paga (geração de vídeo IA, voz clonada, TTS de nuvem): **estime o custo e peça
aprovação antes**.

## Escolha a trilha primeiro

| A fonte ou o pedido é… | Use |
|---|---|
| Reels/UGC, vídeo gerado por IA, gravação de câmera (9:16) | **este SKILL.md** (ffmpeg, prompt de movimento, edição de cortes) |
| **Gravação de TELA** (tutorial, demo de ferramenta, 16:9) | **`screencast-remotion.md`** (zoom-câmera, chips, callouts, máscaras) |
| **Vídeo NARRADO em motion** (vendas, explicativo, manifesto) | **`motion-narrado.md`** (roteiro→voz→personagem→legenda cinética→mix) |
| **Reel de DADOS contado com personagens** | **`reel-dados-storytelling.md`** (do roteiro à entrega) |
| **Qualquer cena em motion: escrever o prompt e checar antes de entregar** | **`motion-contrato.md`** + `scripts/motion_qa.py` |

Não misture: screencast NÃO usa jump cut nem a grade de cor dos reels; usa câmera-respiro na régua da fala.

Skills irmãs: `video-ia-flow` (prompts de geração/edição com IA),
`baixar-referencia` (estudar referência quadro a quadro), `transcrever-video` (pegar a fala de um link).

## Specs de render (fixas)

```
9:16  1080×1920 @ 30fps   (Reels/TikTok/Shorts, padrão)
1:1   1080×1080           (feed)
4:5   1080×1350           (feed retrato)
16:9  1920×1080           (YouTube/LinkedIn)
H.264 libx264 CRF 18 preset medium yuv420p · AAC 192k · -14 LUFS, pico ≤ -1 dBTP
```

## ffmpeg: receitas prontas

Os comandos são **bash** (macOS, Linux ou Git Bash no Windows). No PowerShell: troque a `\` do fim da linha por
`` ` ``, `| tail`/`| grep` por `| Select-String`, e escreva caminhos com espaço entre aspas. Requer ffmpeg no PATH;
o `scripts/motion_qa.py` também precisa de `python -m pip install numpy`.

**Concat de cenas.** O `-c copy` só é seguro quando todas as peças saíram da MESMA ferramenta com os mesmos
parâmetros. Peças de celulares ou ferramentas diferentes (resolução, fps ou áudio diferentes) saem **corrompidas sem
erro** (quadros de outro tamanho no meio, contagem de quadros errada). Normalize cada peça antes:
```bash
# 1) normalizar cada peça (repita para cena-2, cena-3...)
ffmpeg -y -i cena-1.mp4 \
 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" \
 -r 30 -fps_mode cfr -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -bf 0 \
 -c:a aac -b:a 192k -ar 48000 -ac 2 n-1.mp4
# peça SEM áudio: acrescente uma faixa muda, senão o concat desalinha o som das outras
ffmpeg -y -i cena-3.mp4 -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -shortest \
 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" \
 -r 30 -fps_mode cfr -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -bf 0 \
 -c:a aac -b:a 192k -ar 48000 -ac 2 n-3.mp4
# 2) juntar (lista.txt: uma linha por peça →  file 'n-1.mp4')
ffmpeg -y -f concat -safe 0 -i lista.txt -c copy bruto.mp4
# 3) conferir: quadros contados ≈ duração × 30, e um tamanho só
ffprobe -v error -count_frames -select_streams v:0 \
 -show_entries stream=nb_read_frames,width,height,r_frame_rate -of csv=p=0 bruto.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 bruto.mp4
```
Para 16:9, troque `1080:1920` por `1920:1080` nos dois lugares do filtro. A barra preta do `pad` aparece quando a peça
tem outra proporção; se não quiser barra, recorte (`crop`) em vez de encaixar.

**Juntar vídeo + voz (a voz manda na duração):**
```bash
ffmpeg -y -i video.mp4 -i voz.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4
```

**Voz + música de fundo (música a 15%):**
```bash
ffmpeg -y -i video.mp4 -i voz.mp3 -i musica.mp3 \
 -filter_complex "[1:a]volume=1.0[v];[2:a]volume=0.15[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -shortest out.mp4
```

**Música abaixando sozinha quando há fala (ducking):**
```bash
ffmpeg -y -i voz.wav -i musica.mp3 -filter_complex \
 "[0:a]asplit=2[v1][v2];[1:a]volume=0.5[m];[m][v1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];[v2][md]amix=inputs=2:duration=first:normalize=0[a]" \
 -map "[a]" mix.wav
```

**Efeitos sonoros em instantes exatos (transição, pop, clique):**
```bash
# som de transição em 4,83 s e pop em 7,10 s, por cima da voz
ffmpeg -y -i voz.wav -i transicao.wav -i pop.wav -filter_complex \
 "[1:a]adelay=4830|4830,volume=0.6[a1];[2:a]adelay=7100|7100,volume=0.5[a2];[0:a][a1][a2]amix=inputs=3:duration=first:normalize=0[a]" \
 -map "[a]" mix.wav
```
Todo `amix` aqui usa `normalize=0`: sem ele, o ffmpeg divide o volume pelo número de entradas e a voz cai ~6 dB.

**Normalizar -14 LUFS (Instagram/TikTok):**
```bash
# -ar 48000 é obrigatório: sem ele o loudnorm entrega o áudio a 96 kHz
ffmpeg -y -i in.mp4 -af loudnorm=I=-14:LRA=11:TP=-1.5 -ar 48000 -c:v copy out.mp4
# medir depois (não confie numa passada só): mostra o LUFS integrado (I) e o pico
ffmpeg -nostats -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
```
No PowerShell, a última linha fica `... 2>&1 | Select-String -Pattern '^\s+(I|Peak):'`.

**Cortar silêncios (UGC gravado):**
```bash
ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.6 -f null - 2>&1 | grep silence
# → gerar os cortes com esses tempos e re-concatenar
```

**Legenda queimada (.srt do Whisper):**
```bash
ffmpeg -y -i in.mp4 -vf "subtitles=legendas.srt:force_style='FontName=[SUA FONTE],FontSize=15,Bold=1,PrimaryColour=&HFFFFFF&,Alignment=2,MarginV=60'" out.mp4
```
No 9:16, mantenha a legenda acima da interface do app (≥ 300 px do fundo). Caminho com `:` quebra o filtro
`subtitles`/`drawtext` no Windows: rode de dentro da pasta e use caminho relativo.

**Color grade rápido (exemplos por clima):**
```bash
# contraste duro, dessaturado (esporte, intensidade):
-vf "eq=contrast=1.15:saturation=0.85"
# sombras frias (tecnologia):
-vf "colorbalance=bs=0.08:bm=0.03,eq=contrast=1.1"
# quente (viagem, bem-estar):
-vf "colortemperature=temperature=5200,eq=saturation=1.05"
```
Uma grade por vídeo, aplicada em TODAS as cenas. Grade diferente por cena parece amador.

**Estender o último quadro (áudio maior que o vídeo):**
```bash
ffmpeg -y -i video.mp4 -i voz.mp3 -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=SEGUNDOS[v]" -map "[v]" -map 1:a -c:a aac -shortest out.mp4
```

**Folha de contato para conferir no olho (abra a imagem):**
```bash
ffmpeg -y -i final.mp4 -vf "fps=1/2.2,scale=270:-1,tile=10x4" -frames:v 1 folha.jpg
```

## Prompt de movimento: template Veo 3 (imagem → vídeo)

```
Subject [ação física natural: 2-3 micro-movimentos: head tilt, blink, weight shift, breath].
Camera [still | slow push-in | lateral tracking]. Ambient sound: [som da cena].
Subject speaks in Brazilian Portuguese, [tom], looking [at camera | down | away]: "[fala exata para lip-sync]".
[Grade de cor]. No subtitles, no captions, no text overlays.
```
Regras: micro-movimentos são OBRIGATÓRIOS (sem eles o sujeito vira manequim). Fala curta (≤ 15 palavras por clipe
de 8 s). Sempre "no text overlays": o Veo queima legenda por padrão. Formato (9:16) vai no campo da ferramenta, não no
texto. Gramática completa e efeitos prontos: skill `video-ia-flow`. **Geração é paga: estimar e aprovar antes.**

## Motion graphics locais (grátis)
HTML/CSS + Playwright (ou HyperFrames) com **timeline controlada quadro a quadro** (`window.setTime(t)` ou timeline
GSAP pausada que o renderizador avança). NUNCA capturar animação CSS em tempo real: dessincroniza. Depois, ffmpeg
junta os quadros a 30 fps em MP4. Contrato de cena e QA: `motion-contrato.md`.

## Edição de cortes secos (reels/UGC)
1. Corte 0,2–0,3 s do início e do fim de cada cena (jump cut seco).
2. Grade unificada em TODAS as cenas.
3. Som ambiente em toda cena: silêncio absoluto parece bug.
4. Gancho nos 2 primeiros segundos.
5. Gere 2–3 tomadas por clipe pago e escolha a melhor ANTES de editar.

## Render e disco (regras de máquina compartilhada)
- Um render pesado por vez. Com pouco disco livre (< 8 GB), rode com 1 worker e não dispare outro render.
- Antes de apagar cache ou pasta temporária, confirme que nenhum render está usando (outra janela, outro projeto).
- Render longo: rode em segundo plano e confira o resultado pela **duração** do arquivo, não pelo código de saída.
- Quadros e intermediários são temporários: entregou e copiou o final, apague (re-render custa tempo, não dinheiro).

## Gate antes de entregar qualquer vídeo
☐ Duração bate com a voz/timeline (medida com ffprobe)? ☐ Loudness medido (-14 LUFS, pico ≤ -1 dBTP)?
☐ `scripts/motion_qa.py --controle` passou nesta máquina e o vídeo APROVA (pausas intencionais declaradas)? ☐ Folha de contato aberta e conferida?
☐ Nada sobre o rosto de quem fala; legenda fora da interface do app? ☐ Capa própria e legenda do post que
complementa (não resume)? ☐ Visual sem "cara de IA"? ☐ Versão nova com nome versionado, sem sobrescrever a anterior?
☐ Disse o que só o dono valida (voz, pronúncia, ritmo, emoção)?
