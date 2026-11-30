# Gerador de assets: briefing e prompts por tipo

**Quando usar:** "criar imagem", "gerar visual", "prompt para Midjourney/DALL-E", "preciso de um asset".

Pense no asset como parte do sistema da marca, nunca como peça solta. Antes de escrever o prompt, descubra onde a
imagem vai ser usada: o destino define proporção, área de texto e nível de detalhe.

## Briefing do asset (antes do prompt)
1. **Destino:** LinkedIn, site, thumbnail, impressão, anúncio?
2. **Proporção:** 1:1, 4:5, 16:9, 9:16, 1.91:1?
3. **Direção visual:** a que a marca escolheu no guia (documental, cartaz, mesa de produto, outra). Ver
   `prompts-imagem.md`.
4. **O que aparece:** pessoa, produto, lugar, detalhe?
5. **Texto por cima:** vai ter? Então reserve e descreva a área vazia no prompt.
6. **Marca:** logo entra depois, na edição, nunca gerado pela IA. Cliente identificável só com autorização.

## Prompts por tipo

Os exemplos usam negócios inventados para mostrar o nível de detalhe.

### Post / banner LinkedIn
```
[Cena real do trabalho da marca], [lugar], [luz], [ângulo],
calm area on the [left/right] for text, [direção visual da marca], no text, no logos --ar 1.91:1 --style raw
```
Exemplo fictício (escritório de contabilidade de bairro): `Accountant sorting a client's paper receipts on a
crowded desk, plants on the windowsill, morning light from the street window, shot from across the desk,
calm wall on the left for text, documentary photo, no text, no logos --ar 1.91:1 --style raw`

### Thumbnail YouTube
```
[Pessoa] [fazendo a ação do vídeo], face readable at small size, [lugar real],
[luz], subject on the [left/right] third, room for 3–4 words of title --ar 16:9 --style raw
```

### Capa de Reels / story
```
[O momento mais forte do vídeo] as a still, [lugar], [luz], vertical framing,
nothing important in the top and bottom strips covered by the app interface --ar 9:16
```

### Topo de site / landing
```
[O serviço acontecendo ou o produto em uso], [lugar], [luz], wide shot,
[área vazia para o título], no text --ar 16:9
```
Evite visual abstrato genérico (esferas, redes de pontos, "tecnologia" brilhando): ele serve para qualquer marca e
por isso não identifica nenhuma.

## Blocos de direção para colar
Escreva os seus a partir do guia da marca. Formato:
```
DIREÇÃO [NOME]:
"[tipo de foto], [luz], [onde a cor da marca aparece na cena], [o que nunca aparece]"
```
Exemplo fictício (oficina de bicicleta, direção documental):
```
"documentary workshop photo, mixed daylight and tube light, the shop's yellow only on tools and tape,
never a studio backdrop"
```

## Checklist do asset entregue
- [ ] Dimensões certas para o destino
- [ ] Paleta da marca respeitada
- [ ] Espaço para texto, se necessário
- [ ] Nada que tire o olho do assunto
- [ ] Formato certo (WebP para web, PNG para sobreposição)
- [ ] Versão para fundo escuro e claro, se aplicável
- [ ] Passou na skill `anti-cara-de-ia`
