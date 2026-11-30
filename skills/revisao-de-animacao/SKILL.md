---
name: revisao-de-animacao
description: Decide SE e COMO animar uma interface e revisa o movimento que já existe — propósito de cada animação, duração e curva por tipo de movimento, molas, entrada e saída, microinterações, corte de excesso, custo de desempenho, movimento reduzido e vocabulário para descrever movimento. Use quando pedirem "essa tela precisa de animação?", "revisa as animações", "está lento/exagerado/estranho", "que curva/duração usar", "como se chama esse efeito" ou antes de implementar movimento novo num produto. Não escreve a implementação em GSAP (isso é a animacao-de-site).
license: MIT
---

# Revisão de animação

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Skill de julgamento. Responde duas perguntas antes de qualquer código: **isso deve se mover?** e, se sim, **como?** Também audita telas prontas e devolve uma lista do que cortar, ajustar e manter.

Ponto de partida: movimento custa atenção, tempo e processamento. Cada animação precisa pagar esse custo com algum ganho para quem usa. O padrão é não animar; a animação ganha o lugar.

## 1. Deve animar? O teste do propósito
Uma animação se justifica quando faz pelo menos uma destas coisas:

| Propósito | Exemplo | Sinal de que funciona |
|---|---|---|
| **Explicar uma mudança** | o item excluído encolhe e a lista fecha o buraco | sem ela, a pessoa perderia o que aconteceu |
| **Mostrar de onde veio / para onde foi** | o painel desliza do botão que o abriu | a origem fica óbvia |
| **Confirmar uma ação** | o botão afunda ao toque, o check aparece | a pessoa para de clicar duas vezes |
| **Indicar espera** | esqueleto, barra de progresso | a espera parece menor e honesta |
| **Guiar o olhar** | o único campo com erro treme uma vez | o olho vai direto ao lugar certo |
| **Dar caráter à marca** | entrada do herói na primeira visita | acontece poucas vezes e não atrapalha a tarefa |

Não se justifica quando:
- A ação é repetida dezenas de vezes por dia (atalho, menu de uso constante, digitação). Ali o movimento vira atraso. Quanto mais frequente a ação, mais curta ou ausente a animação.
- Só existe porque "ficou parado". Página parada não é defeito.
- Compete com o conteúdo que a pessoa veio ler.
- Atrasa a resposta a um clique. A interface responde primeiro e anima depois, nunca o contrário.

## 2. Como animar: as decisões, nesta ordem
1. **O que muda de estado?** Posição, tamanho, visibilidade, cor, forma. Uma frase: "o menu passa de fechado para aberto".
2. **Qual a origem espacial?** De onde vem, para onde vai. Movimento sem origem parece aleatório.
3. **Quais propriedades?** Prefira `transform` e `opacity` (detalhes na seção 6).
4. **Qual curva?** Tabela abaixo.
5. **Quanto tempo?** Tabela abaixo.
6. **E se for interrompido?** Se a pessoa clicar de novo no meio, a animação precisa sair do ponto atual, não pular para o início.
7. **Como sai?** Desenhe a saída de propósito. Inverter a entrada quase sempre deixa a saída longa e chamativa demais.

## 3. Curvas
| Situação | Curva | Por quê |
|---|---|---|
| Algo **entra** na tela | desaceleração (ease-out) | chega rápido e assenta; responde já no primeiro quadro |
| Algo **sai** | aceleração (ease-in), mais curta | some sem prender o olho |
| Algo **muda de lugar** dentro da tela | aceleração e desaceleração (ease-in-out) | parece objeto com massa |
| Progresso ligado ao dedo ou à rolagem | linear | quem dá o ritmo é a pessoa |
| Loop contínuo (carregando) | linear ou senoidal suave | sem "solavanco" a cada volta |

Valores de partida em CSS:
- entrada: `cubic-bezier(0.22, 1, 0.36, 1)` (forte) ou `cubic-bezier(0.25, 0.8, 0.25, 1)` (suave)
- saída: `cubic-bezier(0.55, 0, 1, 0.45)`
- deslocamento na tela: `cubic-bezier(0.65, 0, 0.35, 1)`

Evite o `ease` padrão do CSS em tudo e o `linear` em movimento de interface: os dois denunciam que ninguém decidiu.

## 4. Durações
| Tipo | Faixa | Observação |
|---|---|---|
| Feedback de toque (hover, pressionar) | 80–150 ms | quase imediato |
| Elementos pequenos (tooltip, toggle, check) | 120–200 ms | |
| Médios (dropdown, card, toast) | 180–280 ms | |
| Grandes (modal, gaveta, painel lateral) | 250–400 ms | distância maior pede um pouco mais |
| Transição de página / herói de primeira visita | 400–800 ms | só onde a tarefa ainda não começou |
| Saída | ~70% da entrada | |
| Cascata (stagger) total | até ~400 ms | 30–60 ms entre itens; lista longa anima só os primeiros |

