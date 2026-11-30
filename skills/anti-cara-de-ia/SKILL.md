---
name: anti-cara-de-ia
description: "Passagem obrigatória antes de entregar qualquer peça VISUAL feita com IA (site, landing, deck, key visual, carrossel, thumbnail, imagem gerada, vídeo/motion, UI). Varre os sinais que denunciam 'feito por gerador', aplica 7 alavancas de acabamento e o método prompt→imagem→código. Use quando for criar ou revisar visual, quando alguém disser que a peça 'parece IA', ou antes de mandar visual para cliente."
license: MIT
---

# Anti-cara-de-IA — o humanizador visual

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Feito COM IA é normal. Ter CARA de IA é defeito: o cliente reconhece, e a entrega perde valor
na hora. Esta skill é a passagem final de todo visual, do mesmo jeito que um revisor de texto
passa no texto antes de publicar.

## Princípio
**A IA é o meio, não a estética.** A peça tem de parecer saída de um estúdio humano com gosto.
O que denuncia IA é a **falta de decisão**: tudo no default, adjetivo no lugar
de especificidade, simetria perfeita, nenhuma escolha comprometida.

## Os sinais (varrer e eliminar)

### Web, UI e deck
- **Paleta default de assistente de IA.** Fundo creme/bege (ex.: `#faf9f5`) com acento laranja-queimado
  ou âmbar é o sinal nº 1 que cliente reconhece. Roxo-degradê genérico de SaaS é o mesmo erro.
  Troque por uma paleta de marca comprometida.
- **"Bloquinhos" de texto com margens iguais.** Cards de artifact com o mesmo espaçamento, os mesmos
  cantos e as mesmas sombras em tudo. Falta hierarquia e ritmo de layout.
- **Fonte default** (Inter ou fonte do sistema em tudo, sem hierarquia). Emoji como cabeçalho de seção.
- **Padrões observados em modelos de IA:** serifada em itálico como título "elegante"; primeira dobra
  com eyebrow em cima + linha + 3 cards; raio de 16 px igual em tudo; o padrão mais popular do treino
  (hero de SaaS, tabela de preços, fileira de depoimentos).
- **Tudo centralizado**, bento grid clichê, hero com foto de banco genérica, ícones de biblioteca sem sistema.
- **Texto com cara de IA:** paralelismo negativo ("não é X, é Y"), frases ritmadas e imperativas que soam
  como alguém falando num palco, não como uma pessoa escrevendo. Rode a revisão de texto da marca
  (skill `voz-da-marca`, se instalada) antes de diagramar.

### Imagem gerada
- Pele plástica, simetria perfeita, aspecto "aerografado", olhos vidrados, pós-processamento exagerado.
- Cara de render 3D onde devia ser foto. Composição centrada e sem grão.

### Motion e vídeo gerado
- Movimento sem easing (linear, travado), tudo animando ao mesmo tempo, sem tempos.
- Cena cheia demais, sem uma ideia dominante; câmera flutuando ou deformando.
- Legenda queimada pelo gerador, mãos e física quebradas.

## As 7 alavancas (o que tira o sinal)

1. **Concreto vence adjetivo.** "Entrega em 2 horas no bairro" vence "atendimento ágil" (número fictício; use só
   dado real da marca, e sem dado deixe `[DADO REAL: …]`). Número tem peso visual próprio. Adjetivo não dá nada
   para desenhar nem para animar.
2. **Atributos, não nomes.** Nunca "no estilo do diretor X" (risco de propriedade intelectual e preguiça).
   Descreva os atributos: "cores quentes e desbotadas, câmera na altura da cintura, deslocamento lateral lento".
3. **Linguagem visual comprometida e consistente.** Escolha um sistema e mantenha em toda peça (exemplo fictício
   de uma livraria: fundo cinza de papel-jornal, uma só cor de tinta vermelha, fotos sempre de cima sobre a mesa, títulos
   em caixa baixa). Manter o sistema é uma escolha que alguém fez e registrou; o gerador sozinho não faz isso.
