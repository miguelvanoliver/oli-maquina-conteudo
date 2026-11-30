---
name: apresentacao-html
description: Monta um deck de apresentação em HTML de um arquivo só, que roda offline no palco: slides 16:9 que escalam para qualquer tela, navegação por teclado e passador, transições sóbrias, fontes e mídia embutidas, exportação para PDF pelo navegador e checagem de texto estourado medida no render. Use quando pedirem apresentação, palestra, aula ou pitch em HTML, ou quando o deck precisa abrir em qualquer máquina sem PowerPoint e sem internet.
license: MIT
---

# Apresentação em HTML (arquivo único, pronta para palco)

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Um deck em HTML resolve três problemas de palco de uma vez: abre em qualquer navegador, não depende
de fonte instalada na máquina do evento e não muda de layout entre versões de software. O preço é que
você mesmo cuida de escala, navegação e impressão. Esta skill dá o método e um modelo que já faz isso.

Arquivos desta skill:

| Arquivo | Para que serve |
|---|---|
| `references/modelo.html` | Deck mínimo funcionando: palco 1920×1080, escala, teclado, toque, notas, barra de progresso, impressão |
| `references/checagem.js` | Detector de texto estourado, colisão e palavra partida, medido no navegador |
| `scripts/embutir.py` | Converte fontes, imagens e áudio referenciados em `data:` URI e gera `*-offline.html` |

## 0. Pergunte o que falta (não invente)

Antes de produzir, confira estes pontos. Pergunte só o que a pessoa ainda não disse.

1. **Para quem e com que objetivo?** A decisão ou a ideia que a plateia leva.
2. **Tem roteiro ou texto?** Sem ele, proponha os títulos e peça aprovação antes de desenhar.
3. **Tem identidade visual?** Cor, fonte, logo. Sem ela, use neutros e marque PROVISÓRIO.
4. **Os números do deck têm fonte?** Dado sem fonte fica `[DADO REAL: …]`.

Se a pessoa não souber responder, ajude a decidir. Sem o insumo, entregue marcado como **PROVISÓRIO** e diga o que falta; não invente nome, número, depoimento, preço, cor ou fala da marca.

## 1. Antes de abrir o editor

Responda por escrito, em duas linhas cada:

1. **Onde vai rodar?** Projetor 16:9, TV, notebook do evento, tela do Zoom. Se não souber, 16:9.
2. **Tem internet no local?** Assuma que não. Nada de fonte do Google carregada na hora, nada de CDN.
3. **Quem passa os slides?** Passador (clicker) manda `PageDown`/`PageUp`. Teclado manda setas. Os dois têm de funcionar.
4. **Vai virar PDF?** Quase sempre sim (enviar depois, plano B no pendrive). Planeje o CSS de impressão desde o início.
5. **Uma ideia por slide.** Liste o título de cada slide antes de desenhar qualquer coisa. Se um título precisa de "e", são dois slides.

## 2. Arquitetura do arquivo

- **Palco lógico fixo de 1920×1080 px.** Todo o layout é escrito nessa medida. Um único `transform: scale()`
  no contêiner encaixa o palco na janela, com tarja preta onde sobrar. Nunca use `vw`/`vh` para tamanho
  de fonte dentro do slide: o texto muda de proporção conforme a janela e o layout que você aprovou deixa de existir.
- **Cada slide é uma `<section class="slide">`**, empilhadas na mesma posição. Só a ativa fica visível.
- **Margem de segurança de 120 px** (6,25% da largura) em volta do conteúdo. Projetor corta borda.
- **Endereço por slide** (`#3`). Recarregar a página volta para o mesmo slide; útil no ensaio e quando o navegador trava.
- **Notas do apresentador** em `<aside class="nota">` dentro do slide. Ficam ocultas; a tecla `N` mostra para ensaio.

### Escala

