# Framework de série de reels (as peças FIXAS)

Uma série de reels reconhecível tem peças que entram em **todo** vídeo sem ninguém pedir, e só saem por decisão
explícita naquele vídeo. Este documento é o molde para definir as suas e o jeito de montá-las (HyperFrames + GSAP,
local e sem custo). Onde houver geração paga, está marcado **PAGO**: estimar e aprovar antes.
Receita de roteiro e palco de dados: `reel-dados-storytelling.md`.

---

## 0. A tabela das peças fixas (preencha para a sua série)

| # | Peça | Padrão sugerido | Sua versão |
|---|---|---|---|
| 1 | **Abertura e fecho com o personagem da marca** | cena com gancho visual e uma **virada** em até 3 s; o fecho resolve a cena de abertura (mesmo lugar, agora em ordem) | |
| 2 | **Transição de arraste com som** | a cena sai arrastada para um lado e a próxima entra do lado oposto, com desfoque de movimento + **woosh**; nunca fade nem corte parado | |
| 3 | **Palco 3D** | o conteúdo chega inclinado, endireita e deriva devagar | |
| 4 | **Gráfico NÍTIDO** | dado legível em cartão de vidro: linha desenhada, área em degradê, número que conta. **Gráfico nunca vai em pontos** | |
| 5 | **Personagens** | um protagonista da marca (ex.: em pontos, fazendo gestos) + figurantes simples para "os outros" | |
| 6 | **Pontos que formam coisas** | pelo menos duas cenas em que os pontos **constroem um objeto ou cenário** ligado à fala e depois se desfazem | |
| 7 | **Pontos atrás dos elementos** | uma camada de pontos forma o objeto da fala (tela, documento, balança, escada) atrás da cena de dados | |
| 8 | **Final = clicar para seguir** | cápsula digita `[@SEU PERFIL]`, botão Seguir, um cursor-mão entra e clica (com som) | |
| 9 | **Som** | woosh em cada arraste, pop nas palavras-chave e nos números, clique no CTA | |
| 10 | **Câmera sempre em movimento** | nenhuma cena em plano chapado e parado | |
| 11 | **Entrega** | capa própria, legenda que complementa, QA de movimento aprovado | |

**Onde cada coisa NÃO vai:** texto e número nunca em pontos (ilegível); gráfico nunca em pontos; rosto de pessoa real
nunca vira pontos no repouso, só na borda que escorre.

**Tema do gancho:** caso real de mercado, economia, empresa, ciência ou tecnologia. Morte, linchamento e tragédia
pessoal ficam fora, mesmo quando o fato é verdadeiro. Fato, número, nome e data conferidos na fonte, e a causalidade
dita com o cuidado que a fonte tem ("caiu logo depois", não "derrubou").

---

## 1. Esqueleto do build (HyperFrames + GSAP)

Um Python escreve `index.html`. Duas listas: `H` (HTML das cenas) e `J` (linhas da timeline GSAP). A timeline é
**pausada** e dirigida pelo renderizador quadro a quadro: nada de `setTimeout`, nada de relógio próprio (qualquer
motor de pontos recebe o tempo da timeline).

Helpers obrigatórios:
- `janela(i)` → início e duração da cena i com cruzamento (0,15 s antes, 0,35 s depois).
- `w_t(i, "palavra")` → instante em que a palavra é dita. **Toda entrada de elemento ancora numa palavra.** Palavra que
  não existe = erro alto.
- `entra(sel, t)` / `some(sel, t)` → entrada com desfoque expo-out / saída.
- `BG(i, d, a)` → fundo próprio (gradiente, malha de pontos que deriva, faixa de luz, auroras).
- `cena(i, corpo, cam=True)` → **arraste + palco 3D + woosh** (código abaixo).
- `PC(i, a, d, ts)` → camada de pontos que forma o objeto da cena e troca de forma em cada tempo de `ts`.

