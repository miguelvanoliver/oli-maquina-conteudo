# Vidro fosco com refração — técnica e parâmetros

O efeito de "vidro de verdade" em interface e vídeo. Motor pronto em `vidro/vidro.js`.

## Como o efeito é feito
1. **Refração por canal de cor:** um índice de refração (IOR) diferente para R, G e B. A borda ganha a franja
   cromática que denuncia vidro de verdade.
2. **Espessura + luz de borda:** traço fino iluminado (rim light) com um ângulo de luz fixo para a peça inteira.
   Bordas grossas têm reflexão interna total.
3. **Fosco:** desfoque do que está atrás, proporcional ao tamanho da superfície.
4. **Formas 3D** (pílula, disco, lente, gota) refratam o fundo por raio, a cada quadro. É caro: use só no herói da cena.
5. **Fallback sem WebGL:** `backdrop-filter: blur(20px) saturate(180%)`, fundo `rgba(255,255,255,.06–.18)`
   sobre escuro e 1 px claro no topo.

## Regras de material
- Nunca vidro claro sobre vidro claro. O vidro fica sobre fundo escuro ou sobre textura.
- Superfície maior pede mais desfoque e sombra mais funda.
- Na entrada, anime desfoque e escala juntos.
- Use máscara de desfoque na borda de rolagem no lugar de linha divisória.

## Parâmetros iniciais (ajuste no olho, confira no render)
| Peça | Desfoque | Saturação | Borda | IOR R/G/B (WebGL) |
|---|---|---|---|---|
| card | 40 px | 160% | 1,5 px branco 18% + topo 1 px 30% | 1,10 / 1,12 / 1,14 |
| pílula | 20 px | 180% | 2 px na cor clara da marca, 45% | 1,08 / 1,10 / 1,12 |
| lente herói | refração 3D | — | contorno na cor de acento | 1,30 / 1,33 / 1,36 |

## Equivalência no Figma (efeito Glass nativo)
| Peça | refraction · depth · dispersion · frost · light |
|---|---|
| pílula | .5 · 12 · .3 · 9 · .6 |
| card | .6 · 20 · .25 · 11 · .5 |
| lente | 1 · 60 · .6 · 0 · .9 |

Ângulo de luz no Figma: 305°, que equivale aos −55° do `vidro.js`. Os números são equivalência visual,
ajustada no olho, não conversão física.
