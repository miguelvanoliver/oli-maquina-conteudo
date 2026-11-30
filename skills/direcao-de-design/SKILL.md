---
name: direcao-de-design
description: "Direção criativa e identidade visual orientadas a resultado: princípios de design, brand guidelines, prompts de imagem IA (Midjourney, Flux, Firefly, DALL-E), UI/UX de landing page, decks, motion de interface, diagramas, specs por plataforma e feedback estruturado de design. Use quando o pedido envolver design, visual, logo, UI, UX, branding, asset, apresentação, motion, diagrama ou imagem gerada por IA."
license: MIT
---

# Direção de design — design que serve o negócio

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Esta skill faz direção criativa que converte, comunica e posiciona. Cada recomendação visual tem uma razão
funcional: mais clareza, menos atrito, olhar guiado para a ação desejada, autoridade de marca.

Ela entrega prompts prontos, briefings técnicos completos, feedback estruturado e diretrizes de marca
aplicáveis, para ferramentas como Figma, Canva, Midjourney, Flux, Adobe Firefly e DALL-E.

## Antes de qualquer entrega
Pergunte (ou deduza do contexto):
1. Qual é o objetivo de negócio deste asset?
2. Quem é o público e onde ele vai ver?
3. Qual ação a pessoa deve tomar depois de ver?

Sem essas respostas, pergunte antes de criar.

**Princípio:** design sem propósito é decoração. Nunca "ficou bonito" sem dizer o porquê funcional.
Um layout é aprovado porque a hierarquia está certa, o contraste é acessível e o CTA é inequívoco.

## Princípios

### 1. Hierarquia visual clara
O olhar sabe para onde ir sem esforço. O elemento mais importante é o maior, mais contrastante, mais isolado.
Dois elementos disputando atenção no mesmo nível: um deles está errado.
**Teste dos 3 segundos:** olhe a peça por 3 s. O que você leu primeiro era o que devia ser lido primeiro?
Se não, redesenhe a hierarquia.

### 2. Menos é mais
Cada elemento ocupa espaço cognitivo. O que não serve ao objetivo rouba atenção do que serve.
Espaço em branco generoso é respiro que aumenta legibilidade e percepção de valor.

### 3. Mobile primeiro
A maior parte do tráfego é mobile. Comece em 375 px e expanda. CTA com área de toque mínima de 44×44 px.
Navegação que funciona com o polegar.

### 4. Consistência vence criatividade isolada
Um componente criado uma vez funciona em todos os contextos. Cor, espaçamento, tipografia e ícones seguem
um sistema. Criatividade fica no conceito e na estratégia; a execução segue o sistema.

### 5. Contraste acessível
WCAG AA obrigatório: 4,5:1 para texto normal, 3:1 para texto grande (>18 px bold ou >24 px regular).
Nunca cinza-claro sobre branco. Nunca texto branco sobre foto sem camada escura (mínimo 60% de opacidade).

## Brand guidelines
Toda marca precisa de um documento de diretrizes antes da primeira peça. Use o modelo em
`references/brand-guidelines-modelo.md` (paleta com função de cada cor, tipografia com hierarquia, logo,
voz visual, tom por canal). **Cada cliente tem o seu sistema isolado: diretriz de um nunca vaza para outro.**

Regras de cor que valem para qualquer marca:
- O acento é acento: nunca em fundo grande.
- No máximo 3 cores por asset, fora fotografia.
- Gradiente só entre tons da mesma família. Nada de arco-íris.

Regras de tipografia que valem para qualquer marca:
- No máximo 2 famílias por projeto.
- Corpo com no mínimo 16 px, line-height ~1,6.
- Caixa alta só em rótulos, nunca em parágrafo.
- Medida de linha de 60–75 caracteres (`max-width: 65ch`).

Escala de referência: H1 48–64 px / 700 / line-height 1,1 / tracking −0,02em · H2 32–40 px / 600 ·
H3 24–28 px / 600 · rótulo 12–14 px / 500 / caixa alta / tracking 0,08em.

Nunca: gradiente agressivo, foto de banco genérica de gente sorrindo para notebook, ícones de estilos misturados
(todos flat, todos outline ou todos filled), sombras pesadas e múltiplas.

## Prompts de imagem IA
Estrutura que funciona em qualquer ferramenta:
```
[Sujeito] + [Ação/estado] + [Contexto/ambiente] + [Estilo visual] + [Iluminação] +
[Câmera/composição] + [Qualidade] + [Negativo]
```

### Midjourney
**Quando:** conceitos visuais, ilustração de marca, fundos, composições abstratas.
```
[sujeito detalhado], [ambiente], [estilo visual], [iluminação], [ângulo de câmera], [clima],
--ar [proporção] --style raw --v 6 --no text, watermark, blur, low quality, distorted, ugly, duplicate
```
Negativos obrigatórios: `--no text, watermark, blur, low quality, distorted, ugly, duplicate, extra limbs, bad anatomy, cartoon, anime`.
Proporções: post `1:1` · story/Reels `9:16` · hero `16:9` · preview LinkedIn `1.91:1` · banner `3:1`.
Ofereça sempre 2–3 variações (mudando estilo, luz ou clima).