4. **Realismo pela imperfeição** (imagem e vídeo). Poros visíveis, grão de filme, luz de janela, assimetria
   natural. Negative prompt explícito:
   `no plastic skin, no airbrushed, no CGI, no perfect symmetry, no AI-generated look, no beauty filter`.
5. **Movimento de verdade** (web). Transição de CSS sem curva parece travada. Use curva de easing definida
   e biblioteca de animação séria (veja o kit abaixo). "Está travado" quase sempre se resolve na curva.
6. **Restrição.** Uma ideia por tempo ou por seção. Grande e centrado só quando essa é a decisão.
   Menos objetos, pausas mais longas, hierarquia real.
7. **Marca tecida, não colada.** A cor da marca ocupa o lugar de destaque da paleta e o sistema é construído
   em volta dela. Logo ou hex jogado por cima no fim não conta. Use `[SUA MARCA]` e `[PALETA DA MARCA]`.

## Método: prompt → IMAGEM → código
O erro que mais gera cara de IA é ir de prompt direto para código. A IA tenta resolver HTML, CSS e
responsividade ao mesmo tempo que cria, e cai no padrão.

1. **Prototipe a tela como IMAGEM primeiro** (gerador de imagem ou ferramenta de imagem→UI).
   Sem a amarra do HTML, a IA explora composição e alinhamento com mais liberdade.
2. **Replique a imagem em código por CAMADAS, com revisão em cada uma.** Imagem→código de uma vez só
   sai ruim até nos melhores modelos. Ordem que funciona: **wireframe (SVG ou ASCII) → fundo →
   cards/componentes → assets/imagens → tipografia.** Aprove cada camada antes de seguir.
   Passo a passo completo na skill `imagem-para-codigo`.
3. **Parta de referência, nunca do zero.** Dê uma referência real ou um componente bem-acabado e peça
   "use como base e adapte à marca".
4. **Passo humano de "física da marca".** A IA faz estrutura e grid. Fonte, espaçamento e assets da marca
   são aplicados por quem conhece a marca (alavanca 7). A diferença mora aqui.

## Kit de ferramentas (ferramenta real, entrega sem cara de gerador)
| Ferramenta | O que é | Quando |
|---|---|---|
| **GSAP** | animação JS profissional, timeline + easing | movimento sério em site/landing |
| **Lenis** | rolagem suave | a rolagem de "site caro"; base de scroll-telling |
| **Vanta.js** | fundo 3D/WebGL animado (precisa do three.js) | hero ou fundo com vida |
| **Gramática de prompt de vídeo IA** | `[Câmera] + [Sujeito] + [Ação] + [Contexto] + [Estilo e áudio]` | vídeo gerado: 1 ação e 1 movimento por clipe, `No subtitles`, áudio na 1ª metade |
| **Ferramentas de imagem→UI** | esboço ou imagem → tela → código | prototipar a tela antes de codar |
| **Geradores de imagem** | protótipo de tela e assets | gerar a tela como imagem e os assets na camada certa |

> Em ambiente com política de segurança de conteúdo (CSP), carregue GSAP/three.js de CDN permitida.
> Em projeto com build (Next, Vite etc.), instale por npm.
> Ferramenta paga (geração de imagem/vídeo por API): estime o custo e peça aprovação antes de rodar.

## Gate de entrega visual (antes de mandar para o cliente)
- [ ] Varri os sinais do meio certo (web, imagem ou motion)?
- [ ] Troquei adjetivo por fato concreto ou número?
- [ ] Descrevi atributos, não nomes de marcas ou diretores?
- [ ] Existe uma linguagem visual comprometida, fora do default?
- [ ] Imagem/vídeo: realismo pela imperfeição + negative prompt anti-IA?
- [ ] Movimento com easing de verdade, não CSS cru?
- [ ] Marca tecida, não colada?
- [ ] Passaria como trabalho de estúdio humano com gosto?

Se a resposta da última for "não": refaça o ponto mais fraco antes de entregar.
