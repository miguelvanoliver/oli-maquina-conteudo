---
name: direcao-de-arte-de-site
description: Define a direção de arte de um site, landing ou app antes e durante a construção — pesquisa de referências traduzida em atributos, uma direção comprometida (paleta com papéis, tipografia com escala, grid, ritmo, tratamento de imagem), hierarquia, remoção dos vícios de layout gerado por IA e o loop de olhar o render e corrigir com medição no navegador (Playwright). Use quando pedirem "o site está com cara de template", "define o visual da landing", "direção de arte", "deixa com cara de estúdio", ou antes de codar uma página nova de [SUA MARCA]. Não use para ajuste pontual de CSS nem para animação (veja animacao-de-site e revisao-de-animacao).
license: MIT
---

# Direção de arte de site

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Quando uma página tem cara de template, a causa costuma ser **falta de decisão**: cada escolha ficou no padrão da ferramenta. Esta skill força as decisões, registra cada uma num arquivo e confere o resultado no render, medindo.

Tudo local e gratuito. Se em algum momento for usar geração de imagem ou banco de imagens pago, estime o custo e peça aprovação antes.

## 0. Pergunte o que falta (não invente)

Antes de produzir, confira estes pontos. Pergunte só o que a pessoa ainda não disse.

1. **O que o site tem de fazer?** Uma ação principal (comprar, agendar, pedir orçamento, ler).
2. **Já existe marca?** Nome, logo, cor, fonte, fotos próprias. O que existir manda; o resto se propõe e se aprova.
3. **Quais referências a pessoa gosta e por quê?** Link ou print, com a fonte de cada uma.
4. **Tem texto real?** Sem ele, use `[TEXTO]` marcado; nada de depoimento, número ou logo de cliente inventado.

Se a pessoa não souber responder, ajude a decidir. Sem o insumo, entregue marcado como **PROVISÓRIO** e diga o que falta; não invente nome, número, depoimento, preço, cor ou fala da marca.

## Fluxo
1. Brief curto
2. Referências → atributos
3. Uma direção, escrita
4. Tokens no código
5. Hierarquia por seção
6. Varredura de vícios
7. Loop: renderizar, medir, corrigir
8. Entrega

## 1. Brief curto (5 linhas, nada mais)
- **Quem chega** na página e de onde (anúncio, busca, indicação).
- **A mensagem que fica:** uma frase que quem sai da página deveria conseguir repetir.
- **A ação** que conta como sucesso.
- **Três palavras de tom** que [SUA MARCA] quer passar. Elas não entram no design assim; viram atributos no passo 2.
- **Restrições reais:** fontes licenciadas, fotos que existem, cor que já está registrada, prazo.

Se o brief não fecha, pare e pergunte. Direção de arte sem mensagem vira decoração.

## 2. Referências traduzidas em atributos
"Gostei desse site" não ajuda ninguém a construir. O que serve é o atributo que você consegue copiar como decisão.

**Onde buscar (gratuito):** galerias de sites premiados, sites de estúdios e de marcas fora do seu setor, revistas e livros impressos, cartazes, embalagens, sinalização de museus e aeroportos, capas de disco. Fuja de referências do próprio setor: elas trazem o mesmo padrão que você quer evitar.

**Colete de 8 a 12** e anote cada uma nesta tabela:

| Referência | O que chama atenção | Atributo concreto | Decisão para nós |
|---|---|---|---|
| ref-03 | títulos enormes e muito ar | título a ~9 vw, margem lateral de 1/12 da largura, só 2 tamanhos de texto | adotar escala com salto grande entre título e corpo |
| ref-07 | fotos parecem de revista | luz lateral, fundo neutro, corte apertado no produto, sem sombra artificial | briefar as fotos assim; descartar bancos genéricos |

Atributos bons são mensuráveis ou descritíveis sem adjetivo: tamanho, proporção, distância, peso, número de cores, tipo de luz, ângulo, textura. "Moderno", "clean" e "premium" não são atributos.

Descreva por atributo, nunca pelo nome de um designer, estúdio ou marca famosa. Copiar assinatura de terceiro é risco legal e entrega o mesmo resultado que todo mundo já fez.

## 3. Uma direção, escrita
Escolha **uma** direção e escreva-a em `[PASTA DO PROJETO]/direcao-de-arte.md`. Uma direção comprometida é um conjunto pequeno de regras que valem para a página inteira. Duas direções misturadas leem como indecisão.

Ficha mínima:

**Frase de direção.** Uma linha que alguém de fora entenderia. Ex.: "Página de jornal de domingo: muito texto bem composto, uma foto forte por seção, uma cor só para ação."

**Cor, por papel.** Defina o papel antes do valor:
- fundo (1, às vezes 2 tons)
- texto principal e texto secundário
- acento de ação (botão, link): uma cor, usada pouco
- apoio (linhas, superfícies de cartão)
- estados (erro, sucesso) só se houver formulário

Regra de proporção: o acento ocupa uma fração pequena da tela. Se tudo é destaque, nada é. Confirme contraste (texto normal ≥ 4,5:1; texto grande ≥ 3:1).

**Tipografia.**
- No máximo duas famílias (uma para títulos, outra para texto) ou uma família com pesos bem diferentes.
- Escala com razão definida (ex.: 1,25 para interface densa; 1,5 ou mais para página editorial). Anote os 5 ou 6 tamanhos e não invente outros.
- Entrelinha: títulos 1,0–1,15; corpo 1,45–1,6.
- Linha de leitura com 45 a 75 caracteres.
- Corpo no celular nunca abaixo de 16 px.
- Licença da fonte confirmada para web (Google Fonts, Fontshare e similares são livres; confira mesmo assim).

