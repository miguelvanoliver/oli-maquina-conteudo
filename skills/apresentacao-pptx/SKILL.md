---
name: apresentacao-pptx
description: Gera decks de PowerPoint (.pptx) por código com python-pptx, com layout que não quebra quando o arquivo é aberto. Cobre grade em pontos e unidades (pt, EMU), autoajuste desligado com caixas de tamanho explícito, tipografia por papel, imagem em cover sem distorcer, auditoria do arquivo, render em PNG para conferência e cópias versionadas. Use quando pedirem apresentação, slides ou deck em .pptx, quando o deck precisa ser editável por outras pessoas, ou quando for consertar texto saindo da caixa num .pptx gerado.
license: MIT
---

# Apresentação PowerPoint gerada por código

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

O código vira a fonte da verdade do deck: refazer com um comando é mais barato que consertar à mão
trinta slides. Esta skill usa **python-pptx** (biblioteca pública, licença MIT; `pip install python-pptx pillow`
num ambiente virtual do projeto).

Arquivos:

| Arquivo | Para que serve |
|---|---|
| `scripts/gerar_deck.py` | Exemplo completo e curto: grade, papéis tipográficos, autoajuste desligado, imagem cover, saída versionada |
| `scripts/auditar_pptx.py` | Lê o .pptx e acusa autoajuste ligado, caixa fora da margem, caixas coladas e texto tapado por forma. Tem `--controle` |
| `scripts/renderizar.py` | Exporta cada slide em PNG (LibreOffice, ou PowerPoint no Windows) para conferir com os olhos |
| `references/medidas.md` | Tabela de unidades, grade de 12 colunas e escala tipográfica prontas |

## 0. Pergunte o que falta (não invente)

Antes de produzir, confira estes pontos. Pergunte só o que a pessoa ainda não disse.

1. **Para quem e com que objetivo?** A decisão ou a ideia que a plateia leva.
2. **Tem roteiro ou texto?** Sem ele, proponha os títulos e peça aprovação antes de gerar.
3. **Tem modelo ou identidade visual?** Arquivo .potx, cor, fonte, logo. Sem eles, neutros e PROVISÓRIO.
4. **Os números do deck têm fonte?** Dado sem fonte fica `[DADO REAL: …]`.

Se a pessoa não souber responder, ajude a decidir. Sem o insumo, entregue marcado como **PROVISÓRIO** e diga o que falta; não invente nome, número, depoimento, preço, cor ou fala da marca.

## 1. Escolha do formato antes de escrever código

| Situação | Formato |
|---|---|
| Palco, controle total do visual, máquina conhecida | HTML de arquivo único (fontes e mídia embutidas) |
| Outras pessoas vão editar texto, o arquivo circula por e-mail em empresa | **PPTX** |
| Vai ser compartilhado para ajustes pontuais por link, ou a máquina do evento é incerta | Google Slides (importado do PPTX) |

Se for PPTX, avise: transições e animações complexas não sobrevivem bem à importação para outras ferramentas.
Planeje o deck para depender pouco delas.

## 2. Unidades e escala: declare sempre

- 16:9 no PowerPoint = **960 × 540 pt** (13,333 × 7,5 pol). É o mesmo que 1920 × 1080 px **a 2×**.
- **1 pt = 12 700 EMU**. 1 pol = 914 400 EMU = 72 pt. O python-pptx guarda tudo em EMU; use `Pt()` e esqueça o EMU.
- Toda instrução de layout leva unidade e escala juntas: "margem 60 pt (120 px @2×)". "Margem de 120" sem unidade
  vira o dobro ou a metade na mão de quem lê em outra unidade.

## 3. Grade

Margem de segurança de 60 pt nos quatro lados. Dentro dela, 12 colunas com calha de 16 pt
(coluna de 55,33 pt). Duas funções resolvem quase todo posicionamento:

```python
x_col(i)    # borda esquerda da coluna i
w_cols(n)   # largura de n colunas, somando as calhas internas
```

Alturas também em múltiplos fixos (8 pt). O que sangra (foto de borda a borda) é a única coisa que sai da margem,
e sai de propósito.

## 4. Autoajuste desligado, caixa com tamanho explícito

É a causa mais comum de "texto saindo da caixa". Com autoajuste ligado, a caixa cresce para baixo (ou a fonte
encolhe) **depois** que você a posicionou, e invade o que está embaixo. O sintoma parece texto estourando;
a causa é a caixa mudando de tamanho sozinha.

- **A caixa nova do python-pptx já vem com autoajuste ligado** (`<a:spAutoFit/>` no XML). Desligue em toda caixa:
  ```python
  tf.auto_size = MSO_AUTO_SIZE.NONE
  tf.word_wrap = True
  ```
- Defina largura **e** altura de cada caixa. Zere as margens internas (`margin_left` etc.) ou fixe um valor único.
- Para saber se o texto coube, **não conte caracteres**. Renderize (seção 8) e olhe, ou rode o auditor (seção 7)
  para achar caixas coladas. Com autoajuste ligado, medir altura da caixa nunca acusa estouro: ela já cresceu.
  O sinal de defeito passa a ser a **colisão entre caixas**.
- Use o layout em branco (`slide_layouts[6]`). Placeholders herdam regras do layout mestre que você não vê no código.

## 5. Tipografia por papel

Defina papéis uma vez e use só eles: `display`, `titulo`, `corpo`, `legenda`, `rotulo`, `numero`.
Cada papel tem tamanho, entrelinha, peso, família e cor. Valores de partida no `gerar_deck.py` e em `references/medidas.md`.

