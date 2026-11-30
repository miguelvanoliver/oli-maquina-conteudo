# Outras skills da comunidade

O kit já cobre estas áreas com skills próprias. As de outros autores abaixo são alternativas ou complementos, se você quiser
comparar abordagens.

Estas skills não são nossas. Por isso ficam aqui como **lista com link**, e não copiadas: você instala a versão oficial,
sempre atualizada, e segue a licença do autor. Antes de instalar qualquer skill, leia o código. Uma skill roda com as
permissões do seu agente.

Como instalar uma skill no Claude Code: copie a pasta da skill (a que tem o `SKILL.md`) para `~/.claude/skills/`
(vale para todos os projetos) ou para `.claude/skills/` do projeto. Quando o autor oferece um comando próprio, ele
aparece na tabela.

## Design e site

| Skill | Para quê | Repositório | Licença |
|---|---|---|---|
| **taste-skill** | direção de arte de site e app sem cara de template | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) · `npx skills add Leonxlnx/taste-skill` | MIT |
| **Emil Kowalski** (animate, review-animations, apple-design…) | decidir se e como animar uma interface, revisar e cortar excesso | [emilkowalski/skills](https://github.com/emilkowalski/skills) · `npx skills add emilkowalski/skills` | MIT |
| **GSAP oficiais** (gsap-core, gsap-timeline, gsap-scrolltrigger…) | animação de site com GSAP: sequências, rolagem, React | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT |
| **anatomy** | figura técnica isométrica em SVG para explicar como algo funciona | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | MIT |
| **Stitch** (design-md, enhance-prompt, react-components…) | da imagem ou esboço da tela até o código | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Apache-2.0 |
| **Scrolltide AI Studio** | site em que a rolagem faz algo acontecer (filme no scroll, parallax) | [scrolltide/ai-studio-skill](https://github.com/scrolltide/ai-studio-skill) · `/plugin marketplace add scrolltide/ai-studio-skill` | licença dupla: as instruções são MIT; os modelos da pasta `library/` são do autor e **não podem ser revendidos nem redistribuídos** como template |
| **canvas-design**, **theme-factory** | arte estática em PNG/PDF; temas de cor e fonte para materiais | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (confira o `LICENSE` de cada pasta) |

## Vídeo e apresentação

| Skill | Para quê | Repositório | Licença |
|---|---|---|---|
| **video-use** | edita gravação bruta até o vídeo final: corta vícios e silêncios, cor, legenda | [browser-use/video-use](https://github.com/browser-use/video-use) | MIT |
| **frontend-slides** | apresentação em HTML com animação | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | MIT |
| **pptx** | apresentação em PowerPoint | [anthropics/skills](https://github.com/anthropics/skills) | licença própria da Anthropic: use, mas leia os termos antes de redistribuir |

## Instagram e redes

| Skill | Para quê | Repositório | Licença |
|---|---|---|---|
| **ig-*** (ig-reel, ig-caption, ig-carousel, ig-story, ig-viral, ig-human…) | roteiro de reel, legenda, carrossel, stories, plano semanal, respostas. Não publica sozinha | [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | MIT |

> Observação para quem escreve em português: os detectores de gancho e de "texto de IA" das skills `ig-*` foram
> calibrados em inglês. Em português, use a nota como guia e não como veredito.
