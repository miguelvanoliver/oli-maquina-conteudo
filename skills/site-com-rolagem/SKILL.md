---
name: site-com-rolagem
description: Planeja e constrói página em que a rolagem faz algo acontecer — escolhe UM momento de rolagem por página e implementa o padrão certo (sequência de quadros no canvas, camadas em parallax, caminho SVG que se desenha, faixa lateral presa, tipografia que se move, revelações), com um único loop de rolagem (Lenis ou nativo), mídia otimizada (quadros WebP, versões retrato e paisagem), checagem por capturas a 0/25/50/75/100% no desktop e no celular, desempenho e movimento reduzido. Use quando pedirem "site em que a rolagem conta uma história", "produto girando conforme rola", "seção presa que troca", "parallax", "efeito de scroll". Não use para animação de entrada comum (veja animacao-de-site).
license: MIT
---

# Site com rolagem

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Página em que rolar faz alguma coisa acontecer. O risco desse tipo de site é virar parque de diversões: tudo mexe, nada se lê, o celular engasga. Esta skill limita a ambição a um momento bem feito e prova que ele funciona em todas as larguras.

Tudo local e gratuito (GSAP, Lenis, ffmpeg, Playwright). Se precisar gerar vídeo ou imagem com serviço pago para os quadros, estime o custo e peça aprovação antes.

## Regra de ouro: um momento por página
Escolha **um** momento de rolagem, o que carrega a ideia principal de [SUA MARCA]. O resto da página rola normal, com no máximo entradas discretas.

Por quê: cada momento preso consome atenção, altura de rolagem e processamento. Dois momentos competem; três cansam. Um momento forte, cercado de leitura tranquila, é lembrado.

Pergunta para decidir: **o que a pessoa entende melhor vendo em movimento do que lendo?** Um produto por todos os ângulos, uma transformação antes/depois, um processo em etapas, um percurso. Se a resposta for "nada", a página não precisa de momento de rolagem.

## Escolher o padrão
| Padrão | Serve para | Custo | Detalhe |
|---|---|---|---|
| **Sequência de quadros** | objeto girando, montagem, transformação filmada | alto (mídia) | `references/padroes.md` §1 |
| **Camadas em parallax** | profundidade num cenário, herói com presença | baixo | §2 |
| **Caminho que se desenha** | percurso, linha do tempo, conexão entre pontos | baixo | §3 |
| **Faixa lateral presa** | série de projetos, etapas, galeria | médio | §4 |
| **Tipografia que se move** | manifesto, frase de impacto, título que atravessa a tela | baixo | §5 |
| **Revelações** | imagem que abre, bloco que encaixa, cor que troca | baixo | §6 |

Combine no máximo um padrão principal com um de apoio (ex.: faixa lateral + títulos revelando). Mais que isso volta ao parque de diversões.

## Arquitetura: um loop de rolagem só
Toda a página deve ler a rolagem de **uma** fonte:
- **Nativo + ScrollTrigger**: padrão. Funciona com acessibilidade, busca na página e âncoras.
- **Lenis + ScrollTrigger**: quando a rolagem por roda precisa ser suavizada (sequência de quadros fica mais fluida). Integre pelo ticker do GSAP:
  ```js
  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
  ```
- Nunca dois sistemas de suavização na mesma página. Nunca um `addEventListener("scroll")` próprio desenhando ao lado do ScrollTrigger: um só loop decide o quadro.
- Com movimento reduzido ligado, não crie o Lenis (use `lenis.destroy()` se já existe).

Ferramentas de animação e limpeza em frameworks: skill irmã `animacao-de-site`.

## Mídia sem travar
**Sequência de quadros**
- Gere a sequência a partir de um vídeo com ffmpeg (local). O ffmpeg não cria pastas: crie antes, senão ele falha.
  Comandos em bash; no PowerShell a primeira linha é `New-Item -ItemType Directory -Force quadros/paisagem, quadros/retrato`.
  ```bash
  mkdir -p quadros/paisagem quadros/retrato
  ffmpeg -i entrada.mp4 -vf "fps=24,scale=1600:-2" -c:v libwebp -quality 72 quadros/paisagem/q_%04d.webp
  ffmpeg -i entrada.mp4 -vf "fps=24,crop=ih*9/16:ih,scale=900:-2" -c:v libwebp -quality 72 quadros/retrato/q_%04d.webp
  ```
