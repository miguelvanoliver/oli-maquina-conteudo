---
name: carrossel
description: "Carrosséis de Instagram (e LinkedIn) com a identidade da sua marca: sistema visual fixo, diagramação editorial, variação entre slides e exportação HTML→PNG 1080×1350. Use quando for criar carrossel, slides de Instagram, post em sequência, listicle visual ou tutorial em slides."
license: MIT
---

# Carrossel — identidade fixa, diagramação editorial

Esta skill define **o sistema visual** que todo carrossel da marca segue e o fluxo para gerar os slides.
O gerador em si é simples: cada slide é um HTML renderizado em PNG (Playwright ou Chrome headless) no
formato 1080×1350.

Antes de começar, tenha em mãos:
- `[SUA MARCA]` e o `@handle`
- `[PALETA DA MARCA]` (fundo, acento, acento secundário, texto)
- `[FONTE DE TÍTULO]` e `[FONTE DE CORPO]`
- o símbolo ou assinatura visual da marca, se houver
- a revisão de texto da marca (skill `voz-da-marca`, se instalada)

## 1. O sistema visual (preencha uma vez, use sempre)

| Item | Regra | Seu valor |
|---|---|---|
| **Fundo** | uma cor-base escura ou clara, fixa | `[COR DE FUNDO]` |
| **Acento** | a cor da marca é luz e destaque, não fundo de tudo | `[ACENTO]` |
| **Acento secundário** | só como mancha de luz secundária | `[ACENTO 2]` |
| **Título** | fonte com personalidade, tracking apertado; a 2ª frase do título na cor de acento (ex.: "Frase. *Frase dois.*"), **nunca em cinza** | `[FONTE DE TÍTULO]` |
| **Corpo** | fonte de leitura | `[FONTE DE CORPO]` |
| **Luz** | um brilho desfocado (blur ~100 px) da cor de acento atrás do assunto + no máximo 1 mancha do acento secundário | — |
| **Palavra gigante vazada** | atrás do assunto na capa (contorno, sem preenchimento) | — |
| **Assinatura** | o símbolo da marca, no máximo um por slide, na coluna livre, alternando o lado; nunca embaixo do texto | — |
| **Vidro** | no máximo uma placa de vidro por carrossel, sobre foto real | — |

### Diagramação editorial, nunca grade de cards
Quatro layouts cobrem quase tudo:
- **capa** — gancho grande, palavra vazada atrás, marca presente.
- **linha** — uma frase forte e uma linha de apoio, muito espaço negativo.
- **vidro** — a placa de vidro sobre foto real, texto dentro da placa.
- **fecho** — CTA + marca.

Texto de 8 a 15 palavras por slide (teto de 40). Uma ideia por slide.

### Anti-IA (vence qualquer outra regra em conflito)
- Sem eyebrow no topo e sem paginação "01 / 05".
- No máximo 1 rótulo em caixa alta por peça.
- Marca só na capa e no fecho.
- Alterne slides escuros com imagem real: brilho em 100% das peças é sinal de gerador.
- Olhe cada PNG antes de entregar.
- Passe a skill `anti-cara-de-ia`.

Nada é publicado sem aprovação de quem responde pela marca.

## 2. Princípios de diagramação para social
1. **Vertical primeiro** — 1080×1350 (4:5) ocupa mais tela que o quadrado.
2. **Hierarquia ousada** — títulos grandes; a mensagem se entende num relance, mesmo com a pessoa distraída.
3. **Carrossel contínuo** — um slide puxa o próximo (um elemento de fundo que desliza de posição entre slides);
   texto curto e escaneável. Um indicador discreto de arraste ajuda no swipe.
4. **Contraste inteligente** — alternar claro e escuro; texto sempre com contraste alto em qualquer brilho de tela.
5. **Respiro** — UM elemento principal por slide, muito espaço negativo.

