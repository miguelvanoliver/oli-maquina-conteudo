# Modelo de brand guidelines

Preencha um arquivo destes por marca. Os valores entre colchetes são seus; os exemplos são fictícios.

## Identidade central
- **Missão:** [o que a marca faz por quem, em 1 frase]
- **Posicionamento:** [entre o quê e o quê a marca se coloca] — ex. fictício (uma padaria de bairro): "entre a padaria industrial e a confeitaria cara: pão de fermentação longa a preço de todo dia"
- **Arquétipo:** [1–2 arquétipos] — ex. fictício: "o Cuidador + o Cara Comum"

## Paleta
### Primárias
| Nome | Hex | Uso |
|---|---|---|
| [Fundo] | [#...] | fundo principal |
| [Cor da marca] | [#...] | acento, CTA, destaque |
| [Claro] | [#...] | texto sobre escuro, fundo claro |

### Secundárias
| Nome | Hex | Uso |
|---|---|---|
| [Secundária] | [#...] | gradientes, elementos de apoio |
| [Positivo] | [#...] | status de sucesso, crescimento |
| [Alerta] | [#...] | atenção, risco |
| [Cinza médio] | [#...] | texto secundário |

### Gradientes (só dentro da família)
```css
/* principal */  background: linear-gradient(135deg, [COR DA MARCA] 0%, [SECUNDÁRIA] 100%);
/* fundo sutil */ background: linear-gradient(135deg, [FUNDO] 0%, [FUNDO UM TOM ACIMA] 100%);
```

## Tipografia
| Nível | Fonte | Peso | Tamanho |
|---|---|---|---|
| Display H1 | [FONTE DE TÍTULO] | 800 | 48–72 px |
| H2 | [FONTE DE TÍTULO] | 700 | 32–48 px |
| H3 | [FONTE DE TÍTULO] | 600 | 24–32 px |
| Corpo | [FONTE DE CORPO] | 400 | 16–18 px |
| Legenda | [FONTE DE CORPO] | 400 | 12–14 px |
| Código | [FONTE MONO] | 400 | 14 px |

Pilha de fallback: `font-family: '[FONTE DE CORPO]', -apple-system, system-ui, sans-serif;`

## Logo
### Versões
- completa (símbolo + nome): cabeçalho e apresentação
- símbolo isolado: favicon, avatar, ícone de app
- negativa (claro sobre escuro)
- monocromática (impressão em uma cor, gravação, bordado)

### Uso
- ✅ respiro mínimo = altura de um elemento de referência do logo
- ✅ sobre fundo sólido (escuro ou claro)
- ✅ altura mínima de 24 px
- ❌ distorcer proporção
- ❌ filtros, sombras, efeitos
- ❌ sobre foto ou padrão sem camada de contraste
- ❌ cores fora da paleta

## Voz visual
Liste 4–6 princípios que definem o visual. Exemplo fictício (a mesma padaria):
1. Claro e quente, como a luz da manhã no balcão.
2. Foto de produto de verdade, com farinha e migalha à vista.
3. Tipografia de cartaz de feira, grande e sem enfeite.
4. Uma cor de destaque só, a do forno.
5. Elemento que não ajuda a vender o pão sai da peça.

Referências visuais: [3–4 sites ou marcas cuja qualidade você quer alcançar, descritas por atributos].

## Aplicações
| Peça | Direção |
|---|---|
| Banner LinkedIn (1584×396) | fundo + headline + tagline na cor da marca + um elemento gráfico |
| Apresentação (16:9) | capa com foto + camada escura 80%; slides de conteúdo com texto à esquerda; dados nas cores da marca |
| Thumbnail YouTube | rosto com expressão real + até 5 palavras + número visível se for lista |

## Tom visual por canal
| Canal | Tom |
|---|---|
| LinkedIn | profissional, sóbrio |
| Instagram | expressivo, contrastes fortes |
| TikTok | energético, texto grande, movimento |
| Site/landing | confiança, animação sutil |
| Proposta comercial | credibilidade, muito espaço, dados visuais |
