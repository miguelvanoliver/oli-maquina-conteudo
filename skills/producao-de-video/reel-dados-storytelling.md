# Reel de dados com personagem

Receita completa, escrita para que qualquer modelo ou pessoa chegue ao mesmo resultado sem depender de quem fez a
primeira vez. Cada regra nasceu de uma correção real; quando importa, o "por quê" vem junto.

> Antes de tudo, defina o **padrão fixo da sua série** (abertura, fecho, transição, câmera sempre em movimento, tema
> do gancho): `framework-de-reel.md`.

## 1. O formato
Reel 9:16, 60 a 90 s, narrado, em que **o dado é contado por personagens num palco**, não por caixas de texto.
Três tipos de cena, e só três:

| Tipo | O que aparece | Quando |
|---|---|---|
| **Palco de dados** | fundo próprio + personagens + um objeto por batida + número grande | toda fala narrada |
| **Rosto** | vídeo real (porta-voz ou autoridade) com a borda de cima se desfazendo em pontos | fala com áudio original |
| **Fecho** | fundo de assinatura da marca, pergunta ou palavra-chave, CTA | só o CTA |

## 2. Roteiro (antes de qualquer pixel)
1. **Gancho em pergunta ou cena de ação**, na 2ª pessoa. Explicação não prende ("cada ponto é…" perde gente).
2. **Um dado com fonte no primeiro terço.** Fonte escrita na tela em mono (`PESQUISA · ANO · AMOSTRA`).
   Data do fato e data da reportagem são coisas diferentes: confira as duas.
3. **Toda virada precisa de ponte.** Uma frase curta prepara ("Só tem um cuidado: …"); sem ela a virada fica solta.
4. **Roteiro de vídeo social, não aula.** Não ditar prompt, não "na aula eu explico".
5. **CTA único**: comentário com palavra-chave (se houver automação de resposta) ou uma pergunta.
6. Campos do `roteiro.json`: `texto` (com `*palavra*` = destaque), `tts` (grafia de pronúncia para nomes difíceis),
   `externa` (clipe com áudio original: o TTS **nunca** sintetiza por cima), `hold`, `emo`.
7. Vocabulário fixo da marca; nome interno de projeto e nome de cliente não vão para a tela.

## 3. Storytelling com personagem (o que as boas referências fazem)
- **Um palco, uma ideia por batida.** O cenário não troca a cada frase; o que troca é o objeto em cena.
- **Hipótese na 2ª pessoa** ("imagina que você tem…"): o protagonista é quem assiste.
- **Objeto concreto para cada substantivo** da fala (mesa, casa, carta de crédito, pilha de notas). Se a fala diz
  "manchete", entra uma manchete, não um ícone genérico igual aos outros.
- **Número que conta** (0 → valor) no momento exato em que a fala diz o número; nunca número parado.
- **Rótulo pequeno embaixo do objeto**, em caixa alta mono, dizendo o que ele é.
- **Multidão de bonecos iguais + um destacado** para falar de proporção ("3 em cada 4", "só um é sorteado").
- **Texto que acompanha a fala palavra a palavra**, com a palavra-chave em outro peso ou cor.
- Personagens: um **protagonista** da marca (ex.: o porta-voz em pontos) e **figurantes** simples de luz para "os
  outros". Na mesma cena, todos no mesmo enquadramento (todos busto ou todos corpo inteiro).

## 4. Direção de arte
- **Paleta** (preencha com a sua): `[FUNDO quase preto]` · `[FUNDO de palco, tom escuro da marca]` · `[PRIMÁRIA]` ·
  `[SECUNDÁRIA]` · `[CLARA]` · `[TEXTO]` · `[MONO, cinza azulado]`. Um único acento quente só para erro, boato, alerta.
- **Tipografia:** sans de peso leve (200–300) em corpo gigante para número (150–210 px, tracking −0,06em); a mesma
  família em 600 para frase; uma mono em 500, caixa alta, tracking 0,12em, para rótulo e fonte.
- **Fundo próprio** nas cenas de dados: gradiente radial + malha de pontos que deriva + faixa de luz que cruza a tela
  + duas auroras. O fundo de assinatura fica **só no CTA**.
- **Atrás de gráfico, escureça** (véu `rgba(0,0,0,.55–.84)`), senão não lê.
- **Gramática de pontos:** foto ou forma que vira nuvem de pontos **na cor real**; câmera que orbita devagar; partícula
  que escorre da borda; **caixa delimitadora em fio fino** com cantos marcados e numerozinhos mono nos vértices; painel
  pequeno de leitura (forma de onda, contadores) num canto; monocromático com **um** acento. (Motor de foto → pontos:
  skill `nuvem-de-pontos`.)
- **Sem corte seco:** personagem em busto termina em rampa de transparência (36% finais); vídeo de rosto some em
  gradiente no topo e a borda vira pontos soltos que sobem.
- **Nada parado ≥ 1,5 s:** fundo sempre em movimento, barra de progresso em lista, respiração nos personagens.
- Copie **atributos**, nunca marca, tela ou personagem de terceiro.