**Grid e margens.** Número de colunas, largura máxima do conteúdo, margem lateral no celular e no desktop, espaço entre colunas. Decida também **onde o grid é quebrado de propósito** (uma imagem que sangra, um título que atravessa colunas). Quebra planejada dá vida; quebra acidental parece erro.

**Ritmo vertical.** Uma escala de espaçamento (ex.: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 px) e a regra de uso: espaço entre seções bem maior que dentro delas, e **variado** entre seções conforme o peso do conteúdo. Mesmo espaço entre todos os blocos achata a leitura.

**Imagem.** Tipo (foto, ilustração, 3D, só tipografia), luz, enquadramento, cor, origem e licença. Uma página com fotos de três estilos diferentes parece montagem.

**Detalhe de assinatura.** Um elemento recorrente e pequeno que só [SUA MARCA] usa: um tipo de filete, um jeito de numerar seções, um corte de canto, uma legenda sempre no mesmo lugar. Um. Mais que isso vira ruído.

**Movimento.** Uma linha só ("entradas curtas e secas; nada se move sem propósito") e o detalhamento na skill `revisao-de-animacao`.

## 4. Tokens no código
Transforme a ficha em variáveis antes de construir qualquer seção. Assim a direção sobrevive a quem mexer depois.
```css
:root {
  /* cor por papel */
  --fundo: [COR-FUNDO];  --texto: [COR-TEXTO];  --texto-2: [COR-TEXTO-2];
  --acento: [COR-ACENTO]; --linha: [COR-LINHA];
  /* tipografia */
  --fonte-titulo: "Nome Da Fonte Display", serif;
  --fonte-texto: "Nome Da Fonte Texto", sans-serif;
  --t-1: clamp(3rem, 8vw, 7.5rem); --t-2: clamp(2rem, 4vw, 3.5rem);
  --t-3: 1.5rem; --t-corpo: 1.0625rem; --t-nota: 0.875rem;
  /* espaço */
  --e-1: 8px; --e-2: 16px; --e-3: 24px; --e-4: 48px; --e-5: 96px; --e-6: 160px;
  --largura: 1240px; --margem: clamp(20px, 5vw, 80px);
}
```
Os valores acima ilustram o formato. Os de verdade saem da sua ficha.

## 5. Hierarquia, seção por seção
Para cada seção, responda antes de diagramar:
1. **O que se lê primeiro, segundo e terceiro?** Três níveis bastam.
2. **Qual é o único ponto focal?** Uma seção com dois focos tem nenhum.
3. **O salto de escala entre o nível 1 e o 2 é visível de longe?** Teste de apertar os olhos: desfoque a captura (ou afaste-se da tela). O que ainda aparece é a hierarquia real.
4. **A seção tem uma forma diferente da anterior?** Alternar composição (texto largo, imagem dominante, lista densa, citação isolada) dá ritmo. Repetir o mesmo bloco cinco vezes vira catálogo.

## 6. Varredura de vícios de layout gerado
Passe a lista da skill irmã `anti-cara-de-ia`. Os mais comuns em site, para conferir já:
- Toda seção na mesma fórmula: título central, parágrafo curto, três cartões lado a lado.
- O mesmo arredondamento, a mesma sombra e o mesmo espaçamento em todos os componentes.
- Fundo em degradê sem função, só para "não ficar vazio".
- Ícone de biblioteca no lugar de imagem ou dado real.
- Texto vago no lugar de fato: "solução completa", "experiência única". Troque por número, prazo, nome de coisa.
- Rótulo pequeno em caixa alta em cima de todo título.
- Tudo centralizado do começo ao fim.
- Emoji fazendo papel de ícone de seção.

Para cada vício encontrado, corrija mudando uma decisão da ficha do passo 3. Enfeite novo por cima só esconde o vício.

## 7. Loop: renderizar, medir, corrigir
Olhar o código não mostra a página. Estimar quebra de linha pela quantidade de letras erra. A verdade está no render.

**Ciclo (repita até passar):**
1. Suba a página localmente.
2. Capture desktop (1440 × 900) e celular (390 × 844), página inteira.
3. **Olhe as capturas** contra a ficha: hierarquia, ritmo, vícios.
4. **Meça** com o script de `references/medir-no-render.md`: rolagem horizontal, texto saindo da caixa, texto sobre texto, linha longa demais, fonte pequena no celular, alvo de toque pequeno, fonte que não carregou, imagem distorcida.
5. Corrija **um ponto por vez**, na ficha ou nos tokens quando for sistêmico.
6. Capture de novo e compare com a anterior.

**Controle do instrumento:** antes de confiar num "zero problemas", injete um defeito conhecido (ex.: um título com `white-space: nowrap` largo demais) e confirme que o script acusa. Detector que nunca acusa pode estar quebrado.

Ferramentas: Playwright (gratuito; `npx playwright install chromium` baixa o navegador uma vez, ~150 MB) ou o navegador que o agente já controla. As duas servem; o importante é medir no navegador.

## 8. Entrega
- `direcao-de-arte.md` com a ficha preenchida e a tabela de referências.
- Tokens no CSS do projeto.
- Capturas finais desktop e celular.
- Relatório da medição: o que passou, o que ficou de fora e por quê.
- Uma frase dizendo **o que foi verificado** (render, medição) e **o que só uma pessoa pode julgar** (se a página "parece" [SUA MARCA]).

## Skills irmãs do kit
- `anti-cara-de-ia` — lista completa de sinais de produção automática e como removê-los.
- `imagem-para-codigo` — prototipar a tela como imagem antes do código e replicar por camadas.
- `direcao-de-design` — sistema visual de marca além do site.
- `revisao-de-animacao` e `animacao-de-site` — movimento.

---
Autoria: OLI Growth · Licença MIT
