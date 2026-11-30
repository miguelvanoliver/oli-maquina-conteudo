---
name: figura-tecnica
description: Desenha figura técnica isométrica em SVG para explicar como um sistema funciona (arquitetura, fluxo, processo, produto por dentro), pronta para landing page, post, aula ou PDF. Cobre projeção isométrica (ângulos e matriz), ordem de desenho, camadas, sombreamento em três tons, rótulos com linha-guia, legenda, destaque ao passar o mouse ou focar com teclado, acessibilidade (title/desc) e exportação para PNG e PDF. Use quando pedirem diagrama isométrico, ilustração técnica, "mostra como funciona por dentro" ou figura explicativa em SVG.
license: MIT
---

# Figura técnica isométrica em SVG

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Uma figura isométrica mostra três lados de uma coisa ao mesmo tempo, sem perspectiva: medidas iguais
continuam iguais em qualquer ponto do desenho. Por isso ela explica sistema melhor que um fluxograma
plano quando a pergunta é "o que fica em cima de quê" ou "o que passa por onde".

Arquivos:

| Arquivo | Para que serve |
|---|---|
| `scripts/iso.py` | Gera a figura a partir de uma lista de caixas 3D: faces, tons, ordem de desenho, rótulos, legenda, destaque. Enquadra sozinho |
| `scripts/checar_svg.py` | Confere no render: texto fora do quadro, texto × texto, texto × peça, linha-guia × peça (`--controle` prova que acusa) |
| `scripts/exportar.py` | SVG → PNG em alta (2×) e PDF de uma página, com o Chrome/Edge instalado |
| `references/exemplo.svg` | Figura de exemplo gerada pelo `iso.py` (base + entrada → processamento → saída) |

### Como usar o `iso.py`
Não edite o script: descreva a cena num JSON.
```
python scripts/iso.py --modelo-json > cena.json      # ponto de partida
python scripts/iso.py --cena cena.json --saida figura.svg
python scripts/checar_svg.py figura.svg              # 0 problemas dos tipos medidos, ou a lista
```
- `textos`: `idioma` (vai no `lang` do SVG), `titulo`, `subtitulo`, `desc` e `legenda`. **Escreva tudo no idioma de
  quem vai ler**; a legenda de exemplo está em português.
- `caixas`: a primeira é a base. Cada uma tem `id`, posição `x y z`, tamanho `w d h`, `material` (`estrutura`, `ativo`,
  `dado`), `rotulo`, `detalhe`, `lado` (`esq`, `dir` ou `auto`) e `ponto` opcional (âncora 3D da linha-guia).
- `fluxo`: setas no piso, cada uma `[[x, y, z], [x, y, z]]`.
- Enquadramento: a escala e a origem saem da caixa que envolve a cena; as colunas de rótulo ficam fora do desenho;
  rótulo longo quebra em linhas; a altura cresce para caber tudo. Controles no topo do script: `LARG`, `MARGEM`,
  `ESCALA_MAX`, `COL_TEXTO_MAX`. Se a escala cair abaixo de 0,35, o script avisa: divida a figura.
- O `iso.py` avisa quando uma linha-guia atravessa outra peça. Resolva mudando `lado` ou `ponto` daquela peça.
- Os comandos rodam igual no bash e no PowerShell; caminho com espaço vai entre aspas.

## 1. Antes de desenhar: o roteiro da figura

Escreva em uma frase **o que a figura tem de fazer o leitor entender**. Depois liste:

1. As **peças** (no máximo 7; acima disso, divida em duas figuras ou agrupe).
2. O que **fica sobre** o quê (empilhamento) e o que **passa** de uma peça para outra (fluxo).
3. A **peça principal**: ela recebe a cor de destaque; o resto fica em neutros.
4. Onde vai ser vista: no celular, rótulo abaixo de 14 px some. Em PDF A4, a figura ocupa no máximo a largura útil (~170 mm).

## 2. A projeção

