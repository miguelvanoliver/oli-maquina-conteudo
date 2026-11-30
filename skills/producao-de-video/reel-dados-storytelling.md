# Reel de dados com personagem

Passo a passo para um reel em que números são contados por personagens num cenário, com motor local em HTML e GSAP.
Está escrito para ser repetido por outra pessoa ou outro modelo; onde a regra veio de um erro, o motivo vai junto.
Estética, cores e personagens são os da sua marca: a receita não traz estilo próprio.

## 1. O formato
Reel 9:16, narrado, com a duração que o roteiro pede (referência de duração: `instagram-perfil-e-plano` §3.4). Os números aparecem dentro de uma cena com personagens e objetos, em vez de
caixas de texto. Use três tipos de cena:

| Tipo | O que aparece | Quando |
|---|---|---|
| **Cena de dados** | cenário da marca + personagens + um objeto por frase + número grande | toda fala narrada |
| **Rosto** | vídeo real (porta-voz ou especialista) com a borda de cima esmaecida | fala com o áudio original |
| **Fecho** | o cartão final padrão da marca, com pergunta ou palavra-chave e o pedido | só no fim |

## 2. Roteiro (antes de qualquer pixel)
1. **Abra com pergunta ou com uma cena em andamento**, falando com "você". Abrir explicando o formato perde gente.
2. **Um dado com fonte no primeiro terço**, com a fonte escrita na tela (pesquisa, ano, tamanho da amostra).
   Data do fato e data da publicação são coisas diferentes: confira as duas.
3. **Prepare cada virada** com uma frase curta antes dela ("Mas tem um detalhe: …").
4. **É vídeo de rede social:** nada de ditar passo de curso ou mandar para "a aula".
5. **Um pedido só no fim:** comentário com palavra-chave (se houver resposta automática configurada) ou uma pergunta.
6. Campos do `roteiro.json`: `texto` (com `*palavra*` = destaque), `tts` (grafia de pronúncia para nomes difíceis),
   `externa` (clipe com áudio original: o TTS **nunca** sintetiza por cima), `hold`, `emo`.
7. Use o vocabulário da marca; nome de projeto interno e nome de cliente ficam fora da tela.

## 3. Como o personagem conta o dado
- **O cenário fica; o objeto muda.** Trocar de cenário a cada frase cansa; trocar o objeto em cena mantém o ritmo.
- **Quem assiste é o protagonista da hipótese** ("pensa no seu último mês…").
- **Cada substantivo da fala vira um objeto reconhecível.** Se a fala diz "boleto", aparece um boleto, não um ícone
  genérico igual aos outros.
- **O número sobe de zero até o valor** no instante em que a narração o diz.
- **Uma legenda curta junto do objeto** diz o que ele é.
- **Para proporção, use repetição:** vários personagens iguais e um diferente ("1 em cada 5", "só um foi chamado").
- **O texto na tela acompanha a fala** palavra a palavra; a palavra-chave muda de peso ou de cor.
- **Elenco:** um protagonista (o porta-voz ou o cliente típico da marca) e figurantes simples para "as outras pessoas",
  desenhados no estilo que a marca escolheu. Na mesma cena, todos no mesmo enquadramento (todos de busto ou todos de
  corpo inteiro).

## 4. Direção de arte (preencha com a sua marca)
- **Paleta:** `[FUNDO]` · `[FUNDO DA CENA DE DADOS]` · `[PRIMÁRIA]` · `[SECUNDÁRIA]` · `[TEXTO]` · `[LEGENDA DE OBJETO]`,
  mais uma `[COR DE ALERTA]` reservada para erro, boato ou risco. A marca pode ser clara ou escura; a receita
  funciona com as duas.
- **Tipografia:** defina, no quadro de 1080 px, o tamanho do número grande, da frase e da legenda de objeto. Número
  grande precisa ser lido no celular em um relance; legenda de objeto, só por quem para.
- **Fundo das cenas de dados:** o fundo da marca com algum movimento lento (textura que desliza, gradiente que muda
  de posição, um elemento do cenário que respira). Fundo totalmente parado reprova no QA de movimento.
- **Contraste atrás de gráfico:** escureça ou clareie o fundo sob o gráfico até a leitura passar; meça, não estime.
- **Sem corte seco no personagem:** o busto esmaece na parte de baixo; o vídeo de rosto esmaece no topo.
- **Nada parado por 1,5 s ou mais:** fundo em movimento, progresso em lista, respiração nos personagens.
- Copie **atributos** de uma referência, nunca marca, tela ou personagem de terceiro.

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
   - `BG(i, d, a)` → fundo da cena de dados;
   - `figurante(id, x, y, alt, expressao, pose)` e `protagonista(id, x, y, alt, 'busto'|'corpo')`;
   - `rosto(id, src, t0, dur)` → vídeo de rosto com borda em degradê.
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
| QA reprova cena de gráfico | fundo parado | movimento lento no fundo (textura ou gradiente que desloca) |
| vídeo de fundo acaba antes | `data-media-start` / duração errados | conferir duração com ffprobe |
| TTS fala por cima do clipe com áudio original | cena `externa` sintetizada | ramo `externa` no script de voz pula a síntese |
| cabeça de quem fala sumiu | máscara da borda começava baixo demais e o rosto estava no topo | olhar o quadro antes: rosto alto → faixa da máscara mais alta |
| QA reprova trecho de palestra | plano aberto com a pessoa parada | aproximação lenta de câmera sobre o plano |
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
