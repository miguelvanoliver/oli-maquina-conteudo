# Prompts de imagem IA

## Estrutura de um prompt eficaz
```
[Sujeito principal] + [Ação/estado] + [Contexto/ambiente] +
[Estilo visual] + [Iluminação] + [Câmera/composição] +
[Qualidade] + [Negativo (o que excluir)]
```

## Modelos prontos (troque os colchetes)

### Thumbnail YouTube / LinkedIn
```
Professional [profissão] at a minimal desk with monitors showing [o que aparece nas telas],
confident expression, natural window light from left, shallow depth of field,
editorial photography style, 85mm f/1.4, sharp focus on face --ar 16:9 --style raw
```

### Hero de landing page
```
Abstract visualization of [conceito do produto] as glowing nodes on a dark background,
[COR DA MARCA] and [SECUNDÁRIA] palette, clean, no text, minimal composition,
high contrast, 8K render quality --ar 16:9
```

### Post social no estilo da marca
```
[Fundo da marca] minimalist background, single glowing element center,
[COR DA MARCA] accent lines, clean space for typography,
cinematic composition, no people, premium aesthetic --ar 1:1
```

### Estilo UGC (orgânico, humano)
```
Authentic phone-camera photo, slightly imperfect composition, natural indoor lighting,
person looking at laptop with slight smile, candid moment, not staged,
casual work environment, no logos visible, relatable and genuine mood
```

## Três estilos de referência
Escolha um por marca e mantenha.

**Escuro premium**
- Fundo quase preto; acento em uma cor viva da marca.
- Tipografia clara, peso forte, espaçamento generoso.
- Linhas finas, gradientes sutis, partículas.

**Editorial limpo** (conteúdo educativo)
- Fundo branco ou quase branco; acento escuro ou uma cor sóbria.
- Fotografia de alta qualidade, composição cuidada.

**Social vibrante** (engajamento)
- Cores vivas e coerentes (máx. 3).
- Contraste alto para leitura no feed.
- Formas simples, texto grande e legível sem clique.

## Midjourney — parâmetros
| Parâmetro | Uso | Exemplo |
|---|---|---|
| `--ar` | proporção | `--ar 16:9` · `--ar 1:1` · `--ar 9:16` |
| `--style raw` | mais fotográfico, menos "artístico" | sempre em fotografia |
| `--stylize` | força do estilo (0–1000) | `--stylize 50` para foto natural |
| `--chaos` | variação (0–100) | `--chaos 20` para explorar |
| `--quality` | qualidade do render | `--quality 2` |
| `--no` | excluir | `--no text, watermark, logo` |
| `--seed` | reproduzir resultado | copie a seed do resultado que funcionou |

## DALL-E / geradores por instrução
```
Create a [formato] image in [estilo] style. The image shows [descrição detalhada].
Color palette: [cores]. Mood: [atmosfera].
Do NOT include: any text, watermarks, logos, or distorted faces.
Technical specs: [resolução], [proporção].
```

**Qual escolher:**
- geradores por instrução: conceitos abstratos e instruções exatas;
- Midjourney: qualidade fotográfica e estética refinada;
- Firefly: assets com segurança comercial.

## Assets de marketing

### Anúncio quadrado (1080×1080)
```
Clean product showcase on white or soft gradient background, professional commercial photography,
soft shadow beneath product, slight reflection, high-end retail aesthetic, no text overlay,
centered composition, studio lighting --ar 1:1 --style raw
```

### Fundo de story/Reels
```
Abstract fluid gradient background, [cor 1] to [cor 2], smooth and clean,
suitable for text overlay, no distracting elements --ar 9:16
```

### Cabeçalho de e-mail
```
Wide banner image, [tema], minimal and clean, empty space on left side for text overlay,
brand color scheme, no text in image, photorealistic quality --ar 3:1
```

Antes de entregar qualquer imagem gerada, passe a skill `anti-cara-de-ia`.
