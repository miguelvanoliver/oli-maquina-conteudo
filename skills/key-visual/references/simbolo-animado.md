# Símbolo animado por estados (orbe, mascote, ícone vivo)

Muitas marcas que falam de IA ou de produto digital usam um símbolo animado como "rosto" do produto:
um orbe, uma forma, um pequeno mascote. Ele vale para site, app, vídeo, Reels, GIF, carrossel animado,
estático, thumbnail e ícone. Este arquivo descreve o padrão para montar o seu.

## 1. Um motor só
Um único código gera o símbolo em todo canal, para que o orbe do site seja igual ao do vídeo e ao do post.
- **Canvas 2D ou WebGL, sem dependências.** Uma função `criarSimbolo(canvas, params, opcoes)`.
- **Modo ao vivo** (site/app): loop próprio que dorme quando a aba está oculta.
- **Modo manual** (vídeo): uma função `em(t)` desenha o quadro do instante `t`. O render fica determinístico:
  o mesmo `t` gera o mesmo quadro, que é o que render quadro a quadro exige.
- **Parâmetros mínimos:** `estado`, `cor` (luz/frente), `cor2` (profundidade/fundo), `densidade`,
  `deformacao` (fluidez), `brilho`, `velocidade`.
- Quem usa **copia** o arquivo do motor junto com o número da versão. Mudança vira versão nova no original.

## 2. Estados = momentos
Cada estado comunica um momento do produto. Exemplo de mapa:

| Estado | Momento | Desenho sugerido |
|---|---|---|
| Presença | marca, repouso | superfície líquida com ondas que viajam e reflexo |
| Pensando | processando | nuvem de partículas com fiapos que escorrem |
| Lendo | consultando memória | esfera em latitudes pontilhadas que ondula |
| Ouvindo | entrada de voz | anéis empilhados que reagem ao volume |
| Executando | tarefa em andamento | partículas em órbitas inclinadas |
| Buscando | pesquisa | esfera calma com uma faixa de luz percorrendo |
| Conectando | integrações | nós na esfera com pulsos nas ligações |
| Aguardando | espera | anel que respira e solta ondas |

Comece com 3 ou 4 estados. Acrescente só quando um momento novo do produto pedir.

## 3. Paletas por uso
Uma paleta principal (a da marca) e, se fizer sentido, uma por área do produto. Para cada uma: `cor`,
`cor2`, estado padrão e fundo de referência. Partícula próxima puxa para o branco; a do fundo fica na cor
de profundidade.

## 4. Biblioteca pronta (loops que emendam em si)
Renderize cada estado em loop de ~6 s que fecha no primeiro quadro:
- MP4 1:1 com fundo da marca (Reels, stories, carrossel em vídeo);
- WebM com transparência (sobrepor em edição e no site);
- GIF leve, ~480 px (e-mail, documentos);
- PNG transparente 1080 (estático, thumbnail, capa).

## 5. Regras de uso
**Faça:**
- um símbolo por cena, com respiro em volta (pelo menos 30% do lado livre);
- estado coerente com o que a narração ou o texto diz (ouvindo → Ouvindo; resultado → Executando/Conectando);
- troca de estado num corte ou numa fala, nunca piscando entre estados;
- fundo escuro, ou transparente sobre imagem escura;
- movimento sempre vivo, com easing real; respeitar `prefers-reduced-motion` no site (pose parada).

**Não faça:**
- símbolo chapado de CSS (anel duro, gradiente parado);
- texto em cima do núcleo;
- esticar (sempre na proporção original);
- recolorir fora das paletas sem motivo de marca;
- usar o símbolo da sua marca em material de cliente.
