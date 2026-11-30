# Kit de skills de criação de conteúdo

Skills para usar com o **Claude Code** (ou outro agente que leia `SKILL.md`) na produção de conteúdo: vídeo, design,
texto e redes. São genéricas: você preenche com a sua marca, o seu público e o seu nicho.

**Instalar:** copie a pasta da skill para `~/.claude/skills/` (vale em todos os projetos) ou para `.claude/skills/`
do seu projeto. O agente passa a usá-la quando o pedido combina com a descrição dela.

**Custos:** nenhuma skill daqui chama serviço pago sozinha. Quando um passo usa gerador pago, a skill manda estimar
o custo e pedir aprovação antes.

## Vídeo

| Skill | Para quê |
|---|---|
| [`producao-de-video`](producao-de-video/SKILL.md) | Pipeline técnico de produção de vídeo: reels e vídeos curtos (ffmpeg pronto para cortar, juntar voz, música, loudness, legenda, cor), vídeo narrado em motion (vendas, explicativo, manifesto), reel de… |
| [`video-ia-flow`](video-ia-flow/SKILL.md) | Escreve roteiro e prompts para gerar vídeo com IA do zero (Google Flow / Veo 3.1, clipes de ~10 s) e para editar vídeo existente por prompt (troca de cenário, VFX, talking-head que vira reel premium)… |
| [`transcrever-video`](transcrever-video/SKILL.md) | Extrai a transcrição de um vídeo público de rede social (TikTok, Instagram Reels, YouTube, X/Twitter, Facebook) a partir do link, de forma local e grátis: primeiro tenta a legenda que a plataforma já… |
| [`baixar-referencia`](baixar-referencia/SKILL.md) | Baixa vídeos PÚBLICOS de referência (YouTube, TikTok, Instagram, Pinterest, X/Twitter, Facebook, LinkedIn, Vimeo) direto na sua máquina, sem site de download, com ficha de crédito; e gera um kit de… |
| [`nuvem-de-pontos`](nuvem-de-pontos/SKILL.md) | Transforma foto em escultura de pontos de luz em 3D (pontilhismo com profundidade): a foto vira uma nuvem que respira, se desfaz como areia e voa de uma imagem para outra. |

## Design

| Skill | Para quê |
|---|---|
| [`anti-cara-de-ia`](anti-cara-de-ia/SKILL.md) | Passagem obrigatória antes de entregar qualquer peça VISUAL feita com IA (site, landing, deck, key visual, carrossel, thumbnail, imagem gerada, vídeo/motion, UI). |
| [`direcao-de-design`](direcao-de-design/SKILL.md) | Direção criativa e identidade visual orientadas a resultado: princípios de design, brand guidelines, prompts de imagem IA (Midjourney, Flux, Firefly, DALL-E), UI/UX de landing page, decks, motion de… |
| [`key-visual`](key-visual/SKILL.md) | Mantém a identidade visual de um personagem ou marca consistente em todo conteúdo: rosto fixo por imagem de referência, pilares de conteúdo, direção fotográfica, paleta, tipografia, guarda-roupa e… |
| [`imagem-para-codigo`](imagem-para-codigo/SKILL.md) | Replica uma tela fiel em HTML+CSS a partir de uma IMAGEM (print, mockup, referência ou protótipo gerado), sem cara de IA, em 5 camadas com aprovação a cada uma: wireframe, fundo, componentes, assets, tipografia. |
| [`carrossel`](carrossel/SKILL.md) | Carrosséis de Instagram (e LinkedIn) com a identidade da sua marca: sistema visual fixo, diagramação editorial, variação entre slides e exportação HTML→PNG 1080×1350. |

## Texto e redes

| Skill | Para quê |
|---|---|
| [`social-media`](social-media/SKILL.md) | Conteúdo e estratégia de redes sociais (Instagram, LinkedIn, TikTok, YouTube, X): post, legenda, roteiro de vídeo, carrossel, pauta e calendário editorial. |
| [`voz-da-marca`](voz-da-marca/SKILL.md) | Define, registra e aplica o tom de voz de uma marca nas redes: persona, vocabulário (usa / nunca usa), estruturas de gancho, regras por plataforma e checklist de validação. |
| [`texto-humano`](texto-humano/SKILL.md) | Passagem final que tira a cara de texto de IA antes de publicar: varre os sinais típicos, reescreve com voz e faz um último teste. |
| [`laboratorio-de-ganchos`](laboratorio-de-ganchos/SKILL.md) | Gera 10 primeiras linhas que param o scroll: abertura de post, headline, gancho de Reels ou thread, assunto de e-mail, frase de abertura. |
| [`pipeline-de-conteudo-social`](pipeline-de-conteudo-social/SKILL.md) | Esteira de produção de conteúdo social com estados e gates de aprovação, da pauta à publicação. |
| [`operacao-de-conteudo`](operacao-de-conteudo/SKILL.md) | Desenha a esteira de produção de conteúdo de ponta a ponta: briefing, produção em lote, aprovação humana, agendamento, publicação e análise, com gates humanos nos pontos irreversíveis. |

## Skills de terceiros

As que não são nossas ficam listadas com link oficial e licença em [TERCEIROS.md](TERCEIROS.md).

## Licença

MIT ([LICENSE](LICENSE)). Use, adapte e distribua; mantenha o aviso de licença.