```python
DIR = [(1, 0), (0, 1), (-1, 0), (0, -1)]          # direita, baixo, esquerda, cima (alternando)
SFX = []                                           # (nome, instante) → mixado depois
def cena(i, corpo, cam=True):
    a, d = janela(i); ex, ey = DIR[i % 4]; sx, sy = DIR[(i + 1) % 4]; s = 1 if i % 2 else -1
    fundo, resto = corpo.split(MARK, 1) if MARK in corpo else ("", corpo)   # o fundo fica parado, o resto vai no palco
    corpo = fundo + f'<div class="stg" id="stg{i}">{resto}</div>'
    tilt = 1 if cam else .35                                                # cenas de vídeo: menos inclinação
    if i > 0:
        SFX.append(("woosh", a - .17))                                     # o som chega junto com o borrão
        J.append(f"tl.fromTo('#stg{i}',{{x:{ex*1150},y:{ey*1500},rotationY:{-ex*38*tilt:.0f},rotationX:{ey*30*tilt:.0f},scale:.9,filter:'blur(16px)'}},"
                 f"{{x:0,y:0,rotationY:0,rotationX:0,scale:1,filter:'blur(0px)',duration:.75,ease:'expo.out'}},{a:.3f});")
    if cam:   # deriva no palco 3D durante a cena
        J.append(f"tl.to('#stg{i}',{{x:{-ex*46 - sx*30},y:{-ey*46 - sy*30},rotationY:{7*s},rotationX:{-4*s},scale:1.06,duration:{max(.5, d-1.3):.2f},ease:'sine.inOut'}},{a+.75:.3f});")
    if i < N_CENAS - 1:   # sai arrastada para o lado de onde a próxima vem
        J.append(f"tl.to('#stg{i}',{{x:{-sx*1150},y:{-sy*1500},rotationY:{sx*38*tilt:.0f},rotationX:{-sy*30*tilt:.0f},scale:.9,filter:'blur(16px)',duration:.45,ease:'power3.in'}},{a+d-.45:.3f});")
    H.append(f'<div id="c{i}" class="sc">{corpo}</div>')   # .sc { perspective:1500px } · .stg { transform-origin:50% 46% }
```
O woosh entra ~0,17 s **antes** do instante da troca: o ouvido espera o som junto com o borrão.

---

## 2. Cenas do personagem geradas por IA (**PAGO**)

1. **Mostre os planos e o custo em créditos antes de gerar.** Só gere depois da aprovação.
2. **Imagem de referência da cena primeiro:** personagem salvo na ferramenta + figurino + cenário + luz. Ela trava
   roupa e lugar entre clipes. Sem ela, cada clipe troca a roupa.
3. **Figurino fixo da série** (defina uma vez: corte, cores, acessórios; o que nunca vestir).
4. **Filme como cinema, não como um plano só.** Cada clipe = dois planos com corte seco ("SHOT 1 … CUT TO SHOT 2").
   Cobertura de uma cena, com cortes de 1 a 2,5 s: aberto de situação com linhas de fuga fortes e o personagem pequeno;
   close com fundo desfocado; detalhe (mão, objeto da virada); de baixo, perto do chão, com o personagem dominando o
   quadro; de cima (zenital); distorção de olho de peixe para o momento de estranheza; por cima do ombro. Um movimento
   por plano (avanço, recuo, órbita, travelling lateral, algo passando em primeiro plano). Grade fria com **um** acento.
5. Nunca escreva número de lente, "grain" ou "HUD" no prompt (o modelo desenha o objeto). Sem logotipo, sem texto
   legível. Gramática completa: skill `video-ia-flow`.
6. Baixe na resolução original; confira **1 quadro por segundo** de cada clipe e liste defeitos (roupa trocada, texto
   legível, rosto deformado) antes de montar.
7. No build, cada plano é um `<video>` cortado com `data-media-start` e `tl.set(opacity)` no instante do corte, com
   avanço próprio (`scale` 1→1,1 com `transformOrigin` no assunto).

---

## 3. Personagens

