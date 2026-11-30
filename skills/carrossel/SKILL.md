---
name: carrossel
description: "Carrosséis de Instagram (e LinkedIn) com a identidade da sua marca: sistema visual fixo definido por você, diagramação editorial, variação entre slides, contraste medido e exportação HTML→PNG 1080×1350. Use quando for criar carrossel, slides de Instagram, post em sequência, listicle visual ou tutorial em slides."
license: MIT
---

# Carrossel: sistema fixo, slides que variam

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

A skill faz duas coisas: registra **o sistema visual da sua marca** (uma vez) e gera cada carrossel dentro dele.
Cada slide é um HTML renderizado em PNG 1080×1350 (Playwright ou Chrome headless). O estilo é seu; a skill não traz
um estilo pronto e não deve inventar um.

## 0. Antes de começar

Peça o que faltar. Sem estes itens, entregue o carrossel marcado como **PROVISÓRIO**:
- `[SUA MARCA]` e o `@handle`
- a tabela do sistema visual (seção 1) preenchida, ou material da marca de onde tirar os valores
- o texto de cada slide, ou o assunto para escrever
- fotos aprovadas, se o carrossel usar foto (gerar imagem nova é trabalho da skill `key-visual`)

O texto passa por `texto-humano` (sinais de texto de IA) e depois por `voz-da-marca` (tom), nessa ordem.

## 1. O sistema visual (o usuário preenche, a skill obedece)

Guarde num `carrossel-sistema.md` do projeto. Uma marca, um arquivo; nunca misture sistemas de marcas diferentes.

| Item | O que decidir | Seu valor | Exemplo fictício (oficina de bicicleta) |
|---|---|---|---|
| **Fundos** | 2 ou 3 fundos permitidos e quando usar cada um | | cinza-concreto `#E4E5E1`; amarelo de sinalização `#F2C230`; foto |
| **Cor de destaque** | onde ela entra (palavra, número, fio, forma) e onde nunca entra | | amarelo só em número e na fita do canto |
| **Título** | fonte, peso, caixa, limite de linhas | | condensada, caixa alta, até 3 linhas |
| **Corpo** | fonte e tamanho mínimo no quadro de 1080 | | sem serifa de leitura, 34 px no mínimo |
| **Elemento gráfico fixo** | a forma que se repete e faz o carrossel ser reconhecido | | fita listrada preta e amarela num canto |
| **Foto** | tipo de foto aceita (detalhe, ambiente, pessoa) e tratamento | | detalhe de peça com graxa, luz de oficina, sem filtro |
| **Logo** | em quais slides aparece e em que tamanho | | primeiro e último slide, 64 px de altura |
| **Layouts** | 3 a 5 layouts nomeados que cobrem o que a marca publica | | capa-foto · passo · antes-depois · lista · fecho |

Os valores da coluna de exemplo são inventados para mostrar o nível de detalhe. Não use como padrão.

## 2. Diagramação

1. **Vertical:** o formato 4:5 (1080×1350) pega mais altura do feed do que o quadrado.
2. **Uma ideia por slide:** de 8 a 15 palavras, teto de 40. Quem passa o dedo rápido entende o slide sem parar.
3. **Hierarquia:** um elemento manda em cada slide. O resto apoia ou sai.
4. **Ligação entre slides:** algum elemento do sistema continua de um slide para o outro (posição do elemento
   gráfico, uma linha que atravessa a borda, a mesma foto recortada em dois slides).
5. **Margem de segurança:** defina no sistema a distância mínima entre texto e borda (exemplo fictício: 64 px) e
   confira em todos os slides.

## 3. Variação entre slides (obrigatória)

Um carrossel não repete o mesmo layout com o mesmo fundo do início ao fim.
- **Revezar fundo e layout:** nenhum par fundo + layout se repete em slides vizinhos.
- **Mudar a posição** do elemento gráfico de um slide para o outro, dentro do que o sistema permite.
- **Cor que se adapta ao fundo:** mantenha dois dicionários no gerador, `ESCURO` e `CLARO`, com a cor de texto,
  logo e indicador de arraste para cada tipo de fundo. O slide escolhe o dicionário pelo fundo, nunca à mão.
- **Indicador de arraste:** discreto, some no último slide.

## 4. Contraste medido (não no olho)

Calcule a razão de contraste de cada par texto × fundo antes de renderizar. Mínimos do WCAG: **4,5:1** para corpo,
**3:1** para título grande. Texto sobre foto: meça contra a cor média da área da foto que fica atrás do texto.

```python
def luminancia(hex_cor):
    r, g, b = (int(hex_cor.lstrip("#")[i:i+2], 16) / 255 for i in (0, 2, 4))
    lin = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

assert contraste("#151515", "#F2C230") >= 4.5   # exemplo fictício
```

Par que não passa: troque a cor do texto pelo outro dicionário ou ponha uma faixa sólida atrás do texto.

## 5. Tiques de gerador (vencem qualquer regra em conflito)

- Nada de rótulo pequeno em caixa alta acima de todo título e nada de contador "01 / 05".
- Logo no primeiro e no último slide; no miolo, só o conteúdo.
- Cards iguais com o mesmo raio e a mesma sombra em todos os slides denunciam template. Use os layouts do sistema.
- Passe a skill `anti-cara-de-ia` e olhe cada PNG antes de entregar.

Nada é publicado sem aprovação de quem responde pela marca.

## 6. Estruturas de sequência

- **Lista (5 a 10 slides):** um item por slide, o mais forte primeiro ou por último.
- **Passo a passo (6 a 8):** um passo por slide, o resultado no penúltimo.
- **Comparação (4 a 6):** os dois lados no mesmo layout, para a diferença aparecer no conteúdo e não no estilo.

## 7. Fluxo de produção

1. Leia o `carrossel-sistema.md`. Se não existir, pare e peça (seção 0).
2. Escreva ou receba o texto: um título por slide. Revise com `texto-humano` e `voz-da-marca`.
3. Escolha layout e fundo de cada slide respeitando a seção 3.
4. Monte um `carrossel.json` (`layout`, `titulo`, `apoio`, `fundo`, `imagem`) e rode o teste de contraste da seção 4.
5. Renderize cada slide em HTML → PNG 1080×1350 (Playwright: `page.set_viewport_size({"width":1080,"height":1350})`
   e `page.screenshot(path=...)`). Capa em outro tamanho sai no mesmo fluxo.
6. Olhe cada PNG: texto encostado na borda, sobreposição, slide vizinho igual.
7. Salve em `[PASTA DO PROJETO]/posts/<id>/slide_N.png` com um preview HTML junto e aguarde aprovação.
