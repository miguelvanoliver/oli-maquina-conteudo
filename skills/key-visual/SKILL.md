---
name: key-visual
description: "Mantém a identidade visual de um personagem ou marca consistente em todo conteúdo: rosto fixo por imagem de referência, pilares de conteúdo, direção fotográfica, paleta, tipografia, guarda-roupa e prompts prontos para geradores de imagem e vídeo. Use quando for gerar imagem, retrato, Reels, UGC, avatar, post, carrossel, thumbnail ou capa em que a pessoa/personagem da marca apareça, ou quando precisar definir o key visual de uma marca."
license: MIT
---

# Key visual: identidade de personagem e marca

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Key visual é o registro das escolhas que fazem a peça número cem parecer da mesma marca que a peça número um: rosto,
luz, cor, enquadramento, roupa. A skill guarda essas escolhas num arquivo e monta, a cada pedido, um prompt que
obedece a elas.

**Ative quando:** o personagem da marca aparece numa imagem, vídeo, Reels, UGC, talking head, avatar, post,
carrossel, story, thumbnail, capa ou prompt para gerador.
**Não ative para:** pedido que não tem imagem nem personagem.

> Gerador de imagem ou vídeo pago por uso: estime o custo e peça aprovação antes de rodar.

## 0. O arquivo `key-visual.md` do projeto

Tudo o que está entre colchetes é preenchido pelo usuário. A coluna da direita mostra **um** exemplo inventado
(um ateliê de cerâmica) só para indicar o nível de detalhe; não é um estilo recomendado.

| Campo | O que definir | Exemplo fictício: ateliê de cerâmica |
|---|---|---|
| `[PERSONAGEM]` | quem aparece: fundador, mascote, avatar | a ceramista dona do ateliê |
| `[DESCRIÇÃO FÍSICA FIXA]` | 1–2 linhas em inglês, iguais em todo prompt | "woman in her 40s, short grey bob, round tortoise glasses, warm skin" |
| `[ARQUÉTIPO]` | quem o personagem é, em 4–6 linhas | a artesã metódica: mede duas vezes, mostra o processo |
| `[PILARES]` | 4 a 6 temas de conteúdo (seção 2) | torno, forno, mesa posta, ateliê, opinião |
| `[DIREÇÃO FOTOGRÁFICA]` | fundo, luz, movimento, enquadramento, acabamento (seção 3) | luz de janela, câmera parada, foto documental |
| `[PALETA DA MARCA]` | 4–6 cores com função definida (seção 4) | branco-gesso, azul cobalto, verde celadon |
| `[TIPOGRAFIA]` | título, subtítulo, corpo, rótulo | uma serifada de título, uma sem serifa de corpo |
| `[GUARDA-ROUPA]` | um look padrão + variações por contexto | camisa de linho cru, avental de lona manchado de barro |
| `[O QUE NUNCA]` | estéticas proibidas (inclusive as de outras marcas que você atende) | nada de estúdio fotográfico, nada de fundo infinito |

Se faltar a foto de referência ou os pilares, pergunte antes de gerar. Sem eles, entregue o prompt marcado como
**PROVISÓRIO**.

Se você atende mais de uma marca, cada uma tem o seu `key-visual.md`. **Nunca misture a estética de uma
marca na outra.**

## 1. Identidade fixa (primeira regra)
O personagem tem rosto definido. Em toda geração:
1. **Suba uma imagem de referência** como âncora: 2 a 4 fotos aprovadas do personagem em
   `[PASTA DO PROJETO]/referencias/rosto/`, uma principal e uma por situação recorrente da marca.
2. **Repita a `[DESCRIÇÃO FÍSICA FIXA]`** palavra por palavra.
3. **Peça pele de gente** com o bloco de realismo da skill `anti-cara-de-ia` (alavanca 4). Versão curta:
   ```
   real skin texture with fine pores, uneven skin tone, natural shine, no retouching
   ```
4. **Nunca:** filtro de beleza, pele de plástico, rosto inventado sem referência.

## 2. Pilares de conteúdo
Comece pelo pilar: ele define o que se vê, onde e com que luz. Preencha:

| Pilar | O que a peça mostra | Cenário | Luz e cor |
|---|---|---|---|
| `[PILAR 1]` | | | |
| `[PILAR 2]` | | | |
| `[PILAR 3]` | | | |

Exemplo fictício, o mesmo ateliê de cerâmica:

| Pilar | O que a peça mostra | Cenário | Luz e cor |
|---|---|---|---|
| Torno | mãos e barro em movimento, a peça subindo | bancada do torno, respingo de barbotina | janela lateral, cor natural do barro |
| Forno | a abertura do forno e o resultado do esmalte | forno aberto, prateleira de peças | luz geral de teto, cor fiel do esmalte |
| Mesa posta | a peça em uso, com comida e gente | mesa de cliente, almoço de domingo | luz do dia, sem grade de cor |
| Ateliê | a rotina: lixar, embalar, limpar | prateleiras, sacos de argila | luz mista do ambiente, como está |
| Opinião | a ceramista falando para a câmera | banco do ateliê, peças atrás desfocadas | janela de frente, fundo um ponto mais escuro |

Modelo de prompt e cenas por pilar: `prompts/modelo-por-pilar.md`.

## 3. Direção fotográfica (vale para todos os pilares)
Cada linha é uma decisão da marca. Escreva a sua e repita em todo prompt.