### 3.1 Protagonista em pontos, com gestos
- Fonte: uma imagem do personagem + mapa de profundidade (skill `nuvem-de-pontos`) + máscara.
- Um rig simples em 2D/3D: **molas por junta** (ombro firme; antebraço atrasa e passa do ponto) e ombro misturado pela
  posição do braço, não pelo ângulo. É isso que tira o gesto do "robô".
- Gestos como lista `[[t, {"pose": P, "exp": E, "olharX": -1..1}, dur], …]`, com `t` ancorado nas palavras da fala.
  Defina o vocabulário de poses (ex.: solto, aponta, apresenta, cruzado, celular, aberto, mão na cabeça, pensando) e de
  expressões (neutro, cansado, frustrado, triste, surpreso, aliviado, confiante).
- Renderize o personagem num clipe à parte (fundo preto), comprima (`ffmpeg -crf 23`) e componha no reel em `screen`.
  Busto termina em degradê (sem corte seco). O clipe pode nascer de uma nuvem: ótima entrada.

### 3.2 Figurantes
Figura simples de luz (sem rosto detalhado, sem boca, sem roupa), com as mesmas expressões e poses. Representam
"os outros" (multidão, colegas). Mudar de pose com um método do tipo `irPara(tl, t, {exp, pose}, dur)`.

### 3.3 Cursor-mão
SVG de mão com o indicador estendido, no mesmo material dos figurantes. Marque a ponta do dedo (ponto de clique) no
viewBox e calcule o clique a partir dele.

---

## 4. Pontos: o que vira ponto e com qual técnica

| O quê | Técnica |
|---|---|
| **Objeto ou forma 2D** ligada à fala (calendário, "?", balança, escada, um ano) | cada forma é uma função que desenha num canvas 1080×1920 com cores sólidas; o motor amostra ~5.000 pontos **na cor do desenho** e faz a transição em arco (os pontos abrem e se reorganizam), dirigido pelo tempo da timeline |
| **Imagem estática** em pontos (cenário, retrato, prédio) | foto + profundidade (Depth Anything V2 **Small**, Apache-2.0; Base/Large são não comerciais) |
| **Vídeo real** em pontos | pontos se formam, pegam a cor real, adensam e viram o quadro nítido; no fim voltam a pontos |
| **Texto** em pontos | só título curto e grande; frase e número ficam nítidos |

Gramática visual: ponto na cor real, **borda que escorre** (nunca retângulo fechado), caixa delimitadora em fio fino
com cantos marcados e números pequenos que sejam o dado da cena, órbita lenta de câmera, monocromático com um acento.

---

## 5. Gráfico nítido

`grafico_linha(J, id, valores, t_desenha, dur_desenha, x, y, w, h, queda_de=k, num=(t, de, ate, formato), rotulo, fonte)`:
cartão de vidro que entra deitado e endireita, grade fina, linha desenhada com brilho, trecho de queda na cor de
alerta, ponto final pulsando, área em degradê, número grande que conta na palavra dita, fonte no rodapé. Se a fonte só
dá o total, os valores intermediários são **ilustrativos da forma**: diga isso e escreva o número real na fonte.
Barras e cartões de número seguem o mesmo vidro.

---

## 6. Final: clicar para seguir (~3,6 s)
A cápsula abre (0,7 s), digita `[@SEU PERFIL]` em passos (1 s), o botão Seguir estoura (0,34 s), a mão entra de baixo à
direita (0,75 s), aperta (0,2 s), o botão brilha, onda de toque, vira "Seguindo". Escureça o fundo antes (preto a 80%).
Se mudar o tamanho da cápsula, recalcule a posição da mão e o centro da onda pela ponta do dedo.

---

## 7. Som, render, conferência e entrega
1. Voz: TTS local (grátis) ou voz clonada/nuvem (**PAGO**). Some os áudios de fala nos tempos do `timeline.json`.
2. Efeitos: o build grava a lista `SFX`; mixe com `adelay` + `amix` (receita no `SKILL.md`) e normalize a −14 LUFS.
3. Antes de renderizar: confira disco livre e se há outro render rodando. Pouco disco → 1 worker e nada em paralelo.
   Parar um render não mata os processos filhos (node, ffmpeg, Chrome): confira e encerre só os seus.