## 5. Motor (local, sem custo)
```
[PASTA DO PROJETO]/
  episodios/<data>_<slug>/roteiro.json → timeline.json + vo/*.mp3
  hf/<slug>/_pecas/build.py            → hf/<slug>/index.html (HyperFrames + GSAP)
  hf/<slug>/assets/                    → fontes, personagens, mix-*.wav, vídeos
```
1. **Voz:** script de TTS lê o `roteiro.json` e sai `timeline.json` com `inicio`, `fala` e
   `words[{w,t,d,kw,fim}]` (tempo de cada palavra). Voz clonada ou de nuvem é **paga: aprovar antes**.
2. **Mix:** gere `mix-sem-trilha.wav` (entrega; a trilha comercial entra pelo app da rede) e `mix-com-trilha.wav` (prévia).
3. **Build:** um Python escreve o `index.html`. Duas listas: `H` (HTML das cenas) e `J` (linhas da timeline GSAP).
   Helpers que pagam o investimento:
   - `janela(i)` → início e duração da cena i com cruzamento;
   - `cena(i, html)` → embrulha a cena (transição, palco);
   - `w_t(i, 'palavra')` → instante em que a palavra é dita. **Toda entrada de elemento ancora numa palavra.** Palavra
     que não existe = erro alto, nunca silêncio;
   - `entra(sel, t)` / `some(sel, t)`;
   - `falas(i, [(t, html)])` → legenda de clipe com áudio original;
   - `BG(i, d, a)` → fundo próprio;
   - `figurante(id, x, y, alt, expressao, pose)` e `protagonista(id, x, y, alt, 'busto'|'corpo')`;
   - `rosto(id, src, t0, dur)` → vídeo de rosto com borda em pontos.
   Defina e documente o vocabulário de expressões e poses dos seus personagens (ex.: neutro, cansado, frustrado,
   surpreso, aliviado, confiante; solto, mesa, celular, braços cruzados, aponta) e não use nome fora da lista.
4. **Render:** `npx -y hyperframes render -q delivery --fps 30 -w 2 -o <saida.mp4> --quiet` dentro de `hf/<slug>`
   (rascunho: `-q draft -w 1`). Um render pesado por vez; pouco disco → 1 worker.
5. **QA de movimento:** `python -I scripts/motion_qa.py <video> --pausas a-b`.
6. **Conferir no olho:** folha de contato (`ffmpeg -vf "fps=1/2.2,scale=270:-1,tile=10x4"`) e **abrir a imagem**.

## 6. Armadilhas já pagas
| Sintoma | Causa | Correção |
|---|---|---|
| gráfico inteiro pula | `id` duplicado (cena `c6` e círculo `c6`) | prefixo por tipo (`pt6`); o build recusa id repetido |
| ponto do gráfico sai do lugar | tween de `scale` em elemento SVG | animar `attr:{r}` |
| render falha ao acaso | dois renders pesados juntos | um por vez |
| QA reprova cena de gráfico | fundo estático | faixa de luz + malha derivando |
| vídeo de fundo acaba antes | `data-media-start` / duração errados | conferir duração com ffprobe |
| TTS fala por cima do clipe com áudio original | cena `externa` sintetizada | ramo `externa` no script de voz pula a síntese |
| cabeça de quem fala sumiu | máscara da borda em pontos começava baixo demais e o rosto estava no topo | olhar o quadro antes: rosto alto → faixa da máscara mais alta |
| QA reprova trecho de palestra | plano aberto com a pessoa parada | zoom 1→1,12 + faixa de luz em `screen` por cima |
| disco cai no meio do trabalho | outro processo renderizando | conferir disco e renders ativos antes do render final |
| texto do prompt chega cortado no Windows | texto livre passado no argv de um `.cmd` (o `|` vira pipe) | passar o texto do usuário por stdin |

## 7. Entrega (nada sai sem isto)
- [ ] **Capa própria** 1080×1920 (gancho em poucas palavras + etiqueta).
- [ ] **Legenda do post = complemento**: reflexão ou informação que **não** está no vídeo; nunca resumo. Revisada
      contra texto com cara de IA.
- [ ] Rótulo de conteúdo gerado por IA ligado quando houver voz ou imagem gerada.
- [ ] Publicado no perfil certo. Publicar ou agendar só com o "sim" do dono.
- [ ] Automação da palavra-chave criada e testada com um comentário depois de publicado (se o CTA usar uma).
- [ ] Arquivos: `…-sem-trilha.mp4`, `…-com-trilha.mp4` (prévia), `capa.jpg`, `legenda.md`.

## 8. Estude referência antes de criar
Skill `baixar-referencia`: `baixar.py <urls>` e `estudar.py <pasta>`. As folhas de contato (4 quadros/s) são legíveis
por modelo com visão: **abra as folhas, não confie na descrição**. Fala: skill `transcrever-video` ou Whisper local.