| Decisão | Pergunta | Exemplo fictício (ateliê) |
|---|---|---|
| **Fundo** | o ambiente real da marca ou um fundo neutro? | sempre o ateliê de verdade, com a bagunça que ele tem |
| **Luz** | de onde vem e qual a qualidade? | janela lateral difusa; nada de flash |
| **Movimento** | a câmera mexe? o assunto borra? | câmera parada; só as mãos podem borrar no torno |
| **Enquadramento** | quais 2 ou 3 ângulos são da marca? | de cima sobre a mesa, plano médio na bancada, detalhe de mão |
| **Acabamento** | que tipo de foto isto parece? | foto documental, grão leve, cor sem tratamento |
| **Objeto recorrente** | existe um objeto que identifica a marca? | a caneca torta que fica na janela, em uma foto de cada dez |

**Bloco de prompt para colar (troque cada campo pelo valor da sua tabela):**
```
Background: [FUNDO].
Light: [LUZ].
Motion: [MOVIMENTO].
Framing: [ENQUADRAMENTO DESTA PEÇA].
Finish: [ACABAMENTO].
Recurring object (optional): [OBJETO RECORRENTE].
```
Referências de estilo servem de inspiração. Nunca copie uma imagem específica de outra pessoa.

### Câmera descrita por atributo
Diga o que a câmera faz, nunca o nome de um diretor ou fotógrafo: distância (detalhe, plano médio, plano aberto),
lente aproximada, altura da câmera, profundidade de campo, se ela se move e como.

### Vídeo curto com o personagem
- Corte quando a informação acabou, não quando a música manda.
- Deixe o momento mais importante durar um pouco mais que os outros.
- Transição de efeito só se a marca a escolheu na tabela; o padrão é corte seco.

## 4. Paleta
De 4 a 6 cores, cada uma com uma função escrita. Estrutura com valores fictícios do ateliê:
```
FUNDO        #F2F2EF   branco-gesso, base dos quadros com texto
PRINCIPAL    #1F3F8F   azul cobalto do esmalte, a cor da marca
APOIO        #8FB09A   verde celadon, fundos de seção
TEXTO        #1C1C1A   texto principal
TEXTO 2      #6B6A66   legendas e rótulos
```
Meça o contraste de todo par texto × fundo (a skill `carrossel` traz o cálculo).

## 5. Tipografia
| Nível | Fonte | Uso |
|---|---|---|
| Título | `[FONTE DE TÍTULO]` | gancho, primeira linha |
| Subtítulo | `[FONTE DE TÍTULO]` peso menor | desenvolvimento |
| Corpo | `[FONTE DE CORPO]` | detalhe, contexto |
| Rótulo | `[FONTE DE RÓTULO]` | tags, metadados |

Defina os tamanhos no quadro da peça (1080 px de largura num post). Tamanho pensado para tela de site sai pequeno
demais num post.

**Texto em vídeo:** poucas palavras por tela, fora do rosto e da área que a interface da plataforma cobre;
contraste garantido por cor ou por caixa atrás do texto.

## 6. Guarda-roupa por contexto
Defina um look padrão e as variações que a rotina da marca pede. Para cada uma: peça principal, peça de baixo,
calçado, acessório. Sem logos grandes de terceiros. Repita o mesmo look em todos os planos de uma mesma cena.

## 7. Fluxo de execução
```
1. IDENTIFICAR O PILAR     → pergunte ou deduza do pedido
2. ESCOLHER A REFERÊNCIA   → uma das fotos aprovadas (padrão: a principal)
3. DEFINIR O FORMATO       → 9:16 (Reels/Shorts) · 4:5 (feed) · 1:1 · 16:9 (YouTube/LinkedIn/thumbnail)
4. LER O MODELO DO PILAR   → prompts/modelo-por-pilar.md
5. MONTAR O PROMPT         → descrição física + realismo + cena + direção fotográfica + proporção + negative
6. ENTREGAR                → prompt pronto + qual referência subir + sugestão de texto alinhada ao pilar
```

## 8. Regras absolutas
- ✅ Sempre uma foto de referência como âncora.
- ✅ Sempre a mesma descrição física e o bloco de realismo.
- ✅ Sempre indicar o pilar e a proporção.
- ✅ Sempre negative prompt (o bloco da `anti-cara-de-ia`, mais o `[O QUE NUNCA]` da marca).
- ❌ Nunca a estética de outra marca que você atende.
- ❌ Nunca rosto genérico nem filtro de beleza.
- ❌ Nunca aprovar visual sem gancho claro.
- Passe a skill `anti-cara-de-ia` antes de entregar.

## 9. Exemplo de saída (fictício)
**Pedido:** "a ceramista abrindo o forno depois da queima"
```
Pilar: Forno · Referência: rosto-principal.png · Formato: 4:5

[Upload reference image: rosto-principal.png]

[DESCRIÇÃO FÍSICA FIXA], pulling a glazed bowl from an open kiln with heat gloves,
curious half-smile, real skin texture with fine pores, uneven skin tone, natural shine, no retouching.

Scene: cramped pottery studio, kiln door open, shelves of bisque pieces behind her,
overhead fluorescent light, a bit of dust in the air, [GUARDA-ROUPA PADRÃO].

Camera: medium shot from the side at chest height, 35mm, the bowl sharp, the shelves softly out of focus,
static camera.

Finish: documentary photo, light grain, colors as they are, no grading.

Aspect ratio: 4:5.
Negative: [BLOCO NEGATIVO DA ANTI-CARA-DE-IA], [O QUE NUNCA].
```

## Referências desta skill
- `prompts/modelo-por-pilar.md`: modelo de prompt e cenas por pilar.
