# Prompts de imagem IA

## Estrutura de um prompt
```
[Quem ou o quê] + [fazendo o quê] + [onde] +
[luz] + [câmera e enquadramento] + [tipo de imagem] +
[proporção] + [o que excluir]
```
Descreva o lugar e a luz como eles são de verdade. Adjetivo de qualidade ("premium", "8K", "stunning") não
melhora a imagem e puxa para a estética de banco de imagens.

## Modelos (troque os colchetes)

Cada modelo traz um exemplo preenchido com um negócio inventado. Os exemplos mostram o nível de detalhe; não são
estética recomendada.

### Thumbnail de vídeo (YouTube / LinkedIn)
```
[Pessoa da marca] [no meio de uma ação do ofício], [lugar de trabalho real],
[luz do lugar], [distância da câmera], subject off-center to leave room for the title on the [left/right],
documentary photo, no text --ar 16:9 --style raw
```
Exemplo fictício (estúdio de pilates):
```
Pilates instructor adjusting a student's foot on a reformer, small studio with wooden floor and worn springs,
late afternoon light through blinds, medium shot from the side, instructor on the right third,
documentary photo, no text --ar 16:9 --style raw
```

### Topo de landing page
```
[O produto ou o serviço acontecendo], [onde acontece], [luz], [ângulo],
negative space on the [left/right] for the headline, [tipo de foto], no text --ar 16:9
```
Exemplo fictício (oficina de bicicleta):
```
Mechanic's hands truing a bicycle wheel on a stand, cluttered workshop bench with chain grease and spare spokes,
cold overhead tube light mixed with daylight from the open door, low angle from the bench, wheel on the right,
empty wall on the left for the headline, documentary photo, no text --ar 16:9
```

### Post da marca
```
[Objeto ou momento da marca] on [superfície real], [luz], [ângulo],
[cor da marca presente num objeto da cena, não num filtro], room for text at the [top/bottom] --ar 4:5
```
Exemplo fictício (floricultura):
```
Bundle of dahlias wrapped in brown paper on a zinc counter, wet leaves on the counter, side light from a shop window,
shot from above at an angle, the shop's mustard ribbon tying the bundle, empty counter space at the bottom --ar 4:5
```

### Foto de celular (orgânica)
```
Phone photo, [quem] [fazendo o quê] in [lugar comum], uneven framing, mixed indoor light,
caught mid-action, not posed, no logos visible
```
Exemplo fictício (oficina de bicicleta):
```
Phone photo, a customer squeezing the tire of her repaired bike outside the shop door, uneven framing,
overcast daylight, caught mid-action, not posed, no logos visible
```

## Direção visual: escolha uma por marca e mantenha

Três direções possíveis, descritas por atributo. A marca escolhe uma e anota no seu guia (`brand-guidelines-modelo.md`).

**Documental**
- Foto do lugar real, com a luz que ele tem.
- Gente trabalhando, raramente olhando para a câmera.
- Cor quase sem tratamento.

**Cartaz**
- Cor chapada de fundo, uma ou duas cores da marca.
- Tipografia grande, legível sem abrir o post.
- Uma foto recortada ou nenhuma.

**Mesa de produto**
- Produto sobre superfície de verdade (madeira, pedra, tecido), fora do centro.
- Luz de janela de um lado só, sombra visível.
- Fundo do próprio ambiente, levemente desfocado.

## Midjourney: parâmetros
| Parâmetro | Uso | Exemplo |
|---|---|---|
| `--ar` | proporção | `--ar 16:9` · `--ar 4:5` · `--ar 9:16` |
| `--style raw` | menos "artístico", mais fotográfico | use em foto |
| `--stylize` | força do estilo do gerador (0–1000) | valor baixo para foto natural |
| `--chaos` | variação entre as opções (0–100) | valor médio para explorar |
| `--no` | excluir | `--no text, watermark, logo` |
| `--seed` | reproduzir um resultado | copie a seed do resultado aprovado |

Confira a documentação atual do gerador: parâmetros mudam entre versões.

## Geradores por instrução (texto corrido)
```
Make a [formato] image. It shows [descrição da cena, com lugar, luz e ação].
Colors: [cores da marca e onde aparecem na cena]. Mood: [atmosfera em 3 palavras].
Leave out: any text, watermarks, logos, distorted hands or faces.
Size: [proporção].
```

**Qual escolher:**
- gerador por instrução: cena com muitos detalhes que precisam estar todos lá;
- Midjourney: controle fino de estilo fotográfico;
- Firefly: quando a licença comercial do material de treino importa.

## Peças de marketing

### Anúncio de produto (1:1 ou 4:5)
```
[Produto] on [superfície real da marca], placed off-center, [luz de um lado], visible shadow,
[um objeto de contexto que conta onde o produto é usado], no text --ar 4:5 --style raw
```

### Fundo de story/Reels com espaço para texto
```
Close-up photo of [textura real da marca: parede, papel, tecido, bancada], [luz],
large calm area in the middle third for text --ar 9:16
```

### Cabeçalho de e-mail
```
Wide photo of [cena da marca], subject on the right, calm area on the left for text,
[luz], no text in image --ar 3:1
```

Antes de entregar qualquer imagem gerada, passe a skill `anti-cara-de-ia`.
