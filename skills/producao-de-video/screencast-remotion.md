# Super-edição de demo de tela (Remotion)

Para **gravação de tela** (tutorial, demo de ferramenta, aula), saída 16:9, ferramenta Remotion (não ffmpeg).
Não confundir com a edição de reels do `SKILL.md`.

> **Regra de ouro:** nunca corte abaixo do tempo de fala · nunca re-encode a fonte para desacelerar (use
> `playbackRate`) · sempre respire (volte para a tela cheia entre focos). Toda sinalização usa **uma** cor:
> `[COR DE SINALIZAÇÃO]` (um tom vivo da sua marca) sobre fundo grafite.

## 1. Filosofia
1. Screencast cru é chato e expõe coisa privada → a edição **guia o olho** (zoom), **nomeia a jogada** (chip),
   **mostra o clique** (callout), **esconde o privado ou distrativo** (máscara).
2. **A fala manda no tempo:** duração do clipe = narração daquele passo. O vídeo estica para caber, nunca o contrário.
3. **Nitidez > preenchimento:** retângulos LARGOS (menos ampliação) + `contain` (nunca corta texto).
4. **Uma cor** para toda sinalização.

## 2. Specs fixas
- **1920×1080 (16:9) @ 30 fps**; fundo grafite (ex.: `#0a0a0a`); cor de sinalização da marca; uma sans legível
  (monoespaçada só no overlay de erro).
- `OffthreadVideo` com a fonte ORIGINAL limpa (sem re-encode). Render jpeg, concorrência moderada, overwrite.

## 3. Câmera "respiro" (o coração do sistema)
Por foco: **tela cheia → espera → zoom no foco → segura → volta para a tela cheia**.
Enquadramento por retângulo em coordenadas da FONTE com `contain`: `scale = min(OW/rw, OH/rh)`.
Transição `Easing.inOut(Easing.cubic)` + clamp. Intro = tela cheia da ferramenta por ~3–8 s.

```ts
const cam = (full, focos, T = 1.4) => {
  const s = [{ t: 0, ...full }];
  for (const b of focos) {
    s.push({ t: Math.max(b.from - T, 0.05), ...full });     // espera em tela cheia
    s.push({ t: b.from, x: b.x, y: b.y, w: b.w, h: b.h });  // zoom no foco
    s.push({ t: b.to,   x: b.x, y: b.y, w: b.w, h: b.h });  // segura
    s.push({ t: b.to + T, ...full });                       // volta para a tela cheia
  }
  return s;
};
```

## 4. Os 5 elementos de sinalização
1. **Chip** (`left:72 bottom:72`): nomeia a jogada. Card `rgba(16,17,19,0.82)` + `blur(8px)`, borda
   `rgba(255,255,255,0.10)`, raio 16, barrinha na cor de sinalização 8×36. Título 700 34 px branco; sub 400 20 px
   `rgba(255,255,255,0.65)`. Fade 0,35 s + subida de 14 px. Padrão 0,3→3,7 s; `extraChips` marcam batidas.
2. **Callout:** caixa **pulsante** na cor de sinalização em coordenadas da FONTE (segue a câmera): borda 5 px, brilho,
   pulso = seno(freq 6, amp 0,05). Rótulo com fundo na cor de sinalização e texto escuro, peso 800. Tamanhos divididos
   por `scale` (ficam constantes na tela). `ll:true` = rótulo à direita. **Mostra o clique ou a navegação.**
3. **Máscara:** cobre o privado ou distrativo (histórico de conversas, botão de upgrade, nome de cliente na barra de
   favoritos, abas, barra do navegador). Coordenadas da fonte; cor igual à da interface por baixo (escura ou clara).
4. **Overlay de erro** (vibe code): canto inferior direito, monoespaçado. Vermelho "BUILD FAILED" + arquivo:linha →
   no `fixAt` vira verde "CORRIGIDO: build OK". Mostra o erro que a fala cita mas a tela não mostrou.
5. **Moldura de celular** (fonte vertical, ex.: 384×832): gradiente radial na cor de sinalização, celular centralizado a
   94% da altura, cantos 28, sombra, entrada com escala 0,965→1.

## 5. As 7 regras
1. **Duração = tempo de fala** do passo (meça a narração primeiro).
2. **Estique por `playbackRate = dur_fonte / dur_alvo`** (`< 1` desacelera). Fonte limpa, sem re-encode nem corte.
3. **Timelapse** (processo longo: automação rodando, pesquisa demorada): pré-acelere no ffmpeg (5,5×/7×/16×) para
   mostrar "o loop"; depois, `shots` estático em tela cheia.
4. **`contain` sempre:** nunca corte texto (barra escura na tela cheia é aceitável).
5. **Enquadre largo** = nitidez (zoom fechado borra).
6. **Mascare** tudo que é privado ou distrativo (a máscara precisa existir também no respiro para a tela cheia).
7. **Callout = clique · Chip = jogada + sub que explica.** Uma cor só.

## 6. Workflow (gravação → entrega)
1. Grave limpo (de preferência já sem barra do navegador, favoritos e barra lateral privada); anote `srcW×srcH` reais.
2. Marque o tempo de fala de cada passo (o roteiro ou teleprompter já tem).
3. Defina `full` (tela inteira da ferramenta) + focos `{from,to,x,y,w,h}` nas batidas da fala.
4. Máscaras (coordenadas da fonte).
5. Chips (jogada + sub) e callouts (cliques), casados com a narração.
6. `playbackRate = dur_fonte / dur_alvo`.
7. Prévia: `npx remotion studio` · Render: `npx remotion render <id> out/<id>.mp4`.
8. Se vai para apresentação: embuta `out/*.mp4` nos slides.