Acima de 400 ms em algo que a pessoa usa todo dia, desconfie. No celular, distâncias menores pedem tempos um pouco menores.

## 5. Molas
Mola descreve o movimento por física (rigidez, amortecimento, massa) em vez de curva e tempo. Vale quando:
- o movimento nasce de um gesto (arrastar, soltar, puxar) e precisa herdar a velocidade do dedo;
- a animação pode ser interrompida e redirecionada a qualquer momento;
- você quer um leve assentamento no fim sem desenhar a curva à mão.

Regras: amortecimento alto em interface de trabalho (assenta sem quicar); quique visível só em elemento lúdico e uma vez. Nas bibliotecas que expõem "bounce" e "duration percebida", comece com bounce 0 a 0,15. Mola que oscila três vezes num menu é enfeite.

## 6. Entrada, saída e microinterações
- **Entrada:** combine um deslocamento curto (8–24 px, ou `scale` de 0,95–0,98 para cima) com opacidade. Escala a partir de 0 parece desenho animado; quase nada no mundo nasce do tamanho zero.
- **Origem do `transform`:** popover e menu crescem a partir do botão que os abriu (`transform-origin` no lado do gatilho). Modal central cresce do centro.
- **Saída:** mais curta, mais discreta, frequentemente só opacidade.
- **Hover:** só em dispositivo com ponteiro (`@media (hover: hover)`); no toque, o hover "gruda".
- **Pressionar:** `scale(0.97)` em ~100 ms dá peso físico ao botão.
- **Troca de número/texto:** cruzamento curto ou o valor rolando dentro de uma máscara; evite piscar.
- **Erro:** um tremor horizontal curto, uma vez, junto da mensagem. Nunca só cor.
- **Carregando:** até ~300 ms, nada; até ~2 s, indicador discreto; acima, progresso ou esqueleto com o formato do conteúdo.

## 7. Desempenho (o que olhar numa revisão)
- Propriedades de layout sendo animadas (`width`, `height`, `top`, `left`, `margin`)?
- `filter: blur` ou `backdrop-filter` animando em área grande, principalmente sobre elemento fixo?
- `will-change` aplicado em massa e nunca removido?
- Loops rodando fora da tela?
- Escuta de `scroll` ou `mousemove` criando animação nova a cada evento?
Medição em vez de opinião: painel Performance com CPU 4× mais lenta. Detalhes na skill `animacao-de-site` (`references/desempenho.md`).

## 8. Acessibilidade
- **`prefers-reduced-motion: reduce`** pede outro tratamento, com a interface funcionando igual:
  - deslocamentos grandes, parallax, zoom, pin longo e rotação → somem;
  - esmaecimentos curtos (≤ 200 ms) e mudanças de cor → podem ficar;
  - o conteúdo chega ao estado final e legível.
- Nada pisca mais de três vezes por segundo.
- Animação automática com mais de 5 s (carrossel, fundo em vídeo, marquee) precisa de pausa visível.
- Foco do teclado nunca fica escondido atrás de um elemento animando.
- Informação nunca depende só do movimento: o que a animação comunica também está em texto ou estado.

## 9. Como auditar uma tela
Siga `references/checklist-auditoria.md`. Resumo:
1. **Inventário:** liste cada coisa que se move, em que gatilho, com que duração e curva (leia o código, não estime de olho).
2. **Propósito:** marque cada item com um dos propósitos da seção 1 ou com "nenhum".
3. **Frequência:** quantas vezes por sessão a pessoa vê isso?
4. **Veredito por item:** **cortar** (sem propósito ou frequente demais), **ajustar** (propósito ok, curva/tempo/origem errados), **manter**.
5. **Grave antes e depois** em vídeo de tela ou capturas quadro a quadro, para comparar o que mudou.

Saída da auditoria: tabela com item, problema, veredito e valor proposto (curva e ms). Corte vem antes de ajuste: remover uma animação sem propósito melhora mais do que afinar dez.

## 10. Falar de movimento com precisão
Pedidos vagos ("deixa mais fluido", "aquele efeito que pula") geram retrabalho. Traduza para termos e números antes de implementar. Glossário em `references/vocabulario.md`.

Exemplo de tradução:
- Pedido: "o menu abre meio duro".
- Tradução: "o dropdown entra com `scale` 0 → 1 a partir do centro em 300 ms com `ease`. Proposta: `scale` 0,96 → 1 com origem no botão, opacidade 0 → 1, 180 ms, ease-out forte; saída só opacidade em 120 ms."

## Entrega desta skill
- Decisão (animar ou não) com o propósito em uma linha.
- Especificação por animação: gatilho, propriedades, de/para, duração, curva, origem, comportamento ao interromper, versão para movimento reduzido.
- Em auditoria: a tabela da seção 9, ordenada por impacto.
- Para implementar: passe a especificação para a skill `animacao-de-site` ou para o CSS do projeto.

---
Autoria: OLI Growth · Licença MIT
