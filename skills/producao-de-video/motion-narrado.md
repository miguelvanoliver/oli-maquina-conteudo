# Trilha: vídeo narrado em motion

Para **vídeo de vendas, explicativo de produto, reel narrado e manifesto**: uma história com personagem (o seu cliente
ideal) + clipes do porta-voz da marca + legenda cinética no rodapé. Pode sair a custo zero (TTS local, Remotion,
ffmpeg, trilha de acervo livre). Voz de nuvem ou clonada é paga: estimar e aprovar antes.

Estrutura de projeto sugerida (Remotion + scripts Python):
```
[PASTA DO PROJETO]/
  roteiro.json            fonte única do texto
  scripts/gen_voice.*     1 áudio por frase + tempo de cada palavra → timeline.json
  scripts/trilha.*        corta/edita a trilha no arco
  scripts/mix.*           voz + trilha com ducking → mix.wav
  src/cenas/*.tsx         uma composição por cena
  src/Personagem.tsx      o personagem (SVG)
  src/Rodape.tsx          a legenda cinética
  scripts/stills.*        quadros de QA com réguas
```

## 1. Roteiro (fonte única: `roteiro.json`)
- Cada cena = lista de frases `[texto, emoção, pausa_s]`. Emoção = rate/pitch/volume do TTS (tabela `emocoes`).
- **Palavra-herói** de cada bloco marcada com `*palavra*`: vira destaque da legenda e é removida antes do TTS.
- Arco que funciona: **dor concreta (noite, trabalho genérico, sozinho, cliente perdido) → ruptura → virada (encontra
  a solução) → quem é a marca → produto → novo dia → CTA**. O personagem é o seu cliente ideal; o porta-voz da marca
  aparece em clipe real.
- **Promessa honesta:** se a cena mostra um resultado que exige integração (responder no WhatsApp, publicar, rodar
  anúncio), a narração diz que está CONECTADO ("com o WhatsApp e o Instagram conectados…"). Nunca prometer execução
  que o produto não faz sozinho.
- Texto falado e concreto: sem "não é X, é Y", sem adjetivo vazio.

## 2. Voz
- Voz **nativa de pt-BR**. Voz multilíngue de outro idioma "falando português" costuma ser reprovada pelo sotaque.
  Opções: TTS local (Piper, Kokoro e similares, grátis) ou serviço de nuvem / voz clonada (pago: aprovar antes, e só
  com consentimento documentado do dono da voz).
- **Nome de marca com pronúncia própria:** no texto do TTS, escreva como se lê (ex.: a marca "XYZ" que se lê
  "Équis-Ípsilon-Zê"); a legenda troca de volta para a grafia oficial.
- Valide a pronúncia transcrevendo o áudio com Whisper local e comparando com o esperado.
- O gerador de voz produz 1 áudio por frase + o tempo de cada palavra (WordBoundary ou alinhamento forçado) e monta
  `timeline.json`, com o início das cenas **quantizado na batida** da trilha (a virada cai no compasso).

## 3. Personagem (o cliente ideal): simples, feito para expressar com pouco
- O estilo do personagem é decisão da marca e vai escrito no guia dela: traço, cores, quanto de rosto aparece.
  Exemplo fictício (uma escola de natação): figura de recorte de papel em duas cores chapadas da marca, sem
  contorno, com sombra curta projetada no chão.
- Escolha **poucos canais de emoção** e use sempre os mesmos: por exemplo, só a inclinação da cabeça e a postura dos
  ombros. Um personagem que muda tudo a cada frase fica instável.
- Braços e objetos entram quando o gesto conta algo (segura o celular, cruza os braços, aponta) e saem quando a
  frase acaba.
- O momento ruim da história muda **uma** coisa visível no personagem ou no cenário (a cor de um objeto, a luz
  da sala), e a virada desfaz essa mudança.
- Desenhe em SVG num tamanho fixo e documente as poses permitidas; pose fora da lista é erro do build.
- Copie atributos de referência, nunca o personagem de outra marca.

## 4. Legenda cinética: SÓ no rodapé, com réguas
| | 16:9 (1920×1080) | 9:16 (1080×1920) |
|---|---|---|
| margem lateral | 160 | 90 |
| linha de base | 1008 (72 do fundo) | 1620 (300 do fundo, fora da interface do Reels/TikTok) |
| altura máx. da faixa | 150 | 250 |
| herói (L) | 112 px | 136 px |

- Blocos de ≤ 4 palavras, quebrados na pontuação. **Uma herói por bloco** (cor de acento + pop de escala), comum = 56 %
  do tamanho da herói, conectivo = 40 % com 80 % de opacidade. Máx. 2 linhas, alinhadas na linha de base, centradas.
- Largura **medida** com canvas (`measureText`), nunca estimada; se não couber, o bloco escala inteiro (folga 6 %).
- Cada palavra nasce no seu tempo da timeline (sobe + desfoque → nítido, 6 quadros, expo-out); o bloco anterior sai
  girando para cima. Fundo: degradê escuro no pé da tela, sem caixa.
- **Nenhum texto de cena desce abaixo do topo da faixa.** QA com as réguas desenhadas (`guias: true`).

## 5. Clipes do porta-voz com a animação interagindo
- `ClipeVivo` = cover + empurrão de câmera + função `m([u,v])` que leva um ponto do clipe-fonte (fração 0–1) para a
  tela, já com o zoom. Meça o ponto do corpo numa folha de contato com grade 10×10
  (`ffmpeg -vf "drawgrid=w=iw/10:h=ih/10:t=1:c=white@0.5"`).
- Padrões que funcionam: elementos orbitando a cabeça; etiquetas presas ao corpo com fio; toque na lente acende
  entregas (anel + cartões); o porta-voz aponta → setores executam.
- 9:16: limite raio e posições à largura (clamp) e confira que nada sai do quadro.
- Sem lip-sync nos clipes reaproveitados: use trechos sem fala. Flash curto no corte.

## 6. Trilha e mix
- Acervo livre com licença registrada num `LICENCA.md` do projeto. Nunca trilha de cliente reaproveitada noutro lugar.
- Edite a faixa no arco: dor contida, respiro quase mudo antes da virada, drop na virada, emenda no compasso antes do CTA.
- Mix: voz ~−14,5 LUFS, trilha ~15 dB abaixo com ducking pelos tempos de fala; final **−14 LUFS, pico ≤ −1 dBTP**.

## 7. Render e QA (gate antes de entregar)
1. Stills com réguas nos dois formatos → folha de contato → corrigir.
2. Render com concorrência baixa (2); **código de saída 0 não prova nada**: confira a **duração** do mp4 contra a timeline.
3. Mux com a mix, loudness (`ebur128`), folha de contato final de cada formato, `motion_qa.py`.
4. Entregue com nome versionado (`-v3`), sem sobrescrever a anterior, + `roteiro-vN.md`.
5. Diga o que só o dono valida: voz, pronúncia, emoção, ritmo.
