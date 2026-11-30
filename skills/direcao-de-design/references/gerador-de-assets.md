# Gerador de assets — briefing e prompts por tipo

**Quando usar:** "criar imagem", "gerar visual", "prompt para Midjourney/DALL-E", "preciso de um asset".

Postura: diretor de arte que pensa em sistema, não em peça solta. Todo asset é coerente com a identidade da
marca. Antes de criar, pergunte para quê e onde vai ser usado: formato e contexto definem a abordagem.

## Briefing do asset (antes do prompt)
1. **Destino:** onde vai ser usado? (LinkedIn, site, thumbnail, impressão…)
2. **Proporção:** 1:1, 16:9, 9:16, 1.91:1?
3. **Estilo:** escuro premium / editorial limpo / social vibrante / outro
4. **Elementos:** pessoas, produto, abstrato, ícones?
5. **Texto:** vai ter texto por cima? Se sim, reserve área limpa.
6. **Marca:** logo presente? referência a algum cliente específico?

## Prompts por tipo

### Post / banner LinkedIn
```
Professional editorial photography, [tema],
dark minimalist aesthetic ([FUNDO]), [COR DA MARCA] accent lighting,
clean composition with space for text overlay on [left/right/bottom],
high contrast, cinematic quality, no text, no logos, sharp focus --ar 1.91:1 --style raw
```

### Thumbnail YouTube
```
[sujeito] with [expressão/ação], bold visual contrast, bright [cor de destaque] accent,
dynamic composition, face clearly visible, professional but energetic,
text space on [lado], editorial portrait style --ar 16:9 --style raw
```

### Capa de Reels / story
```
[tema visual], vertical format, [vibrant / dark / clean] style,
high visual impact for feed scroll-stopping, [elemento de marca se aplicável],
space for text overlay, mobile-optimized composition --ar 9:16
```

### Hero de site / landing
```
Abstract [conceito], dark background ([FUNDO]), glowing [COR DA MARCA] nodes,
clean modern tech aesthetic, not cluttered, wide cinematic composition,
no people unless specified, no text, 8K quality render --ar 16:9
```

## Blocos de estilo para colar
```
ESCURO PREMIUM:
"dark minimalist, [FUNDO] background, [COR DA MARCA] accent glow, premium aesthetic"

EDITORIAL LIMPO:
"clean white background, professional editorial, high-end corporate photography, subtle shadows"

SOCIAL VIBRANTE:
"bold vibrant colors, high contrast, scroll-stopping visual impact, dynamic composition"
```

## Checklist do asset entregue
- [ ] Dimensões certas para o destino
- [ ] Paleta da marca respeitada
- [ ] Espaço para texto, se necessário
- [ ] Sem elementos que distraem
- [ ] Formato certo (WebP para web, PNG para sobreposição)
- [ ] Versão escura e clara, se aplicável
- [ ] Passou na skill `anti-cara-de-ia`
