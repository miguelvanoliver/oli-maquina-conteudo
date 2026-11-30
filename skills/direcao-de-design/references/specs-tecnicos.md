# Especificações técnicas de design

## Exportação por destino

### Web / digital
| Asset | Formato | Resolução | Qualidade |
|---|---|---|---|
| Hero | WebP + JPG de reserva | até 1920 px de largura | 85% |
| Thumbnail | WebP | 800×450 | 80% |
| Ícone/logo | SVG | — | — |
| Favicon | ICO + PNG | 16/32/64/180 px | — |
| OG Image (compartilhamento) | JPG ou PNG | 1200×630 | 90% |

### Impressão / PDF
| Asset | Formato | Resolução | Perfil de cor |
|---|---|---|---|
| Logo para impressão | PDF ou EPS vetorial | — | CMYK |
| Folheto/proposta | PDF A4 | 300 DPI | CMYK ou sRGB |
| Apresentação | PPTX ou PDF | 1920×1080 | RGB |

### Redes sociais
| Plataforma | Feed | Stories/Reels | Capa |
|---|---|---|---|
| Instagram | 1080×1080 (1:1) ou 1080×1350 (4:5) | 1080×1920 | — |
| Facebook | 1200×630 (link) | 1080×1920 | 820×312 |
| LinkedIn | 1200×627 (link) ou 1080×1080 | — | 1584×396 |
| X | 1200×675 ou 1080×1080 | — | 1500×500 |
| YouTube | 1280×720 (thumbnail) | 1080×1920 (Short) | 2560×1440 |
| TikTok | 1080×1920 | — | — |

Zonas seguras em vertical: deixe livres ~250 px em cima e embaixo nos Stories e ~300 px no TikTok.
Thumbnail do YouTube: o texto tem de ser legível com a imagem a 100 px de largura.
As medidas das plataformas mudam: confira a documentação oficial antes de uma campanha grande.

### Web e mídia digital
| Uso | Dimensões | Formato | Peso máximo |
|---|---|---|---|
| OG Image | 1200×630 | JPG/PNG | 300 KB |
| Hero de landing | 1920×1080 | WebP | 200 KB |
| Banner display | 728×90 | PNG/GIF | 150 KB |
| Cabeçalho de e-mail | 600×200 | JPG | 100 KB |

### Logo: entregáveis obrigatórios
- SVG vetorial (fonte da verdade)
- PNG 2× (ícone com pelo menos 512×512)
- PNG com fundo transparente
- versão para fundo escuro e versão para fundo claro
- versão monocromática
- área de proteção: 1× a altura do elemento central em todos os lados

## Figma — organização

### Páginas
```
1: Design System   (cores e tokens, tipografia, componentes base, ícones)
2: Desktop
3: Mobile
4: Assets exportados
5: Exploração / rascunhos
```

### Nomes de camadas
```
Componentes: [tipo]/[variante]/[estado]        Button/Primary/Hover
Frames:      [dispositivo]-[página]-[versão]   Mobile-Dashboard-v1
Assets:      [categoria]-[nome]-[dimensões]    social-linkedin-banner-1584x396
```

## Tokens em CSS (estrutura; troque os valores pela sua marca)
```css
:root {
  /* Cores */
  --color-bg: [FUNDO];
  --color-bg-secondary: [FUNDO 2];
  --color-primary: [COR DA MARCA];
  --color-secondary: [SECUNDÁRIA];
  --color-success: [POSITIVO];
  --color-warning: [ALERTA];
  --color-text: [TEXTO];
  --color-text-secondary: [TEXTO 2];
  --color-border: [BORDA];

  /* Tipografia */
  --font-sans: '[FONTE DE CORPO]', -apple-system, system-ui, sans-serif;
  --font-mono: '[FONTE MONO]', ui-monospace, monospace;
  --text-xs: 0.75rem;   /* 12px */
  --text-sm: 0.875rem;  /* 14px */
  --text-base: 1rem;    /* 16px */
  --text-lg: 1.125rem;  /* 18px */
  --text-xl: 1.25rem;   /* 20px */
  --text-2xl: 1.5rem;   /* 24px */
  --text-3xl: 1.875rem; /* 30px */
  --text-4xl: 2.25rem;  /* 36px */

  /* Espaçamento (escala de 4 px) */
  --space-1: 0.25rem; --space-2: 0.5rem; --space-4: 1rem; --space-6: 1.5rem;
  --space-8: 2rem;    --space-12: 3rem;  --space-16: 4rem;

  /* Raios: varie por função, não use o mesmo em tudo */
  --radius-sm: 0.25rem; --radius-md: 0.5rem; --radius-lg: 0.75rem; --radius-full: 9999px;

  /* Sombras */
  --shadow-card: 0 4px 24px rgba(0, 0, 0, 0.4);
  --shadow-glow: 0 0 20px color-mix(in srgb, var(--color-primary) 30%, transparent);
}
```

## Ferramentas de design (referência)
| Ferramenta | Uso |
|---|---|
| Figma | UI, protótipo, design system |
| Canva | peças sociais e apresentações rápidas |
| Adobe Firefly | geração de imagem com segurança comercial |
| Midjourney | imagem de alta qualidade para marketing |
| Geradores por instrução (DALL-E e afins) | conceitos e variações rápidas |
| CapCut | edição de vídeo social |
| DaVinci Resolve | edição profissional |
| Lottie | animação para web |

Ferramenta paga por uso: estime o custo e peça aprovação antes.

## Checklist de entrega de asset
- [ ] Arquivo organizado (camadas nomeadas, grupos lógicos)
- [ ] Dimensões certas para o destino
- [ ] Formato certo (WebP para web, PDF vetorial para impressão)
- [ ] Perfil de cor certo (sRGB digital, CMYK impressão)
- [ ] Fontes embutidas ou convertidas em contorno (PDF)
- [ ] Versão escura e clara, se aplicável
- [ ] Arquivo-fonte (.fig, .ai, .psd) entregue junto
