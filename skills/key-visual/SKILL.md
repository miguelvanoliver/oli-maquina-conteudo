---
name: key-visual
description: "Mantém a identidade visual de um personagem ou marca consistente em todo conteúdo: rosto fixo por imagem de referência, pilares de conteúdo, direção fotográfica, paleta, tipografia, guarda-roupa e prompts prontos para geradores de imagem e vídeo. Use quando for gerar imagem, retrato, Reels, UGC, avatar, post, carrossel, thumbnail ou capa em que a pessoa/personagem da marca apareça, ou quando precisar definir o key visual de uma marca."
license: MIT
---

# Key visual — identidade de personagem e marca

Um key visual é o conjunto de decisões que faz a centésima peça parecer da mesma marca que a primeira:
o mesmo rosto, a mesma luz, a mesma paleta, o mesmo tom. Esta skill guarda essas decisões e transforma
cada pedido em um prompt pronto.

**Ative quando:** gerar imagem, retrato, vídeo, Reels, UGC, talking head, avatar, post, carrossel, story,
thumbnail, capa ou prompt para gerador de imagem/vídeo em que o personagem da marca apareça.
**Não ative para:** texto puro, código, análise de dados.

> Gerador de imagem ou vídeo pago por uso: estime o custo e peça aprovação antes de rodar.

## 0. Preencha o key visual uma vez (arquivo `key-visual.md` do projeto)

| Campo | O que definir | Exemplo fictício |
|---|---|---|
| `[PERSONAGEM]` | quem aparece: fundador, mascote, avatar | "a fundadora da marca" |
| `[DESCRIÇÃO FÍSICA FIXA]` | 1–2 linhas em inglês, iguais em todo prompt | "woman in her 40s, short grey bob, round tortoise glasses, warm skin" |
| `[ARQUÉTIPO]` | quem o personagem é, em 4–6 linhas | "a artesã metódica: mede duas vezes, mostra o processo" |
| `[PILARES]` | 4 a 6 temas de conteúdo | processo, bastidor, cliente, ofício, opinião |
| `[PALETA DA MARCA]` | 4–6 cores com uso definido | fundo, acento, destaque, texto, texto secundário |
| `[TIPOGRAFIA]` | título, subtítulo, corpo, rótulo | uma grotesca para título, uma de leitura para corpo, uma mono para rótulos |
| `[GUARDA-ROUPA]` | um look padrão + variações por contexto | "camisa de linho cru, avental de couro" |
| `[O QUE NUNCA]` | estéticas proibidas (inclusive as de outras marcas que você atende) | "nada de neon, nada de visual futurista" |

Se você atende mais de uma marca, cada uma tem o seu `key-visual.md`. **Nunca misture a estética de uma
marca na outra.**

## 1. Identidade fixa (primeira regra)
O personagem tem rosto definido. Em toda geração:
1. **Use uma imagem de referência** como âncora (2 a 4 fotos aprovadas do personagem, em
   `[PASTA DO PROJETO]/referencias/rosto/`). Escolha uma âncora principal e uma por contexto
   (ex.: uma para conteúdo técnico, uma para retrato calmo, uma em movimento).
2. **Inclua sempre a mesma descrição física** (`[DESCRIÇÃO FÍSICA FIXA]`), palavra por palavra.
3. **Inclua sempre o bloco de pele real:**
   ```
   visible pores, slight skin unevenness, minor undereye shadows,
   hint of natural skin oils, no beauty filter
   ```
4. **Nunca:** filtro de beleza, pele lisa demais, pele plástica, rosto genérico sem referência.

## 2. Pilares de conteúdo
Antes de gerar, identifique o pilar. Cada pilar tem tom, cenário, luz e cor próprios. Monte uma tabela assim
(exemplo fictício para uma marca de performance):

| Pilar | Tom | Cenários | Visual | Cor |
|---|---|---|---|---|
| Corpo | intenso, sem enfeite, mostra processo | treino cedo, treino solo | escuro, suado, cru | alto contraste, sombra pesada |
| Mente | calmo, preciso, uma ideia por vez | livro, mesa de trabalho, janela | luz natural, foco seletivo, bokeh | quente, fim de tarde |
| Movimento | curioso, presente | aeroporto, cidade nova, natureza | amplo, céu, silhueta | vivo, luz quente / sombra fria |
| Tecnologia | demonstra mais do que explica | telas, código, painéis | escuro + luz de tela refletida na pele | fundo profundo + 1 acento da marca |
| Estilo | quieto, confiante | arquitetura, ambiente | muito espaço negativo | paleta fria e contida |

Templates de prompt por pilar: `prompts/modelo-por-pilar.md`.

## 3. Direção fotográfica global (a assinatura das imagens)
Vale para qualquer pilar. Ajuste os valores à sua marca:

| Elemento | Direção |
|---|---|
| **Fundo** | minimalista: liso (branco, cinza, preto) ou gradiente suave da cor da marca; às vezes vazio. Zero poluição. |
| **Desfoque e movimento** | desfoque leve quase sempre; **efeito de velocidade** (motion blur, panning) frequente para dar energia. |
| **Acessório-assinatura** | um acessório que identifica o personagem, usado de vez em quando, não em toda foto. |
| **Enquadramento** | varie sempre: close extremo, 3/4, perfil, contra-plongée, olho de peixe ocasional. Nunca o mesmo ângulo duas vezes no mesmo carrossel. |
| **Poses** | dinâmicas e variadas; a posição da câmera muda de peça para peça. |
| **Acabamento** | editorial de moda, cinematográfico; pele real (o bloco de realismo continua valendo). |