- Entrelinha diferente por papel é decisão de sistema: display 1,0–1,1; corpo 1,35–1,45. Um pedido de
  "entrelinha 1,5 em tudo" reabre toda a diagramação vertical. Antes de aplicar um ajuste global, gere a versão,
  rode o auditor e mostre quais slides voltam a colidir; ofereça a mudança só nos papéis que precisam.
- Corpo nunca abaixo de 16 pt em deck de palco (equivale a 32 px no palco de 1920).
- Duas famílias no máximo. Instale ou embuta as fontes na máquina que vai apresentar; sem elas, o PowerPoint
  troca a fonte e toda a quebra de linha muda.

## 6. Imagem em "cover" sem distorcer

Nunca force a imagem no tamanho da área (estica). Calcule o recorte:

1. Razão da imagem `ri = largura/altura`; razão da área `ra`.
2. Se `ri > ra`, a imagem é mais larga: corte as laterais, `crop_left = crop_right = (1 − ra/ri)/2`.
3. Se `ri < ra`, é mais alta: corte topo e base. Para rosto e horizonte, ancore no topo (`crop_top = 0`, todo o corte embaixo).

`imagem_cover()` no exemplo faz isso. Teste com uma imagem de grade e um círculo: no render, círculo tem de continuar redondo.
Depois de aplicar cover, a foto ocupa mais área e pode competir com o texto ao lado: reforce o contraste (faixa escura,
vinheta) ou desloque o recorte no eixo horizontal.

## 7. Auditar o arquivo, nunca estimar

```
python scripts/auditar_pptx.py --controle      # primeiro: o auditor acusa erros plantados?
python scripts/auditar_pptx.py deck-v3.pptx
```

O auditor lê o XML e a geometria reais:

| Teste | O que pega |
|---|---|
| autoajuste ligado | `a:spAutoFit` / `a:normAutofit`, ou placeholder herdando regra |
| margem | caixa de texto invadindo os 60 pt de segurança ou saindo do slide |
| texto × texto | caixas a menos de 8 pt uma da outra |
| texto × forma opaca | retângulo/cartão sólido desenhado depois do texto, tapando-o |

O que ele não vê: **texto estourando a caixa** (com autoajuste desligado, que é o certo, a caixa não cresce e o texto
passa da borda sem nenhum atributo acusar), quebra de linha real, palavra partida no meio, contraste. Isso só o
render mostra: rode o `renderizar.py` e olhe cada PNG. "0 problemas" do auditor vale só para os tipos que ele mede.
Se o auditor e o render discordarem, compare um slide que você mexeu com um slide que não tocou: se os dois
mostram o mesmo defeito, a causa está no ambiente (fonte ausente, versão do programa), não no seu código.

## 8. Renderizar em PNG e olhar

```
python scripts/renderizar.py deck-v3.pptx
```

Usa o LibreOffice quando existe; no Windows com PowerPoint instalado, usa o próprio PowerPoint (render fiel ao de apresentação).
Olhe cada PNG em tamanho real. Procure: título com palavra partida, texto encostado em filete ou borda de cartão,
foto cortando rosto, número desalinhado da legenda.

## 9. Versão e salvamento

- Cada geração grava `deck-vN.pptx` sem sobrescrever a anterior (`proxima_versao()`).
- Quem edita o arquivo aberto no PowerPoint controla o salvamento; seu script não. Combine pontos de salvamento
  e nunca edite por código um arquivo que está aberto no programa.
- Guarde o gerador junto do deck. Se a cópia editada à mão se perder, refazer é um comando.

## 10. Mídia e animação: o mínimo que sobrevive

- Transição de slide simples (esmaecer) em todos; animação de entrada só onde a revelação ajuda a fala.
  Cadeias longas de efeitos encadeados "após o anterior" podem travar o voltar no meio da apresentação.
- Nunca reescreva do zero a árvore de tempo (`p:timing`) de um slide que tem vídeo: ela guarda a configuração
  de reprodução do vídeo, que some junto. Se precisar mexer, extraia e guarde os nós de mídia antes,
  ou deixe o vídeo visível desde o início do slide, fora da sequência de animação.

## 11. Mudar de 16:9 para 4:3 (ou o contrário)

A largura útil cai 25% (960 → 720 pt) e o layout quebra numa ordem previsível:

1. **Rótulos e rodapés de largura fixa** viram duas linhas e vazam da forma: alargue a forma; só reduza a fonte se não houver largura.
2. **Títulos display** partem palavras: reduza até a maior palavra caber numa linha e aplique a mesma redução às linhas irmãs do bloco.
3. **Imagens de fundo** ficam com faixa vazia: refaça o cover (seção 6), nunca estique.
4. **Sobra altura**: o conteúdo fica grudado no topo. Desça o bloco pela metade da sobra, sem mover cabeçalho nem o que sangra.

A correção é tipográfica, não geométrica. Depois, rode o auditor e o render de novo, slide por slide.

## Checklist antes de entregar

- [ ] Unidade e escala declaradas no briefing e no código
- [ ] `auditar_pptx.py --controle` OK, 0 problemas dos tipos medidos no deck, e todos os PNGs do render olhados
- [ ] Todos os slides renderizados e olhados em tamanho real
- [ ] Nenhuma imagem distorcida (círculo continua círculo)
- [ ] Fontes disponíveis na máquina de apresentação
- [ ] Animação só onde paga; vídeo testado no slide
- [ ] Arquivo versionado e gerador guardado ao lado

---
OLI Growth · licença MIT
