---
name: voz-da-marca
description: "Define, registra e aplica o tom de voz de uma marca nas redes: persona, vocabulário (usa / nunca usa), estruturas de gancho, regras por plataforma e checklist de validação. Use para escrever ou revisar copy, legenda, gancho ou thread no tom da marca, ou para montar o arquivo de voz do zero."
license: MIT
---

# Voz da marca: copy que soa como a marca

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Duas partes: **montar** o arquivo de voz (uma vez, com revisões periódicas) e **aplicar** esse arquivo em todo texto.
A revisão de sinais de texto de IA é da skill `texto-humano`; esta cuida do tom.

## 0. Pergunte o que falta (não invente)

Antes de produzir, confira estes pontos. Pergunte só o que a pessoa ainda não disse.

1. **De que marca é a voz?** Um arquivo por marca.
2. **Onde estão os textos que o dono escreveu e aprovou?** De 10 a 20; com menos, o arquivo sai PROVISÓRIO.
3. **O que a marca nunca diz?** A lista "Nunca" vem do dono; o que for inferido fica marcado "inferido, confirmar".

Se a pessoa não souber responder, ajude a decidir. Sem o insumo, entregue marcado como **PROVISÓRIO** e diga o que falta; não invente nome, número, depoimento, preço, cor ou fala da marca.

## Parte 1: montar o arquivo de voz

Salve em `[PASTA DO PROJETO]/voz.md`. Um arquivo por marca; duas marcas nunca dividem o mesmo arquivo.

A fonte são as pessoas da marca: pergunte ao dono ou leia de 10 a 20 textos que ele escreveu e aprovou. Com menos
de 10 textos, marque o arquivo como **PROVISÓRIO** e diga quais seções ficaram sem base.

```markdown
# Voz de [SUA MARCA]
Última revisão: [AAAA-MM-DD]

## Quem fala
[O papel da marca em 1 linha. Ex.: "a vizinha que sabe cozinhar", "o mecânico que explica antes de cobrar"]
[2 a 3 frases sobre postura: o que ela mostra, como trata quem lê]

## Traços (escolha 4 a 5)
- [ex.: fala curto]
- [ex.: mostra o processo, não só o resultado]
- [ex.: brinca com o próprio erro]
- [ex.: discorda com educação]

## O que a marca evita
- [ex.: tom de comunicado ("informamos aos nossos clientes")]
- [ex.: exagero ("o MELHOR da cidade!!!")]
- [ex.: frase que serve para qualquer negócio ("qualidade em primeiro lugar")]
- [ex.: voz passiva ("o pedido será processado")]

## Vocabulário
Usa: [10 a 15 palavras que a marca usa de verdade]
Nunca: [10 a 15 palavras ou expressões proibidas]

## Tom por situação
| Situação | Tom | Exemplo |
|----------|-----|---------|
| Ensinar algo | [..] | [..] |
| Mostrar um cliente | [..] | [..] |
| Dar opinião | [..] | [..] |
| Lançar produto | [..] | [..] |
| Responder comentário | [..] | [..] |
| E-mail | [..] | [..] |

## Ganchos que funcionaram (com o dado de cada um)
1. [..]

## Correções do dono
- [AAAA-MM-DD] "eu não falaria X" → usar Y
```

### Exemplo preenchido (fictício: padaria de bairro "Forno da Esquina")
- **Quem fala:** o padeiro que acorda cedo e conta o que deu certo e o que queimou.
- **Usa:** fornada, massa, descanso, casca, miolo, de ontem, sai às 7h, encomenda.
- **Nunca:** "artesanal" em toda frase, gourmet, delícia, "venha conferir", maiúsculas de promoção.
- **Teste final:** "o padeiro leria isso em voz alta no balcão sem ficar sem graça?"

## Parte 2: princípios de escrita (valem para quase toda marca)

Os exemplos abaixo são da padaria fictícia. Número em exemplo é inventado; no texto real, só dado que a marca tem.

1. **Abra pela situação de quem lê.**
   Fraco: "Nossa padaria utiliza ingredientes selecionados..."
   Melhor: "Pão que endurece no dia seguinte quase sempre teve pouco descanso."
2. **O específico vence o genérico.**
   Fraco: "Nosso pão dura bastante."
   Melhor: "Fica macio até o terceiro dia fora da geladeira." (fictício; só com teste real)
3. **Um assunto por parágrafo.** Em rede, blocos de até 3 linhas.
4. **Quem faz a ação aparece na frase.**
   Fraco: "As encomendas podem ser realizadas pelo telefone."
   Melhor: "Encomende pelo telefone até as 18h."
5. **Tome partido.**
   Fraco: "Cada pessoa tem sua preferência de pão."
   Melhor: "Pão de ontem faz a melhor torrada da semana, e a gente vende mais barato por isso."

## Estruturas de gancho

Pontos de partida até a conta ter dados próprios. Depois, valem os ganchos da seção "Ganchos que funcionaram".
Exemplos da padaria fictícia:

1. **No meio da cena:** "4h10 da manhã e a primeira fornada saiu torta."
2. **A pergunta de balcão:** "Todo sábado alguém pergunta por que esse pão custa mais."
3. **O detalhe invisível:** "A casca crocante se decide nos primeiros dez minutos de forno."
4. **Lado a lado:** "Mesma farinha, mesma água. Um descansou 2 horas, o outro 18." (fictício)
5. **A regra da casa:** "Aqui o pão de ontem tem prateleira própria."

## Estrutura de copy (Reels / post)

```
ABERTURA    uma linha que faz a pessoa parar (uma das estruturas acima)
SITUAÇÃO    onde isso aparece na vida de quem lê, hoje
O QUE SABE  o que a marca fez, viu ou mediu; exemplo concreto
PEDIDO      uma ação clara e pequena ("comenta PÃO", "salva para o fim de semana"), uma por post
```

## Por plataforma

O tom é o mesmo em todas; muda o formato.

| Plataforma | Ajuste |
|-----------|--------|
| Instagram | legenda, hashtags e quebra de linha seguem `instagram-legenda-e-stories` |
| TikTok | fala mais solta, como se fosse dita na hora; texto na tela curto |
| LinkedIn | o fato ou o número vem na primeira linha; parágrafos curtos; sem emoji abrindo linha |
| X/Twitter | em fio, cada post fecha uma ideia; o primeiro precisa funcionar sozinho |
| E-mail | assunto diz o que a pessoa ganha ao abrir; um pedido só; o ponto mais importante pode ir no P.S. |

## Checklist antes de aprovar copy

☐ Daria para trocar o nome da marca por outro sem mudar nada? (se sim, reescrever)
☐ Tem exemplo concreto da marca?
☐ Todo número tem fonte?
☐ O pedido final é um só e é claro?
☐ A primeira linha (ou os 2 primeiros segundos) segura sozinha?
☐ Nenhuma palavra da lista "Nunca"?
☐ Passou pela skill `texto-humano`?
☐ Passa no teste final do arquivo de voz?

## Loop de aprendizado

A cada ciclo de métricas:
- abertura dos posts que foram melhor → "Ganchos que funcionaram", com o número que mostrou isso
- padrão dos que foram mal → lista "Nunca"
- correção do dono → "Correções do dono" na hora, com data
- atualize "Última revisão" e conte ao dono, numa linha, o que mudou

Fonte dos dados: `[PASTA DO PROJETO]/social/aprendizados.md` (veja `pipeline-de-conteudo-social`).

## Isolamento

Quem atende várias marcas mantém um arquivo de voz por marca. Voz, nome, número e caso de uma marca não vão para
outra nem para um arquivo global.