4. Rascunho: `npx -y hyperframes render -q draft --fps 30 -w 1 -o <saida>`; final: `-q delivery`.
5. Conferir: folha de contato (`ffmpeg -vf "fps=1/2.2,scale=270:-1,tile=10x5"`) e **abrir a imagem**;
   `scripts/motion_qa.py` tem de APROVAR. Liste o que ainda incomoda, com o segundo.
6. Entrega: capa 1080×1920, legenda que complementa, cópia leve 720p (≤ 30 MB) para o celular. Publicar ou agendar só
   com o "sim" do dono.

---

## 8. Armadilhas pagas

| Sintoma | Causa | Correção |
|---|---|---|
| "não tá cinematográfico" | um plano por clipe | dois planos por clipe, cobertura variada (seção 2) |
| roupa muda entre clipes | sem imagem de referência | gerar a referência e anexar em todos |
| versão "com câmera" sem arraste | fade + avanço chamados de câmera | arraste em `cena()` para TODA cena, inclusive as de vídeo |
| gráfico em pontos ilegível | regra de pontos aplicada ao dado | gráfico nítido; pontos só no objeto |
| `id` duplicado derruba o build | mesmo `id` em cenas renumeradas | o build recusa id repetido; renomear na montagem |
| render "fantasma" depois de parar | processos filhos órfãos | conferir e encerrar só os do próprio render |
| personagem em pontos aparece num retângulo preto | `mix-blend-mode: screen` dentro de palco com transform/filter só soma com o que está no mesmo grupo | fundo dentro do palco (`.stg`) e maior que a tela (`inset:-320px`) para a borda não aparecer na inclinação. Vídeo com alfa (webm) também resolve, mas pesa muito |
| número do gráfico por cima da linha | número e linha disputando o topo do cartão | número à direita; a linha começa abaixo do topo do cartão |
| barras invertidas somem em patch via Bash no Windows | o shell converte `\` dentro do heredoc | no Python do patch, usar `/` nos caminhos e `chr(92)` quando precisar da barra |
| `UnicodeEncodeError` no console | cp1252 no Windows | `PYTHONIOENCODING=utf-8` ou `sys.stdout.reconfigure(encoding="utf-8")` |

---

## 9. Roteiro e cena (valem para todo reel)
- **Estrutura:** gancho (caso) → virada → o dado do caso → **por que isso importa** (aqui começa o assunto do vídeo,
  dito com todas as letras) → desenvolvimento → CTA. Sem essa ponte, o caso fica solto.
- **Fala de autoridade entra direto, sem apresentação.** Nada de "fulano já tinha avisado": a fala entra no ponto exato
  em que completa a frase anterior. Nome e evento ficam numa etiqueta embaixo do clipe.
- **Cenário em vez de gráfico.** Gráfico só quando o dado é um número que muda. Para ideia (comparar, errar, escolher),
  monte um **cenário com personagem** (ex.: a IA numa bifurcação, compara os caminhos, hesita e segue confiante pelo
  errado). Gráfico para tudo deixa o vídeo confuso.
- **Nada sobreposto:** camada de pontos atrás de cartão com texto embaralha a leitura. Cada área tem um dono: forma no
  centro, personagem num canto, rótulo embaixo.
- **Rosto protegido:** nenhuma etiqueta, cartão, moldura ou legenda sobre o rosto de quem fala. Em clipe de palestra o
  rosto costuma estar no terço de cima: etiqueta e crédito vão para baixo (y ≥ 1480 em 1920). Confira na folha de
  contato, cena por cena.
- Uma ordem explícita do dono para um vídeo específico vence a regra geral da série (ex.: terminar na pergunta grande
  em vez do fecho com o personagem).