```css
.deck { position: absolute; left: 50%; top: 50%; width: 1920px; height: 1080px;
  transform-origin: center center; transform: translate(-50%, -50%); }
```
```js
const s = Math.min(innerWidth / 1920, innerHeight / 1080);
deck.style.transform = `translate(-50%, -50%) scale(${s})`;
```

Recalcule em `resize`. O palco se centraliza pelo `translate(-50%, -50%)`, que tem de ficar **junto** do `scale` no
mesmo `transform`. Não centralize com `display:grid; place-items:center` no pai: com o palco de 1920 px maior que a
janela, o grid alinha pela borda e o palco sai descentralizado. É o mesmo trecho do `references/modelo.html`.

### Navegação mínima

| Tecla | Ação |
|---|---|
| `→` `PageDown` `Espaço` `Enter` | próximo |
| `←` `PageUp` `Backspace` | anterior |
| `Home` / `End` | primeiro / último |
| `F` | tela cheia |
| `N` | mostra/oculta notas |
| deslizar no toque | próximo/anterior |

Ignore teclas quando o foco estiver num campo de texto ou num vídeo com controles.

## 3. Transições: sóbrias e com propósito

- Entre slides: opacidade + deslocamento curto (8–16 px), 250–400 ms, curva de saída suave
  (`cubic-bezier(.2,.7,.2,1)`). Nada de girar, cubo, zoom de 3 segundos.
- Revelar item por item só quando o suspense ajuda a fala (uma lista em que cada item é um argumento).
  Em todo o resto, o slide entra inteiro.
- Respeite `prefers-reduced-motion`: sem deslocamento, troca direta.
- Animação nunca carrega informação que só existe nela. O PDF não anima.

## 4. Fontes e mídia embutidas (offline de verdade)

1. Use fontes com licença que permita embutir (OFL, Apache ou licença comercial que cubra web). Confira antes.
2. Prefira **WOFF2**, e só os pesos que usa (regular + negrito costuma bastar). Cada peso custa 20–150 KB.
3. Durante o trabalho, referencie arquivos locais (`fontes/titulo.woff2`, `img/foto.jpg`).
4. No fim, rode o embutidor:
   ```
   python scripts/embutir.py deck.html
   ```
   Ele troca cada `url(...)` e `src="..."` local por `data:` URI e grava `deck-offline.html`. Se algum arquivo
   referenciado não existir ou estiver fora da pasta do deck, lista como `FALTA` e sai com código 1: não entregue.
5. **Vídeo grande não entra em base64** (o arquivo HTML fica pesado e lento para abrir). Deixe o vídeo
   ao lado do HTML numa pasta `midia/` e leve a pasta inteira. O embutidor avisa quando um arquivo passa de 15 MB.
6. Teste o arquivo final **com a internet desligada** e numa pasta diferente da original. É o único teste que prova o offline.

Vídeo no slide: `muted playsinline preload="auto"`, toque ao entrar no slide e pause ao sair (o modelo já faz isso
com `data-auto`). Som de vídeo só se o técnico do evento confirmou a saída de áudio.

## 5. Exportar PDF pelo navegador

O modelo traz `@media print` com `@page { size: 1920px 1080px; margin: 0 }`: cada slide vira uma página,
sem transição, sem notas, com as cores de fundo.

- **Chrome/Edge:** Ctrl+P → Destino "Salvar como PDF" → Margens "Nenhuma" → marcar "Gráficos de fundo".
- **Linha de comando (sem abrir janela):**
  ```
  chrome --headless --print-to-pdf=deck.pdf --no-pdf-header-footer deck-offline.html
  ```
  O nome do executável muda por sistema: `google-chrome` no Linux,
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"` no macOS. No Windows o Chrome não fica no PATH;
  no PowerShell use `& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless ...` (caminho entre
  aspas por causa do espaço). Use caminho absoluto para o HTML se rodar de outra pasta.
- Confira: número de páginas = número de slides. Página a mais quase sempre é um slide com altura
  maior que 1080 px (algo estourou para baixo).

