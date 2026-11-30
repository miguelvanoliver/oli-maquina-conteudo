# Kit de skills de criação de conteúdo

**25 skills** para usar com o **Claude Code** (ou outro agente que leia `SKILL.md`): vídeo, motion, design,
Instagram, apresentação e texto. São genéricas: você preenche com a sua marca, o seu público e o seu nicho.

**Instalar:** copie a pasta da skill para `~/.claude/skills/` (vale em todos os projetos) ou para `.claude/skills/`
do projeto. O passo a passo completo está no [README principal](../README.md#como-usar-as-skills).

**Custos:** nenhuma skill daqui chama serviço pago sozinha. Quando um passo usa gerador pago, a skill manda estimar
o custo e pedir aprovação antes.

## Vídeo

| Skill | Para quê |
|---|---|
| [`producao-de-video`](producao-de-video/SKILL.md) | Pipeline técnico de produção de vídeo: reels e vídeos curtos (ffmpeg pronto para cortar, juntar voz, música, loudness, legenda, cor), vídeo narrado em motion (vendas, explicativo… |
| [`video-ia-flow`](video-ia-flow/SKILL.md) | Escreve roteiro e prompts para gerar vídeo com IA do zero (Google Flow / Veo 3.1, clipes de ~10 s) e para editar vídeo existente por prompt (troca de cenário, VFX, talking-head que vira… |
| [`transcrever-video`](transcrever-video/SKILL.md) | Extrai a transcrição de um vídeo público de rede social (TikTok, Instagram Reels, YouTube, X/Twitter, Facebook) a partir do link, de forma local e grátis: primeiro tenta a legenda que a… |
| [`baixar-referencia`](baixar-referencia/SKILL.md) | Baixa vídeos PÚBLICOS de referência (YouTube, TikTok, Instagram, Pinterest, X/Twitter, Facebook, LinkedIn, Vimeo) direto na sua máquina, sem site de download, com ficha de crédito; e gera… |

## Motion

| Skill | Para quê |
|---|---|
| [`animacao-de-site`](animacao-de-site/SKILL.md) | Escreve e corrige animação de site com GSAP — tweens, curvas, stagger, timeline com parâmetro de posição, ScrollTrigger (pin, scrub, gatilhos), plugins (SplitText, Flip, ScrollSmoother… |
| [`revisao-de-animacao`](revisao-de-animacao/SKILL.md) | Decide SE e COMO animar uma interface e revisa o movimento que já existe — propósito de cada animação, duração e curva por tipo de movimento, molas, entrada e saída, microinterações, corte… |

## Design e site

| Skill | Para quê |
|---|---|
| [`direcao-de-arte-de-site`](direcao-de-arte-de-site/SKILL.md) | Define a direção de arte de um site, landing ou app antes e durante a construção — pesquisa de referências traduzida em atributos, uma direção comprometida (paleta com papéis, tipografia… |
| [`site-com-rolagem`](site-com-rolagem/SKILL.md) | Planeja e constrói página em que a rolagem faz algo acontecer — escolhe UM momento de rolagem por página e implementa o padrão certo (sequência de quadros no canvas, camadas em parallax… |
| [`anti-cara-de-ia`](anti-cara-de-ia/SKILL.md) | Passagem obrigatória antes de entregar qualquer peça VISUAL feita com IA (site, landing, deck, key visual, carrossel, thumbnail, imagem gerada, vídeo/motion, UI). |
| [`direcao-de-design`](direcao-de-design/SKILL.md) | Direção criativa e identidade visual orientadas a resultado: princípios de design, brand guidelines, prompts de imagem IA (Midjourney, Flux, Firefly, DALL-E), UI/UX de landing page, decks… |
| [`key-visual`](key-visual/SKILL.md) | Mantém a identidade visual de um personagem ou marca consistente em todo conteúdo: rosto fixo por imagem de referência, pilares de conteúdo, direção fotográfica, paleta, tipografia… |
| [`imagem-para-codigo`](imagem-para-codigo/SKILL.md) | Replica uma tela fiel em HTML+CSS a partir de uma IMAGEM (print, mockup, referência ou protótipo gerado), sem cara de IA, em 5 camadas com aprovação a cada uma: wireframe, fundo… |
| [`carrossel`](carrossel/SKILL.md) | Carrosséis de Instagram (e LinkedIn) com a identidade da sua marca: sistema visual fixo, diagramação editorial, variação entre slides e exportação HTML→PNG 1080×1350. |

## Instagram

| Skill | Para quê |
|---|---|
| [`instagram-reel`](instagram-reel/SKILL.md) | Roteiro de Reel do Instagram a partir de uma ideia crua: abertura em três canais (imagem, fala, texto na tela), mapa de retenção por perguntas abertas, ritmo de cortes, texto na tela, fecho… |
| [`instagram-legenda-e-stories`](instagram-legenda-e-stories/SKILL.md) | Texto de apoio do Instagram: legenda (linha visível antes do corte, corpo que acrescenta, ação, hashtags com parcimônia, texto alternativo), sequência de stories (roteiro quadro a quadro… |
| [`instagram-perfil-e-plano`](instagram-perfil-e-plano/SKILL.md) | Auditoria de perfil do Instagram (nome, bio, link, destaques, fixados, grade, consistência) e plano da semana a partir de uma ideia central, com pesquisa do que funciona no nicho sem copiar ninguém. |
| [`instagram-comunidade`](instagram-comunidade/SKILL.md) | Rascunha respostas a comentários e mensagens diretas do Instagram na voz da marca: triagem por intenção e risco (dúvida, elogio, crítica, interessado em comprar, provocação, golpe), modelos… |

## Apresentação

| Skill | Para quê |
|---|---|
| [`apresentacao-html`](apresentacao-html/SKILL.md) | Monta um deck de apresentação em HTML de um arquivo só, que roda offline no palco: slides 16:9 que escalam para qualquer tela, navegação por teclado e passador, transições sóbrias, fontes e… |
| [`apresentacao-pptx`](apresentacao-pptx/SKILL.md) | Gera decks de PowerPoint (.pptx) por código com python-pptx, com layout que não quebra quando o arquivo é aberto. |
| [`figura-tecnica`](figura-tecnica/SKILL.md) | Desenha figura técnica isométrica em SVG para explicar como um sistema funciona (arquitetura, fluxo, processo, produto por dentro), pronta para landing page, post, aula ou PDF. |

## Texto e operação

| Skill | Para quê |
|---|---|
| [`social-media`](social-media/SKILL.md) | Conteúdo e estratégia de redes sociais (Instagram, LinkedIn, TikTok, YouTube, X): post, legenda, roteiro de vídeo, carrossel, pauta e calendário editorial. |
| [`voz-da-marca`](voz-da-marca/SKILL.md) | Define, registra e aplica o tom de voz de uma marca nas redes: persona, vocabulário (usa / nunca usa), estruturas de gancho, regras por plataforma e checklist de validação. |
| [`texto-humano`](texto-humano/SKILL.md) | Passagem final que tira a cara de texto de IA antes de publicar: varre os sinais típicos, reescreve com voz e faz um último teste. |
| [`pipeline-de-conteudo-social`](pipeline-de-conteudo-social/SKILL.md) | Esteira de produção de conteúdo social com estados e gates de aprovação, da pauta à publicação. |
| [`operacao-de-conteudo`](operacao-de-conteudo/SKILL.md) | Desenha a esteira de produção de conteúdo de ponta a ponta: briefing, produção em lote, aprovação humana, agendamento, publicação e análise, com gates humanos nos pontos irreversíveis. |

## Outras skills da comunidade

Skills de outros autores que combinam com este kit, com link oficial e licença: [TERCEIROS.md](TERCEIROS.md).

## Licença

MIT ([LICENSE](LICENSE)), autoria OLI Growth. Use, adapte e distribua; mantenha o aviso de licença.