- 80 a 150 quadros bastam para a maioria dos momentos. Cada quadro de 40 a 120 KB. Some o total antes de decidir: 120 quadros × 80 KB ≈ 9,6 MB. Acima de ~10 MB no celular, reduza quadros ou resolução.
- **Retrato e paisagem separados.** Celular em pé recebe a versão vertical recortada no assunto; cortar um quadro largo por CSS desperdiça bytes e perde o enquadramento.
- Carregue o primeiro quadro já com a página (é o pôster) e o resto em segundo plano, em lotes, começando pelos primeiros.
- Desenhe em `<canvas>` com `drawImage`; troque de quadro só quando o índice mudar.

**Imagens e vídeo em geral**
- `width`/`height` ou `aspect-ratio` em tudo, para a página não mudar de altura depois que a mídia chega (isso desloca todos os gatilhos).
- `loading="lazy"` fora da primeira tela; `fetchpriority="high"` no pôster do momento principal.
- Vídeo de fundo: `muted playsinline`, sem som, com pôster, e pausa fora da tela.

## Alturas e o celular
- Use `svh`/`lvh` em seções presas; `vh` pula quando a barra do navegador recolhe.
- `ScrollTrigger.config({ ignoreMobileResize: true })`.
- Distância de rolagem do momento preso: entre 1,5 e 3 alturas de tela. Mais que isso, a pessoa acha que travou.
- Dê um sinal de progresso (texto que troca, contador de etapa, barra fina) para quem está preso saber que está andando.

## Movimento reduzido
Com `prefers-reduced-motion: reduce`:
- sem pin, sem parallax, sem Lenis;
- a sequência de quadros vira uma imagem estática (o quadro mais expressivo) ou 3 a 4 quadros-chave empilhados com legenda;
- faixa lateral vira grade normal;
- texto e imagem aparecem já no estado final.
Implemente com `gsap.matchMedia()` para que a troca aconteça também se a preferência mudar com a página aberta.

## Checagem obrigatória por capturas
Rolar o site no seu monitor e achar bonito não prova nada. Capture o momento em **0%, 25%, 50%, 75% e 100%** do seu trajeto, em **desktop (1440 × 900)** e **celular (390 × 844)**, e olhe as 10 imagens lado a lado.

Procure:
- texto sobre o assunto principal ou cortado;
- quadro em branco (sequência que não carregou);
- espaço vazio depois do pin;
- elementos que deveriam ter chegado e não chegaram em 100%;
- versão retrato realmente usada no celular.

Script pronto e método em `references/checagem.md`. Rode também com movimento reduzido emulado.

## Desempenho
- Só `transform` e `opacity` nas camadas; nada de animar `top`, `height` ou `background-position`.
- Canvas do tamanho da tela vezes `devicePixelRatio` limitado a 2.
- Nenhum `blur` animado em camada grande.
- Grave no painel Performance com CPU 4× mais lenta rolando o momento inteiro. Quadros vermelhos frequentes = reduzir resolução, quadros ou camadas.

## Entrega
- Página com um momento de rolagem e o padrão escolhido justificado em uma frase.
- Pasta de mídia com o peso total anotado (desktop e celular).
- As 10 capturas (mais as de movimento reduzido) e o resultado do script.
- Declaração do que foi verificado (capturas, desempenho com CPU lenta) e do que só alguém num celular real pode confirmar (sensação de fluidez, aquecimento).

## Skills irmãs do kit
`animacao-de-site` (GSAP em detalhe), `revisao-de-animacao` (decidir se o momento se paga), `direcao-de-arte-de-site` (o visual em volta do momento).

---
Autoria: OLI Growth · Licença MIT
