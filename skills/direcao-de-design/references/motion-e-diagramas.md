# Motion e diagramas interativos — padrões destilados

Padrões colhidos na construção de sites reais, aplicáveis a qualquer marca.
Complementa `brand-guidelines-modelo.md` (o que a marca é) com **como o visual se move**.

---

## 1. Escopo do ofício

Design aqui cobre o campo criativo inteiro:

| Frente | O que entra |
|---|---|
| Identidade | marca, sistema visual, tipografia, paleta, critério registrado |
| Interface | UI, UX, arquitetura de tela, estados, acessibilidade |
| Motion | transições, entrada de elementos, feedback de interação, diagramas vivos |
| Vídeo | roteiro visual, edição, corte, legenda, ritmo |
| Geração | imagem por IA, direção de prompt, coerência entre lotes |

**Teste de coerência:** a décima peça sai com o mesmo critério da primeira,
seja um post, uma tela de produto ou um corte de vídeo. Se depende de quem
estiver disponível, não existe sistema, existe gosto.

---

## 2. O diagrama como argumento, não ilustração

Um diagrama ganha o espaço quando mostra o **mecanismo**, não quando enfeita.
Três formas que funcionam, com topologias diferentes de propósito:

**Constelação (simétrica).** Um centro, satélites em volta, fios ligando.
Usar quando os itens **não têm ordem** entre si: perguntas, opções, capacidades.
A simetria comunica "qualquer porta serve".

**Leque (direcional).** Origem à esquerda, ramos abrindo à direita.
Usar quando há **causa e desdobramento**: um conceito que se abre em partes.
Lê-se da origem para o resultado.

**Organograma (hierárquico).** Topo, camada intermediária, base.
Usar para **estrutura com autoridade**: quem decide, quem executa, o que sustenta.

> Duas topologias na mesma página não competem se cada uma responder a uma
> pergunta diferente. Repetir a mesma forma duas vezes, sim.

---

## 3. Motion que informa versus motion que enfeita

O movimento tem de **carregar informação**. Direção é semântica:

- Pulso correndo **do satélite para o centro** = a demanda chega ao sistema
- Pulso correndo **do centro para os ramos** = a origem se desdobra
- Entrada **escalonada** (40 a 220 ms entre itens) = há ordem de leitura
- Entrada **simultânea** = os itens são pares

**Amplitude mínima para ser percebido.** Uma borda de 1px a 26% de opacidade
oscilando entre 15% e 65% é tecnicamente uma animação e visualmente nada.
Se a intenção é comunicar vida, o elemento tem de **surgir e desaparecer**, não
oscilar entre fraco e menos fraco.

**Curva.** Uma só em todo o sistema. `cubic-bezier(.5,0,.1,1)` entrega saída
rápida e chegada macia; misturar curvas faz a interface parecer montada por
pessoas diferentes.

---

## 4. Revelar sem esconder

Conteúdo extenso não precisa ser cortado. Precisa ser **dobrado**.

- **Acordeão** (`<details>` nativo): lista de perguntas, uma resposta por vez.
  Sem JS, acessível por teclado, e o texto continua no HTML para busca e IA.
- **Nó clicável + painel**: quando os itens formam um sistema e não uma lista.
- **Janela (`<dialog>`)**: quando a peça é grande demais para o fluxo da página.
  Tira do fluxo em vez de espremer.

**Regra de proximidade.** O painel de resposta abre **junto do que foi tocado**.
No desktop, ao lado ou logo abaixo; no mobile, imediatamente sob o item, nunca
no fim da lista. Resposta longe do gatilho lê como bug.

**Quando o painel entra, a estrutura reflui.** Os conectores têm de acompanhar
com interpolação, não saltar. Salto lê como quebra; transição lê como sistema.

---

## 5. Medida de leitura

Largura de texto é decisão de design, não sobra de layout.

| Caracteres por linha | Leitura |
|---|---|
| < 45 | picotada, o olho volta demais |
| 60 a 75 | **faixa confortável** |
| > 90 | cansa, erra a linha de retorno |

Fórmula fluida: `max-width: min(100%, 74ch)`. Acompanha a tela e para no
limite legível. Um `max-width` fixo em pixel envelhece e não responde.

Cabeçalho e cartões podem ir mais largos que o corpo de texto: tipo grande
tolera medida maior.

---

## 6. Densidade no mobile

Empilhar tudo em uma coluna custa caro. Exemplo (números fictícios, para mostrar a conta): onze itens em coluna
única somam 1.626px de rolagem; em duas colunas com tipo menor, 1.190px, **27% mais curto sem esconder nada**.
Meça a sua página antes de decidir.

Antes de reduzir para uma coluna, testar duas com tipo menor e conferir que
nenhum texto ficou truncado. Esconder conteúdo no mobile é a última opção,
não a primeira.

---

## 7. Acessibilidade do movimento

`prefers-reduced-motion` corta o motion **grande**: escala, deslocamento,
cascata, paralaxe. Não precisa cortar pulso pequeno e brilho — esses são o
sinal de que o sistema está vivo, e removê-los deixa a interface morta sem
necessidade.

**Preferência de CSS não alcança laço em JavaScript.** Se o movimento é
desenhado quadro a quadro, o respeito à preferência é explícito no código.

---

## 8. Gate de entrega visual

☐ O diagrama mostra mecanismo ou é enfeite?
☐ A direção do movimento significa alguma coisa?
☐ A amplitude é perceptível a olho nu, não só no código?
☐ Curva de easing única em todo o sistema?
☐ O painel abre junto do que foi tocado, nos dois tamanhos de tela?
☐ Medida de leitura entre 60 e 75 caracteres?
☐ Mobile compacto sem esconder conteúdo?
☐ Motion grande respeita `prefers-reduced-motion`?

