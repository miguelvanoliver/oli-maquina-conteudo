# Modelo de prompt por pilar

Um arquivo, um modelo. Copie o bloco, troque os campos entre colchetes e escolha a cena do pilar.
Os prompts ficam em inglês porque a maioria dos geradores de imagem e vídeo responde melhor assim.

## Modelo base (serve para qualquer gerador de imagem)

```
[Upload reference image: <arquivo da âncora>]

[DESCRIÇÃO FÍSICA FIXA], [expressão do momento],
visible pores, slight skin unevenness, [detalhe físico do pilar: sweat / screen glow / natural shine],
no beauty filter, no skin smoothing.

Scene: [cenário], [elementos de fundo], [fonte de luz e direção].

Wardrobe: [look do contexto], no large third-party logos.

Cinematography: [atributos de câmera: tight close-up / kinetic tracking / wide establishing],
[lente: 24-35mm ambiente · 50mm editorial · 85mm retrato], [profundidade de campo].

Color grade: [quente/frio, contraste, grão, split toning].

Aspect ratio: [9:16 / 4:5 / 1:1 / 16:9]
Camera: [ângulo: low angle for authority / slightly above eye level / 3-4 from the right].
Quality: photorealistic, ultra HD.
Negative: no text overlays, no watermarks, no beauty filter, no plastic skin, [estéticas proibidas da marca].
```

## Pilares de exemplo (fictícios, ajuste aos seus)

### Corpo / ação
- **Expressão:** foco intenso no meio do esforço.
- **Cenário:** academia industrial escura cedo, uma luz única de cima criando sombra dura no rosto.
- **Câmera:** close fechado nos olhos e mandíbula, 85 mm, levemente de baixo para cima.
- **Cor:** realces quentes, sombras frias e fundas, leve dessaturação, grão.
- **Variações de cena:** antes (preparação, olhar focado) · durante (esforço visível, controle) · depois (exausto, inteiro).
- **Som:** batida pesada, graves fortes, sem letra, 130–150 BPM.

### Mente / leitura
- **Expressão:** calma, olhar baixo no livro ou perdido na janela.
- **Cenário:** café minimalista ou escritório em casa, luz natural de um lado, bokeh quente.
- **Câmera:** close editorial íntimo, 50 mm, 3/4, um pouco acima da linha dos olhos; livro em primeiro plano.
- **Cor:** quente, fim de tarde, vinheta suave.
- **Variações:** lendo · anotando (caderno aberto) · pensando (livro fechado no peito) · gesticulando com o livro.
- **Som:** lo-fi minimalista, piano esparso, ambiente.

### Movimento / viagem
- **Expressão:** presente, observando o horizonte ou andando com intenção.
- **Cenário:** terminal de aeroporto no fim de tarde, terraço com skyline, plataforma de trem com borrão, trilha ao nascer do sol.
- **Câmera:** plano aberto em que o ambiente domina, sujeito no terço inferior ou lateral, 24–35 mm.
- **Cor:** viva porém cinematográfica, névoa atmosférica, laranja/azul suave. Nada de clichê de turista.
- **Variações:** silhueta contra a janela · olhando para cima na cidade · pequeno na paisagem · trabalhando com vista.
- **Som:** ambiente cinematográfico, pad de sintetizador, batida mínima.

### Tecnologia / sistemas
- **Expressão:** analisando dados, concentrado.
- **Cenário:** escritório escuro à noite, monitores desfocados com painéis e código, luz de tela na cor de acento
  iluminando o rosto de frente, luz quente de luminária de contorno por trás.
- **Elementos opcionais (com moderação):** HUD sutil nas bordas, grade discreta no fundo.
- **Câmera:** 50–85 mm, leve contra-plongée.
- **Cor:** sombras profundas, realce na cor de acento, um toque da cor de destaque em detalhe metálico.
  Contido: nada de cyberpunk caricato, nada de anime.
- **Variações:** digitando · monitorando vários processos · plano aberto do setup.
- **Som:** eletrônico frio, sintetizador escuro, techno mínimo.

### Estilo / presença
- **Expressão:** neutra e confiante, olhar direto para a câmera.
- **Cenário:** arquitetura com muito espaço negativo: concreto aparente com uma luz, saguão de mármore, galeria vazia.
- **Guarda-roupa:** 2–4 looks definidos no key visual (formal, casual elegante, utilitário, total black).
- **Câmera:** still editorial de moda, plano médio ou 3/4, 50 mm, levemente de baixo.
- **Cor:** paleta fria e contida, pretos profundos sem esmagar, textura real do tecido.
- **Variações:** retrato parado · caminhando (travelling lateral) · detalhe (sapato, barra, chão) · reflexo em vidro.
- **Som:** jazz moderno, R&B instrumental.

## Texto que acompanha a imagem
- Escreva na voz da marca (skill `voz-da-marca`, se instalada) e passe pela revisão anti-IA de texto.
- Uma ideia por peça; número concreto vence frase motivacional.
- Às vezes a melhor legenda é nenhuma: a imagem fala sozinha.
