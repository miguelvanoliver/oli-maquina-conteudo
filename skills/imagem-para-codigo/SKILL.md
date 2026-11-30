---
name: imagem-para-codigo
description: "Replica uma tela fiel em HTML+CSS a partir de uma IMAGEM (print, mockup, referência ou protótipo gerado), sem cara de IA, em 5 camadas com aprovação a cada uma: wireframe, fundo, componentes, assets, tipografia. Use para recriar tela a partir de imagem, converter screenshot em HTML/CSS, replicar design de referência, prototipar UI antes de codar ou construir landing/site/app a partir de uma referência visual."
license: MIT
---

# Imagem para código — tela fiel, em camadas

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

**Por que existe:** quando a IA vai de prompt direto para código, ela cai no default (o "vício em padrão").
O antídoto é **prompt → IMAGEM → código** e replicar em camadas com revisão. Imagem→código de uma vez só
sai ruim até nos melhores modelos.

Esta skill é a execução prática da skill `anti-cara-de-ia`. Leia-a antes de começar.

> Gerar imagem ou asset por API paga (geradores de imagem) tem custo: estime e peça aprovação antes.
> Para prototipar a tela como imagem, ferramentas de imagem→UI também servem.

## Dois modos
- **Já tenho a referência** (print, mockup, site a replicar) → vá direto ao Gate 1.
- **Quero criar do zero** → primeiro **prototipe a tela como IMAGEM** (gerador de imagem ou ferramenta
  de imagem→UI), com a criatividade solta, fora da amarra do HTML. Aprove a imagem e só então replique.

## O pipeline de 5 gates
Cada gate termina com uma pausa. **Não avance sem o "ok" de quem pediu.**

**Gate 1 — Wireframe + plano.** Analise a imagem e gere um **wireframe** (SVG ou ASCII) só com o
esqueleto: textos, componentes, blocos, grid. Escreva o plano do que cada camada vai fazer.
→ PARE. O wireframe é aprovado antes de qualquer código.

**Gate 2 — Fundo.** Construa só a camada de fundo: cor, gradiente, imagem ou textura de base, e o `:root`
com as custom properties (`[PALETA DA MARCA]`, nunca a paleta default de assistente de IA). Compare com
a referência.
→ PARE. Aprovação.

**Gate 3 — Estrutura + componentes.** Cards, seções, layout, **tipografia estrutural** (hierarquia real,
não a mesma fonte em tudo). Espaçamento e ritmo variam por intenção: nada de raio igual em tudo.
→ PARE. Aprovação.

**Gate 4 — Assets.** Ícones e imagens (gerar por API só depois do "sim" de custo) e recortes da
referência quando fizer sentido. Opcional, conforme o plano.
→ PARE. Aprovação.

**Gate 5 — Integração + tipografia fina + física da marca.** Feche a tipografia (fonte da marca,
tracking, escala), aplique a marca tecida e o movimento real, se houver (biblioteca de animação com
easing definido, não CSS cru). **Screenshot final lado a lado com a referência.**
→ Entrega.

## Regras de saída
- **Sem framework, bundler, Tailwind nem CDN** — HTML + CSS + JS puros. Todo o CSS em `assets/styles.css`
  (zero estilo inline). Custom properties no `:root`. Caminhos **relativos**. O arquivo abre direto no navegador.
- Estrutura de pastas:
  ```
  design-systems/<slug>/
    reference.[ext]          # a imagem de referência
    wireframe.(svg|txt)
    index.html
    assets/styles.css
    assets/app.js            # só se precisar
    assets/crops/            # recortes da referência
  ```

## Como comparar com a referência (gate 5)
Tire screenshot do `index.html` no mesmo tamanho da referência (Playwright, Chrome headless ou o
navegador) e coloque os dois lado a lado. Olhe nesta ordem: posição dos blocos, proporções, cor,
tipografia, detalhes. Corrija a camada onde está o desvio, não a última que você mexeu.

## Gate mental (antes de entregar)
- [ ] Fiz o wireframe e ele foi aprovado ANTES de codar?
- [ ] Construí em camadas, com "ok" em cada gate?
- [ ] A paleta é da marca, não o default de IA?
- [ ] Hierarquia e ritmo reais, não grade uniforme?
- [ ] O screenshot final bate com a referência?
- [ ] Passa na `anti-cara-de-ia`?