## 3. Variação obrigatória entre slides
Um carrossel NUNCA repete o mesmo layout e a mesma cor em todos os slides.
- **Alterne o fundo:** escuro / claro / imagem / gradiente. Nunca 5 slides iguais.
- **Alterne a posição** da placa, da luz e do elemento de fundo: cada slide parece diferente e o conjunto continua coeso.
- **A paleta se adapta ao fundo:** fundo escuro → texto, logo e indicador claros; fundo claro → texto, logo e
  indicador escuros ou na cor da marca. Mantenha dois dicionários de cor (`ESCURO`, `CLARO`) no gerador.
- **Título:** no máximo 3 linhas. **Subtítulo:** peso leve, embaixo do título.
- **Indicador de arraste:** muda de cor com o fundo e some no último slide.

## 4. Placa de vidro (CSS de referência)
Cantos assimétricos dão personalidade e abrem espaço para o subtítulo no canto maior:
```css
.vidro {
  border-radius: 43px 43px 215px 43px;      /* canto inferior direito maior */
  background: rgba(255,255,255,.12);
  backdrop-filter: blur(22px) saturate(170%);
  border: 1px solid rgba(255,255,255,.22);
  padding: 56px 60px;
}
```
Vidro só funciona sobre algo com textura (foto real, fundo com forma). Sobre cor chapada vira um retângulo cinza.

## 5. Fundos abstratos em código (sem imagem salva)
Gere o fundo em SVG com `feTurbulence + feDisplacementMap`: cria formas fluidas orgânicas, não só desfoque.
Varie o `seed` por slide para mudar a forma: continuidade sem repetição.

```html
<svg width="1080" height="1350" viewBox="0 0 1080 1350">
  <defs>
    <filter id="liquido">
      <feTurbulence type="fractalNoise" baseFrequency="0.004" numOctaves="3" seed="7"/>
      <feDisplacementMap in="SourceGraphic" scale="220"/>
      <feGaussianBlur stdDeviation="30"/>
    </filter>
  </defs>
  <rect width="1080" height="1350" fill="[COR DE FUNDO]"/>
  <ellipse cx="640" cy="520" rx="380" ry="300" fill="[ACENTO]" filter="url(#liquido)" opacity=".85"/>
</svg>
```
Quatro estilos que cobrem quase tudo: **líquido** (cor viva + forma clara), **claro minimal** (fundo claro +
forma suave), **escuro com luz** (fundo profundo + curvas de luz), **mesh** (malha de tons da marca + forma).

## 6. Arquétipos de carrossel
1. **Fundo abstrato + vidro** → conteúdo sem foto (default para listicle e conteúdo educativo).
2. **Foto real + vidro** → quando existe foto aprovada da pessoa ou do produto. Use um asset já aprovado;
   não gere imagem nova dentro do fluxo de carrossel (isso é trabalho da skill `key-visual`).
3. **Claro minimalista** → capa ou CTA com muito espaço negativo e título forte.

## 7. Sequências que funcionam
- **Listicle (5–10):** "X erros", "X ferramentas".
- **Tutorial (7):** como fazer Y, passo a passo.
- **Comparação (5):** A vs B, antes vs depois.

## 8. Fluxo de produção
1. Escreva o roteiro: um título por slide, 8–15 palavras, uma ideia cada. Revise o texto com a voz da marca.
2. Escolha o arquétipo e o layout de cada slide (capa, linha, vidro, fecho) e planeje a alternância de fundo.
3. Monte um `carrossel.json` com os slides (`layout`, `titulo`, `subtitulo`, `fundo`, `seed`, `imagem`).
4. Renderize cada slide em HTML → PNG 1080×1350 (Playwright: `page.set_viewport_size({"width":1080,"height":1350})`
   e `page.screenshot(path=...)`). Se precisar de capa ou thumbnail em outro tamanho, gere no mesmo fluxo.
5. Olhe cada PNG. Confira: texto colado em borda, sobreposição, contraste, variação entre slides.
6. Salve em `[PASTA DO PROJETO]/posts/<id>/slide_N.png` com um preview HTML junto e aguarde aprovação.

## Símbolo animado (opcional)
Se a marca tem um símbolo animado (um orbe, um mascote), use-o como assinatura: um por slide no máximo,
coerente com o assunto do slide, nunca com texto por cima do núcleo e sempre na proporção original.