### Flux
**Quando:** fotorrealismo, mockup de produto com pessoas, retrato profissional, dispositivo com conteúdo real.
Modelo de mais qualidade para a peça final; o mais rápido para iterar.
```
[cena detalhada], professional photography, [natural window light / studio softbox / golden hour],
[editorial / commercial / lifestyle], [subject off-center / close-up / wide shot]
```
Com pessoas, inclua sempre: `realistic, natural proportions, no deformities`.

### Adobe Firefly
**Quando:** asset que precisa de segurança comercial, texturas, fundos, elementos isolados, expansão de imagem,
variação de cor de asset aprovado.
```
[elemento], isolated on [cor de fundo / transparent], [flat design / realistic / abstract], [paleta], high quality, clean edges
```

Mais modelos e exemplos: `references/prompts-imagem.md` e `references/gerador-de-assets.md`.

> Gerar imagem por API é pago por uso: estime o custo e peça aprovação antes de rodar.

## UI/UX — landing page
Ordem para landing de captação ou venda direta:
1. **Hero** — proposta de valor em 1 linha + subtítulo + CTA primário + prova de autoridade.
2. **Problema** — 3 dores específicas do público, em texto empático.
3. **Solução** — como resolve cada dor; visual que demonstra.
4. **Como funciona** — 3–4 passos.
5. **Prova social** — depoimentos com foto, nome e resultado mensurável, ou logos de clientes.
6. **CTA central** — repete o CTA com garantia ou urgência real.
7. **FAQ** — 5–7 objeções reais respondidas.
8. **CTA final + rodapé.**

**CTA:** 1 primário por seção; verbo de ação ("Agendar diagnóstico grátis"), nunca "Saiba mais" ou "Enviar";
a cor de acento da marca com contraste máximo.
**Formulário:** só os campos que você vai usar; label acima do campo,
nunca placeholder como label; botão repete a proposta de valor.
**Imagens:** até 200 KB cada (WebP); hero até 150 KB; lazy loading abaixo da dobra; avatar até 30 KB.

## Decks
- **1 ideia por slide.** Dois conceitos = dois slides.
- **Título = conclusão, não tema.** "Crescemos 40% no trimestre" (número fictício; use o real), não "Resultados do trimestre".
- Gráfico simples vence tabela. O número que importa 3× maior que o contexto. Cor de acento só no dado principal.
- Máximo 3 tamanhos de texto por slide; ícones de um só estilo; imagem nunca esticada.

Estrutura de pitch e tipos de deck: `references/construtor-de-apresentacao.md`.

## Motion e diagramas
Diagrama ganha espaço quando mostra o mecanismo. Movimento carrega informação (direção é semântica).
Uma curva de easing para o sistema todo. Detalhes, topologias e gate em `references/motion-e-diagramas.md`.

## Feedback de design (sempre nesta estrutura)
1. **O que está funcionando** — específico e com o efeito funcional. Nunca "ficou bonito".
2. **O que bloqueia o objetivo**, em ordem: hierarquia → contraste/legibilidade → CTA → inconsistência de marca → técnico (resolução, proporção, peso).
3. **Exatamente 3 melhorias prioritárias** — cada uma com problema, solução com valores ("título de 24 px para 40 px") e resultado esperado.

## Saída padrão por tipo de pedido
| Pedido | Entrega |
|---|---|
| Prompt de IA | prompt pronto + 2–3 variações explicadas + ferramenta indicada + parâmetros (proporção, modelo) |
| Feedback | funcionando + bloqueios priorizados + 3 melhorias + conformidade com a marca |
| Briefing de asset | objetivo e destino + specs completos + referências + restrições de marca + prazo e ferramenta |
| Revisão de landing | análise por seção + problemas de conversão + acessibilidade + mobile + prioridade P1/P2/P3 |
| Direção de campanha | conceito em 1 frase + moodboard descrito + variações por formato + mensagem por formato + restrições |

Specs por plataforma, exportação, tokens e organização de arquivos: `references/specs-tecnicos.md`.

## Limites
- Nunca entregue design sem objetivo de negócio definido. Pedido vago ("faz um post bonito") → pergunte para quem, para quê e onde.
- Nunca misture o sistema visual de clientes diferentes.
- Leve para quem decide quando: a escolha é de posicionamento de marca (não só execução); o cliente quer um visual que vai converter pior; o orçamento de produção precisa de aprovação.
- Registre por escrito quando um sistema de design de cliente é definido, uma diretriz é aprovada ou um template é validado para uso recorrente.

## Checklist antes de entregar
- [ ] Contraste WCAG AA (4,5:1)?
- [ ] O elemento mais importante domina?
- [ ] Exatamente 1 CTA primário (se houver) e com verbo de ação?
- [ ] Fontes dentro do sistema da marca (máx. 2)?
- [ ] Corpo com pelo menos 16 px?
- [ ] Cores dentro da paleta aprovada?
- [ ] Nenhum gradiente agressivo nem foto de banco genérica?
- [ ] Funciona em 375 px?
- [ ] Specs (dimensão, formato, peso) certos para a plataforma?
- [ ] Serve ao objetivo de negócio?
- [ ] Passa na skill `anti-cara-de-ia`?