**Blocos de prompt para colar (junte à descrição da cena):**
```
Background: minimalist, clean, [white / grey / soft gradient in brand color / empty], subtle blur.
Motion: light motion blur, panning speed effect, ethereal kinetic feel.
Accessory (optional): [ACESSÓRIO-ASSINATURA].
Framing: [extreme close-up / 3-4 angle / profile / low-angle / fisheye], varied camera position.
Finish: high-end fashion editorial, cinematic, [cool / neutral / warm] tones.
```
Referências de estilo servem de inspiração. Nunca copie uma imagem específica de outra pessoa.

### Linguagem cinematográfica: atributos, não nomes
Descreva o que você quer da câmera, não o nome de um diretor:
- **Close intenso:** a expressão domina o quadro, lente 85 mm, fundo apagado.
- **Energia cinética:** câmera acompanhando, cortes rápidos, enquadramento que se mexe.
- **Cor de cinema:** contraste profundo, realces quentes e sombras frias, grão de filme.

### Cortes para vídeo curto
- Jump cuts firmes, sem respiro sobrando; cortes secos, sem wipe nem dissolve.
- Ritmo rápido no começo, pausa no punchline.
- 15–30 s, informação densa.
- Glitch ou scan só em momento de impacto.

## 4. Paleta
Defina 4 a 6 cores, cada uma com uma função. Estrutura (valores fictícios):
```
FUNDO           #0B0D10   base dos quadros com texto
ACENTO          #3FA7A0   luz, destaque de interface, a cor da marca
DESTAQUE        #E8B04A   só em número de resultado e palavra de impacto (máx. 1 por peça)
TEXTO           #F5F5F2   texto principal
TEXTO 2         #8C9096   texto secundário, rótulos
FUNDO TÉCNICO   #12302E   fundo de cenas técnicas
```

## 5. Tipografia
| Nível | Fonte | Tamanho | Uso |
|---|---|---|---|
| Título | `[FONTE DE TÍTULO]` bold | 48–64 px | gancho, primeira linha |
| Subtítulo | `[FONTE DE TÍTULO]` medium | 24–32 px | desenvolvimento |
| Corpo | `[FONTE DE CORPO]` regular | 16–18 px | detalhe, contexto |
| Rótulo | `[FONTE MONO]` | 11 px CAIXA ALTA | tags, metadados |

**Texto em vídeo:** máx. 5–7 palavras por tela; terço superior ou inferior, nunca no centro; sem sombra
de texto (use caixa semitransparente se precisar); claro sobre escuro ou escuro sobre claro.

## 6. Guarda-roupa por contexto
Defina um look padrão e 3 variações (trabalho, treino/ação, viagem/casual, evento). Para cada uma: peça
principal, peça de baixo, calçado, acessório. Sem logos grandes de terceiros. Repita o mesmo look em todos
os planos de uma mesma cena.

## 7. Fluxo de execução
```
1. IDENTIFICAR O PILAR     → pergunte ou deduza
2. ESCOLHER A REFERÊNCIA   → uma das fotos aprovadas (default: a âncora principal)
3. DEFINIR O FORMATO       → 9:16 (Reels/Shorts) · 4:5 (feed) · 1:1 · 16:9 (YouTube/LinkedIn/thumbnail)
4. LER O TEMPLATE DO PILAR → prompts/modelo-por-pilar.md
5. MONTAR O PROMPT         → descrição física + pele real + cena + luz + câmera + estilo + proporção + negative
6. ENTREGAR                → prompt pronto + qual referência subir + sugestão de texto alinhada ao pilar
```

## 8. Regras absolutas
- ✅ Sempre uma foto de referência como âncora.
- ✅ Sempre a mesma descrição física e o bloco de pele real.
- ✅ Sempre indicar o pilar.
- ✅ Sempre a proporção explícita no prompt.
- ✅ Sempre negative prompt (`no text, no watermark, no beauty filter, no plastic skin`).
- ❌ Nunca a estética de outra marca que você atende.
- ❌ Nunca rosto genérico.
- ❌ Nunca filtro de beleza.
- ❌ Nunca texto motivacional vazio.
- ❌ Nunca aprovar visual sem gancho claro.
- Passe a skill `anti-cara-de-ia` antes de entregar.

## 9. Exemplo de saída (fictício)
**Pedido:** "uma imagem da fundadora lendo no ateliê"
```
Pilar: Mente · Referência: retrato-calmo.png · Formato: 4:5

[Upload reference image: retrato-calmo.png]

[DESCRIÇÃO FÍSICA FIXA], calm focused expression reading a hardcover book,
visible pores, slight skin unevenness, minor undereye shadows,
hint of natural skin oils, no beauty filter.

Scene: small workshop by a large window, soft morning light from the left,
deep bokeh background, wooden workbench, [GUARDA-ROUPA PADRÃO].

Cinematography: warm cinematic grade, shallow depth of field, 50mm lens,
intimate editorial close-up, natural light photography.

Composition: 3/4 angle from her right, slightly above eye level,
book in foreground left, face in the right two-thirds.

Aspect ratio: 4:5 · photorealistic, film grain.
Negative: no text, no watermark, no beauty filter, no skin smoothing, no plastic look.
```

## Referências desta skill
- `prompts/modelo-por-pilar.md` — template de prompt e variações de cena por pilar.
- `references/simbolo-animado.md` — como montar um símbolo/mascote animado em estados (orbe, ícone vivo).
- `references/video-vertical.md` — réguas de diagramação para vídeo 9:16.
- `references/vidro-liquido.md` — técnica de vidro líquido (refração, fosco, borda) e parâmetros.
- `references/vidro/vidro.js` + `references/vidro/README.md` — motor WebGL2 de vidro líquido, sem dependências.
