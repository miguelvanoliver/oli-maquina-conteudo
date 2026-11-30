# Modelo de prompt por pilar

Um modelo base e uma ficha por pilar. Copie o bloco, troque os campos entre colchetes pelos valores do seu
`key-visual.md` e escolha a cena. Os prompts ficam em inglês porque a maioria dos geradores responde melhor assim.

## Modelo base (qualquer gerador de imagem)

```
[Upload reference image: <arquivo da âncora>]

[DESCRIÇÃO FÍSICA FIXA], [o que a pessoa está fazendo], [expressão],
real skin texture with fine pores, uneven skin tone, [detalhe físico da cena: flour on hands / sunburn / natural shine].

Scene: [lugar], [o que está ao fundo], [de onde vem a luz].
Wardrobe: [look do contexto], no large third-party logos.

Camera: [distância: detail / medium / wide], [lente aproximada], [altura da câmera], [o que fica em foco],
[static / handheld / slow push].
Finish: [tipo de foto da marca], [tratamento de cor].

Aspect ratio: [9:16 / 4:5 / 1:1 / 16:9]
Negative: [BLOCO NEGATIVO DA ANTI-CARA-DE-IA], no text, no watermark, [O QUE NUNCA da marca].
```

## Ficha de pilar (preencha uma por pilar)

```
Pilar:              [NOME]
O que a peça mostra: [ação ou resultado]
Cenários possíveis:  [2 a 4 lugares reais da marca]
Câmera:              [distância e altura preferidas neste pilar]
Luz e cor:           [fonte de luz e tratamento]
Variações de cena:   [3 a 4 momentos diferentes do mesmo assunto]
Som (se for vídeo):  [ambiente real, trilha, ou nada]
```

## Exemplo fictício: ateliê de cerâmica

Inventado para mostrar a ficha preenchida. Não use como estética padrão.

### Torno
- **O que mostra:** a peça subindo entre as mãos.
- **Cenários:** bancada do torno, balde de água turva, avental sujo.
- **Câmera:** detalhe das mãos, um pouco acima, 50 mm; o rosto pode sair do quadro.
- **Luz e cor:** janela do lado esquerdo, cor real do barro.
- **Variações:** centralizar o barro · abrir a peça · puxar a parede · cortar com o fio.
- **Som:** o próprio torno e a água; sem trilha.

### Forno
- **O que mostra:** o momento de descobrir como o esmalte saiu.
- **Cenários:** porta do forno aberta, prateleira com peças queimadas, luvas térmicas.
- **Câmera:** plano médio de lado, altura do peito.
- **Luz e cor:** luz de teto do ateliê; cor do esmalte fiel, sem correção.
- **Variações:** abrindo a porta · segurando a primeira peça · comparando duas peças · peça rachada na mão.
- **Som:** o clique da porta, a cerâmica tilintando.

### Mesa posta
- **O que mostra:** a peça em uso na casa de quem comprou.
- **Cenários:** almoço em família, café da manhã na varanda, pia com louça.
- **Câmera:** de cima sobre a mesa ou plano médio com gente cortada no quadro.
- **Luz e cor:** luz do dia da casa, como estiver.
- **Variações:** prato servido · mão pegando a caneca · louça empilhada depois.
- **Som:** conversa de mesa ao fundo.

### Opinião
- **O que mostra:** a ceramista falando para a câmera sobre o ofício.
- **Cenários:** banco do ateliê, peças em secagem atrás.
- **Câmera:** plano médio fixo, altura dos olhos, fundo desfocado.
- **Luz e cor:** janela de frente, fundo um ponto mais escuro que o rosto.
- **Variações:** sentada · em pé com uma peça na mão · andando até a prateleira.
- **Som:** a voz dela; trilha baixa só se a marca usar.

## Texto que acompanha a imagem
- Escreva na voz da marca (`voz-da-marca`) e passe por `texto-humano`.
- Uma ideia por peça. Número só se for dado real da marca.
- Às vezes a melhor legenda é nenhuma.