## 7. O motor (o que escrever)
Dois componentes bastam:
- **`ScreenStage`**: desenha o vídeo inteiro com zoom-contain + máscaras + callouts + chips + overlay de erro.
  - Zoom-contain: `scale = min(OW/rw, OH/rh)`; `translate(offX - rx*scale, offY - ry*scale)` com
    `transformOrigin: '0 0'`, onde `offX/offY` centralizam o retângulo na tela.
  - Câmera por keyframes: `interpolate(t, shots.map(s => s.t), shots.map(s => s.eixo), { extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) })` para x, y, w e h; um helper `mono()` garante `t`
    estritamente crescente (o `interpolate` exige).
- **`PhoneStage`**: a versão vertical, com a moldura de celular.

Template de clipe (registro na `Root.tsx`):
```ts
{ id:'PassoX', src:'passo_x.mp4', srcW:1920, srcH:918, dur:76 /*= fala*/, playbackRate:0.408 /*= dur_fonte/dur*/,
  masks:[MASK_TOPO, MASK_SIDEBAR],
  chip:{ text:'Jogada 1', sub:'Organizar a semana' },
  extraChips:[ { from:8, to:18, text:'Pedido solto', sub:'→ resposta genérica' } ],
  callouts:[ { from:1.2, to:4.3, x:745, y:432, w:800, h:66, text:'aqui você escreve o pedido', pulse:true } ],
  shots: cam(FULL, [{ from:5, to:26, ...R }, { from:33, to:43, ...P }, { from:50, to:74, ...R }]) }
```
Composição: `durationInFrames = Math.round(dur * 30)`, `width: 1920, height: 1080, fps: 30`.

## 8. Rotina de entrega e disco
Projeto Remotion por aula, cada um com `node_modules` + fontes brutas + renders, enche o disco rápido (5–9 GB cada).
1. **Não duplique o projeto inteiro por vídeo.** Trabalhe num projeto canônico ou numa cópia **sem `node_modules`**
   (`npm install` só na hora de renderizar; apague depois).
2. **Entregou → arquive só o master → limpe o bruto na hora** (segmentos, `public/`, versões antigas).
3. **Só a última versão fica** no disco local. Fonte pesada de longo prazo vai para armazenamento externo ou nuvem.
4. **Nunca apague** o projeto canônico (tem o motor) nem a pasta de masters entregues.
5. O padrão visual é lei entre vídeos da mesma série: siga este documento, não reinvente o visual a cada aula.

## 9. Armadilhas de render (custaram horas)
1. **Desacelerar é `playbackRate`, NUNCA `setpts` no ffmpeg.** Fonte com `setpts` fica não-buscável → Remotion dá
   "No frame found at position" e leva uma hora ou mais por clipe. Acelerar (timelapse) no ffmpeg pode; desacelerar,
   no Remotion.
2. **Se você re-encodar a fonte, use `-bf 0 -g 30`** (sem B-frames) e `crf ~22`. Com B-frames ou bitrate alto o
   Remotion trava fazendo seek (> 30 s por quadro).
3. **Esconder = MÁSCARA, não crop.** O `ScreenStage` desenha o vídeo inteiro (o retângulo só controla o enquadramento):
   cortar a região não esconde nada no respiro para a tela cheia.
4. **O Remotion copia `public/` inteiro a cada render:** mantenha só as fontes referenciadas (um projeto caiu de
   1,5 GB → 115 MB só por isso).
5. **Chrome headless órfão** dá "Timed out connecting to browser": encerre os processos `chrome-headless-shell` que
   ficaram e reduza a concorrência (ex.: `--concurrency=3`).
6. **`drawtext` do ffmpeg quebra com caminho que tem `:`**: não faça chips no ffmpeg; faça no Remotion.
7. **Concat no ffmpeg exige CFR:** `-fps_mode cfr -c:v libx264 -pix_fmt yuv420p`, senão quebra o compositor.
8. **Render pesado em segundo plano**; em primeiro plano o terminal pode dar timeout.
9. **Cada gravação tem dimensão própria** (1920×918, 1424×898, 1920×928…): coordenadas são **por clipe**, nunca
   reaproveite às cegas.
10. **h264 do Remotion em concat `-c copy` abre buraco de pts** (edit list/B-frames): a peça seguinte desloca ~0,1 s,
    um `-r 25` depois preenche DUPLICANDO o último quadro e o resto atrasa (deriva de lipsync). Contagem de quadros não
    detecta; só duração do contêiner ou varredura de conteúdo. **Re-encode toda peça do Remotion com os parâmetros do
    concat (ffmpeg, `-bf 0`) antes de concatenar** e confira `duração == quadros/fps`.

## 10. Gate antes de renderizar
☐ Duração ≥ tempo de fala? ☐ `playbackRate` = dur_fonte/dur_alvo (fonte limpa)? ☐ Câmera respira?
☐ `contain` não corta texto? ☐ Máscara cobre o privado e o distrativo? ☐ Callout casa com o clique da fala?
☐ Uma cor de sinalização só? ☐ Enquadramento largo (nítido)?