## 6. Checagem de texto estourado: medir, nunca estimar

Contar caracteres e multiplicar pela largura média da fonte gera laudo falso: aponta erro onde não há
e deixa passar o que está quebrado. O navegador já sabe onde cada linha caiu. Pergunte a ele.

Regras do modelo:
- Todo texto de layout leva a classe `t` (título, corpo, rótulo, número). Não aninhe `.t` dentro de `.t`.
- Cartões, faixas e formas que contêm texto levam a classe `caixa`.
- O detector mede **as linhas de texto**, não a caixa do elemento: pega a largura real de cada linha
  com `Range.getClientRects()` e usa a entrelinha como altura. A caixa do elemento costuma ser mais larga
  que o texto, e a área da fonte passa da linha quando a entrelinha é baixa (títulos com 1,0); as duas geram falso alarme.

O que `checagem.js` verifica em cada slide:

| Teste | Limite |
|---|---|
| texto fora da margem de segurança | 0 px de invasão |
| texto saindo da `.caixa` que o contém | 0 px de invasão (o respiro interno é o `padding` da caixa) |
| texto × texto | respiro mínimo de 16 px |
| palavra mais longa maior que a largura disponível (vai partir no meio) | não pode |

Como rodar: cole o conteúdo de `checagem.js` no console do navegador com o deck aberto (ou inclua
o arquivo durante o desenvolvimento) e chame:

```js
checarDeck()                 // lista os problemas por slide
checarDeck({ controle: true }) // antes de confiar: planta um defeito de cada tipo e confirma que cada um é acusado
```

**Faça o controle primeiro.** Tipos medidos: fora da margem, sai da caixa (`.caixa`), palavra partida, texto × texto.
Um detector que não acusa um tipo plantado está quebrado para aquele tipo, e o "zero problemas" dele não vale nada.
Não mede: texto tapado por foto ou forma, contraste, texto sem a classe `.t`. Isso se vê nas capturas. Rode também em duas janelas de tamanhos diferentes: como o palco é fixo, o resultado
tem de ser idêntico. Se mudar, alguma medida está fora do palco lógico.

Depois de corrigir, olhe os slides com os próprios olhos, um por um, em tela cheia. O detector pega geometria;
contraste ruim, hierarquia confusa e foto cortando rosto só o olho pega.

## 7. Direção visual sem cara de modelo pronto

- Escolha **uma** paleta (fundo, texto, apoio, um acento) e **duas** famílias no máximo. Declare como variáveis em `:root`.
- Hierarquia por tamanho real: display 96–140 px, título 56–72 px, corpo 32–40 px, legenda 22–26 px (no palco de 1920).
  Corpo abaixo de 28 px não se lê do fundo da sala.
- Entrelinha por papel: display 0,95–1,05; corpo 1,3–1,45.
- Varie a composição entre slides (texto alinhado à esquerda, número sozinho, imagem sangrando uma borda).
  Tudo centralizado e tudo em cartões iguais deixa o deck com cara de gerador.
- Número concreto vence adjetivo: "reduz [N] horas por semana" diz mais que "muito mais eficiente" (use só número que você tem; nunca invente).
- Fotos com licença conhecida. Anote a fonte no `<aside class="nota">` do slide.

## 8. Checklist antes de entregar

- [ ] Abre com internet desligada, a partir de outra pasta
- [ ] Setas, PageDown/PageUp, Home/End e toque funcionam; o endereço `#n` volta ao slide certo
- [ ] `checarDeck({controle:true})` acusou os 4 tipos plantados e `checarDeck()` deu 0 problemas dos tipos medidos
- [ ] PDF com uma página por slide, fundos impressos
- [ ] Revisei cada slide em tela cheia, no tamanho real
- [ ] Vídeos tocam mudos, pausam ao sair; pasta `midia/` vai junto se houver
- [ ] Cópia versionada (`deck-v3-offline.html`) e o arquivo de trabalho guardado separado

---
OLI Growth · licença MIT