Isometria verdadeira: os eixos x e y descem 30° em relação à horizontal, z sobe na vertical.
Para um ponto do mundo (x, y, z), com o eixo y do SVG apontando para baixo:

```
X = (x − y) · cos30°          cos30° ≈ 0,8660
Y = (x + y) · sen30° − z      sen30° = 0,5
```

Some a origem (onde o ponto 0,0,0 cai na tela) e multiplique por uma escala. Tudo o que você desenha
passa por essa função; nada de coordenada de tela digitada à mão.

### As três faces como matriz SVG

Para desenhar um plano (um texto, um ícone, uma grade) **deitado** numa face, use `transform="matrix(a b c d e f)"`,
que leva o ponto local (u, v) para (a·u + c·v + e, b·u + d·v + f):

| Face | Eixos locais | `matrix(...)` |
|---|---|---|
| topo (z constante) | u = x, v = y | `matrix(0.866 0.5 -0.866 0.5 e f)` |
| esquerda (y constante) | u = x, v = −z | `matrix(0.866 0.5 0 1 e f)` |
| direita (x constante) | u = −y, v = −z | `matrix(0.866 -0.5 0 1 e f)` |

`e, f` = posição na tela do canto de origem da face. Um texto escrito com essa matriz fica "pintado" na face.
Use para etiquetas curtas na própria peça; o rótulo explicativo vai fora (seção 5).

Variante **2:1** (dimétrica de pixel, ~26,57°): `X = (x − y)`, `Y = (x + y)/2 − z`. As diagonais ficam nítidas em
telas de baixa resolução e em pixel art. Não misture as duas numa mesma figura.

## 3. Ordem de desenho (quem tapa quem)

SVG desenha na ordem do arquivo: o que vem depois fica por cima. Na vista isométrica padrão, o leitor olha
de +x e +y; quanto maior `x + y`, mais perto ele está.

- Ordene as caixas pelo `x + y` do centro, depois por `z`. Desenhe da menor para a maior.
- Em cada caixa, só três faces aparecem: topo, esquerda (y máximo) e direita (x máximo). As outras três nunca são desenhadas.
- Isso funciona para caixas que não se atravessam. Peça comprida que passa por trás e pela frente de outra:
  corte em duas caixas.
- Setas e trilhas no chão: desenhe depois da base e antes das peças, e posicione **na frente** das faces
  (y maior que a face da frente), senão a ponta da seta some atrás da peça seguinte.
- **Confira no render.** Se uma âncora de rótulo ou ponta de seta cair numa face que está escondida, mude o ponto
  (no `iso.py`, o campo `ponto` da caixa define a âncora em 3D).

## 4. Tons, camadas e estilo

- **Três tons por material**, com luz vindo de cima à esquerda: topo claro, face esquerda meio-tom, face direita
  escura. Contorno um degrau mais escuro que a face mais escura, 1–1,5 px, cantos arredondados (`stroke-linejoin="round"`).
- **Um acento** para a peça principal; neutros para o resto. Fluxo numa cor própria, igual na legenda.
- Camadas como grupos nomeados: `camada-desenho`, `camada-rotulos`, `camada-legenda`. Facilita editar, animar e esconder no export.
- Fundo liso e claro (ou transparente para sobrepor em página). Sem degradê decorativo, sem sombra projetada borrada:
  a sombra já está nos tons das faces.
- Fonte do sistema ou uma fonte de [SUA MARCA] com licença para uso em web e PDF.

## 5. Rótulos com linha-guia

- Rótulos ficam **fora do desenho**, em duas colunas (esquerda e direita), alinhados à mesma borda.
- Cada rótulo: nome em negrito + uma linha curta do que a peça faz. Nada de parágrafo dentro da figura.
- Linha-guia: ponto na peça (raio 3–4 px) → segmento vertical → segmento horizontal até a coluna. Mesma cor e espessura para todas.
- Em cada coluna, ordene pela altura da âncora e empurre para baixo o rótulo que encostaria no anterior. Isso evita
  cruzamento **entre linhas-guia**; não impede a linha de passar por cima de outra peça. Esse caso o `iso.py` avisa e
  o `checar_svg.py` acusa: troque o `lado` ou desça o `ponto` para uma face que fique fora do caminho.
