# Vocabulário de movimento

Para transformar "aquele efeito que…" num pedido que dá para implementar. Termo em português, nome usado em inglês entre parênteses, e como reconhecer.

## Entradas e saídas
| Termo | Como se reconhece |
|---|---|
| **Esmaecer** (fade in/out) | só a opacidade muda |
| **Deslizar** (slide) | entra de uma direção, com deslocamento |
| **Subir e esmaecer** (fade up) | combinação mais comum de entrada: poucos pixels para cima + opacidade |
| **Crescer / surgir** (scale in, pop in) | parte menor e chega ao tamanho real; "pop" quando passa um pouco e volta |
| **Revelar com máscara** (mask reveal) | o conteúdo aparece por trás de uma borda que corta, como uma linha de texto subindo de dentro de uma fenda |
| **Recorte que abre** (clip reveal, wipe) | uma forma (retângulo, círculo) cresce e mostra o que estava escondido |
| **Desfoque para nítido** (blur in) | começa borrado e foca; caro em área grande |
| **Cruzamento** (crossfade) | um conteúdo esmaece enquanto o outro aparece no mesmo lugar |

## Ritmo e tempo
| Termo | Significado |
|---|---|
| **Curva** (easing) | como a velocidade muda ao longo do movimento |
| **Desacelerar** (ease-out) | rápido no início, assenta no fim |
| **Acelerar** (ease-in) | começa lento, sai rápido |
| **Acelerar e desacelerar** (ease-in-out) | lento nas pontas, rápido no meio |
| **Cascata** (stagger) | o mesmo movimento em vários itens, com atraso entre eles |
| **Sobreposição** (overlap) | o próximo movimento começa antes do anterior acabar |
| **Pausa** (hold) | tempo parado de propósito para o olho ler |
| **Batida** (beat) | cada momento de uma sequência que a pessoa percebe como um passo |

## Física
| Termo | Significado |
|---|---|
| **Mola** (spring) | movimento descrito por rigidez, amortecimento e massa |
| **Rigidez** (stiffness) | quão rápido a mola puxa para o destino |
| **Amortecimento** (damping) | quanto a oscilação é freada; alto = assenta sem quicar |
| **Passar e voltar** (overshoot and settle) | ultrapassa o destino e retorna |
| **Quique** (bounce) | bate e volta algumas vezes |
| **Elástico na borda** (rubber-banding) | ao puxar além do limite, resiste e volta |
| **Inércia** (momentum) | continua andando depois de soltar, perdendo velocidade |
| **Antecipação** (anticipation) | pequeno recuo antes do movimento principal |
| **Continuação** (follow-through) | partes que param um pouco depois do corpo principal |

## Layout e continuidade
| Termo | Significado |
|---|---|
| **Elemento compartilhado** (shared element transition) | um item "viaja" de uma tela para a outra, ex.: miniatura que vira foto grande |
| **FLIP** | técnica: grava a posição inicial, aplica a final, anima a diferença com `transform` |
| **Transformar forma** (morph) | um contorno vira outro |
| **Reordenar** (reorder, layout animation) | itens trocam de lugar deslizando em vez de pular |
| **Expandir** (expand/collapse, accordion) | altura abre e fecha |

## Rolagem
| Termo | Significado |
|---|---|
| **Gatilho de rolagem** (scroll-triggered) | a animação começa quando o elemento entra na tela e roda sozinha |
| **Controlado pela rolagem** (scroll-linked, scrub) | o progresso acompanha a barra; parar de rolar para a animação |
| **Fixar** (pin, sticky) | a seção fica parada enquanto a rolagem continua |
| **Parallax** | camadas andando em velocidades diferentes |
| **Encaixe** (snap) | a rolagem termina sempre num ponto definido |
| **Rolagem suave** (smooth scroll) | a posição segue a roda com atraso suavizado |
| **Faixa lateral** (horizontal scroll section) | rolar para baixo move o conteúdo para o lado |
| **Sequência de quadros** (image sequence) | uma série de imagens trocada pela rolagem, como um vídeo controlado pelo dedo |

## Microinterações e efeitos
| Termo | Significado |
|---|---|
| **Pressionar** (press, tap feedback) | o botão afunda um pouco ao toque |
| **Tremor** (shake) | vai e volta horizontal curto; erro |
| **Pulso** (pulse) | cresce e volta em loop; chama atenção, usar pouco |
| **Ondulação** (ripple) | círculo que se expande do ponto de toque |
| **Brilho de carregamento** (shimmer) | faixa de luz passando sobre o esqueleto |
| **Esqueleto** (skeleton) | blocos cinzas no formato do conteúdo que vai chegar |
| **Inclinação** (tilt) | card gira levemente seguindo o ponteiro |
| **Magnético** (magnetic hover) | o botão é puxado na direção do cursor quando ele chega perto |
| **Cursor seguidor** (cursor follower) | um elemento acompanha o ponteiro com atraso |
| **Contador** (count up, odometer) | número sobe até o valor final |
| **Máquina de escrever** (typewriter) | texto aparece letra por letra |
| **Embaralhar** (scramble) | letras aleatórias até formar a palavra |
| **Letreiro** (marquee, ticker) | faixa de texto ou logos correndo em loop |

## Frases úteis para pedir ou revisar
- "Entrada de 220 ms, subir 12 px e esmaecer, desaceleração forte, cascata de 40 ms."
- "Saída só opacidade, 120 ms, aceleração."
- "Elemento compartilhado da miniatura para o detalhe, 350 ms, acelerar e desacelerar."
- "Sem quique; mola com amortecimento alto."
- "Controlado pela rolagem, seção fixa por 1,5 tela, curva linear."
