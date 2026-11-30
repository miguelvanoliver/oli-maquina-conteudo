---
name: voz-da-marca
description: "Define, registra e aplica o tom de voz de uma marca nas redes: persona, vocabulário (usa / nunca usa), estruturas de gancho, regras por plataforma e checklist de validação. Use para escrever ou revisar copy, legenda, gancho ou thread no tom da marca, ou para montar o arquivo de voz do zero."
license: MIT
---

# Voz da marca: copy que soa como a marca

Esta skill tem duas partes: **montar** o arquivo de voz (uma vez, revisado com frequência) e **aplicar** o arquivo em todo texto.

## Parte 1: montar o arquivo de voz

Salve em `[PASTA DO PROJETO]/voz.md`. Um arquivo por marca. Nunca misture duas marcas no mesmo arquivo.

Pergunte ao dono, ou extraia de 10 a 20 textos que ele já escreveu e aprovou:

```markdown
# Voz de [SUA MARCA]
Última revisão: [AAAA-MM-DD]

## Quem fala
[Arquétipo em 1 linha. Ex.: "o praticante que mostra o que fez", "a especialista acessível"]
[2 a 3 frases sobre postura: o que prova, como trata o público]

## Traços (escolha 4 a 5)
- [ex.: direto, sem rodeio]
- [ex.: prático: todo post ensina ou registra algo real]
- [ex.: levemente provocador, sem arrogância]
- [ex.: humano: mostra erro, não só vitória]

## O que a marca NÃO é
- [ex.: corporativa ("estamos comprometidos com a excelência")]
- [ex.: hype ("REVOLUCIONAMOS o mercado!")]
- [ex.: vaga ("melhoramos seus processos")]
- [ex.: passiva ("pode ser implementado")]

## Vocabulário
Usa: [10 a 15 palavras que a marca usa de verdade]
Nunca: [10 a 15 palavras ou expressões proibidas]

## Tom por contexto
| Contexto | Tom | Exemplo |
|----------|-----|---------|
| Post educativo | [..] | [..] |
| Caso de sucesso | [..] | [..] |
| Opinião | [..] | [..] |
| Lançamento | [..] | [..] |
| Resposta a comentário | [..] | [..] |
| E-mail | [..] | [..] |

## Ganchos validados (atualizar com dados)
1. [..]

## Correções do dono
- [AAAA-MM-DD] "eu não falaria X" → usar Y
```

### Exemplo preenchido (fictício: consultoria de processos "Marca Exemplo")
- **Quem fala:** o estrategista discreto. Prova antes de prometer; o resultado fala.
- **Usa:** sistema, processo, dado, na prática, decisão, consistência, escala.
- **Nunca:** jornada, "você consegue!", hack como promessa, guru, CAPS LOCK de urgência, emoji em excesso.
- **Teste final:** "o dono mandaria isso no WhatsApp para um amigo do ramo?"

## Parte 2: princípios de escrita (valem para quase toda marca)

1. **Comece pelo problema, não pela solução.**
   Ruim: "Nossa ferramenta usa tecnologia avançada para..."
   Bom: "Sua equipe perde 3 horas por dia em lead que não vai comprar."
2. **Número específico vence generalização.**
   Ruim: "Reduzimos o tempo significativamente."
   Bom: "Reduzimos o onboarding de 4 semanas para 6 dias." (só com dado real)
3. **Uma ideia por parágrafo.** No máximo 3 linhas por bloco em redes.
4. **Verbo ativo no começo.**
   Ruim: "A automação dos relatórios pode ser obtida através de..."
   Bom: "Automatize os relatórios em 3 passos:"
5. **Opinião vence informação neutra.**
   Ruim: "Existem várias abordagens para..."
   Bom: "A maioria começa pelo lugar errado: escolhe a ferramenta antes de entender o processo."

## Estruturas de gancho

Padrões que costumam funcionar. Troque pelos ganchos que funcionaram na SUA conta assim que tiver dado.

1. **Negação da expectativa:** "Não vou te ensinar a hackear o algoritmo."
2. **Número + contraste:** "[N] tarefas rodaram sozinhas. Eu estava dormindo."
3. **Confissão com lição:** "Errei isso por 2 anos. O ajuste levou 10 minutos."
4. **Pergunta que dói:** "Quantas decisões você tomou hoje que uma planilha tomaria melhor?"
5. **Afirmação seca:** "Disciplina é aparecer uma vez. Consistência é aparecer 300."

Para gerar variações em volume, use `laboratorio-de-ganchos`.

## Estrutura de copy (Reels / post)

```
GANCHO      1 linha que para o scroll
CONTEXTO    por que importa AGORA, não no abstrato
SUBSTÂNCIA  dado + o que a marca fez ou viu; nunca teoria solta
CTA         específico: "comenta [PALAVRA]", "salva para a semana que vem"; nunca "curte e compartilha"
```

## Por plataforma

| Plataforma | Ajuste |
|-----------|--------|
| Instagram | Gancho visual + legenda curta, quebras de linha, emoji com moderação (1 a 2), hashtags no fim (ex.: 5 de nicho + 3 médias + 2 em alta) |
| TikTok | Mais coloquial, ritmo de conversa de corredor |
| LinkedIn | Dado no início, análise densa, zero emoji no início de linha, fecha com pergunta que gera debate |
| X/Twitter | Thread: 1 ideia por post, o primeiro é o gancho inteiro, numerar (1/, 2/...) |
| E-mail | Assunto com benefício ou curiosidade; 1º parágrafo diz por que escreve agora; 1 CTA; P.S. para o ponto mais importante |

## Checklist antes de aprovar copy

☐ Soa como a marca ou como copywriter genérico?
☐ Tem dado ou exemplo concreto (não inspiração vazia)?
☐ Todo número tem fonte?
☐ CTA específico?
☐ Gancho nos primeiros 2 s / 1ª linha?
☐ Zero palavra da lista "Nunca"?
☐ Passou pela skill `texto-humano`?
☐ Passa no teste final do arquivo de voz?

## Loop de aprendizado

Depois de cada ciclo de métricas:
- Ganchos dos melhores posts → entram em "Ganchos validados"
- Padrões dos posts que foram mal → entram em "Nunca"
- Correção do dono → entra em "Correções do dono" na hora, com data
- Atualize "Última revisão" e conte ao dono o que mudou em 1 linha

Fonte dos dados: `[PASTA DO PROJETO]/social/aprendizados.md` (veja `pipeline-de-conteudo-social`).

## Isolamento

Se você atende várias marcas, cada uma tem o próprio arquivo de voz. Nunca copie voz, nome, número ou caso de uma marca para outra, nem para um arquivo global.