- Âncora sempre numa face **visível** da peça.

## 6. Legenda

Uma linha embaixo, com uma amostra de cada código usado: cor de destaque ("parte que transforma"), cor neutra,
símbolo de fluxo. Se a figura só tem um código, dispense a legenda.

## 7. Interatividade simples

O `iso.py` liga peça e rótulo pelo mesmo `data-parte`. Ao passar o mouse na peça ou no rótulo, ou ao focar a peça com
Tab (o rótulo não recebe foco, para o Tab não passar duas vezes pela mesma coisa), o resto esmaece:

```css
svg:has([data-parte="b"]:hover, [data-parte="b"]:focus-visible) .parte:not([data-parte="b"]) { filter: grayscale(1) contrast(.35) brightness(1.6); }
svg:has([data-parte="b"]:hover, [data-parte="b"]:focus-visible) .rotulo:not([data-parte="b"]) { opacity: .3; }
```

- Esmaeça peças por **filtro**, não por opacidade: peça translúcida mostra o que está atrás e a figura perde a leitura de profundidade.
- Cada peça com rótulo tem `tabindex="0"` e `aria-label` próprio; o foco ganha contorno escuro.
- Transição curta (150–200 ms) e desligada em `prefers-reduced-motion`.
- Só funciona com o SVG **inline** no HTML (ou aberto direto no navegador). Dentro de `<img>`, a figura é estática;
  nesse caso a informação toda precisa estar visível sem interação.

## 8. Acessibilidade

- `<title>` (nome curto) e `<desc>` (o que a figura mostra, em uma ou duas frases, com o fluxo em palavras), ligados por
  `aria-labelledby` na raiz.
- Figura estática: `role="img"` na raiz. Interativa: `role="group"` na raiz e `role="img"` + `aria-label` em cada peça focável.
- Texto real (`<text>`), não convertido em contorno, na versão web: lê em leitor de tela e é buscável.
- Contraste do texto ≥ 4,5:1 sobre o fundo. Cor nunca é o único código: a legenda diz o que cada cor significa.

## 9. Exportar

```
python scripts/exportar.py figura.svg --escala 2
```

Gera `figura.png` (o dobro dos pixels do viewBox, bom para post e slide) e `figura.pdf` com uma página do tamanho exato.

Outras rotas, se preferir:
- **Inkscape:** `inkscape figura.svg --export-type=png --export-width=2400` e `--export-type=pdf`. Para PDF de gráfica,
  converta texto em contorno numa **cópia** (`--export-text-to-path`).
- **rsvg-convert:** `rsvg-convert -w 2400 figura.svg -o figura.png` (não executa CSS `:has`, o que é ok para imagem estática).

Por destino: landing page → SVG inline (mantém interação); post → PNG 2×; aula/slide → PNG 2× ou SVG direto;
PDF → o PDF exportado ou o SVG inserido no editor de documento.

## 10. Checklist antes de entregar

- [ ] A frase do roteiro se confirma olhando só a figura
- [ ] Nenhuma ponta de seta ou âncora escondida atrás de peça
- [ ] `checar_svg.py --controle` passou nesta máquina e `checar_svg.py figura.svg` deu 0 problemas dos tipos medidos
- [ ] Título, subtítulo, desc e legenda no idioma de quem vai ler
- [ ] Três tons por material, luz consistente, um acento só
- [ ] `<title>` e `<desc>` preenchidos; Tab percorre as peças com contorno visível
- [ ] SVG abre sem erro (parse XML) e o PNG/PDF exportado foi conferido

---
OLI Growth · licença MIT
