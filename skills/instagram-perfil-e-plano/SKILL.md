---
name: instagram-perfil-e-plano
description: "Auditoria de perfil do Instagram (nome, bio, link, destaques, fixados, grade, consistência) e plano da semana a partir de uma ideia central, com pesquisa do que funciona no nicho sem copiar ninguém. Use quando pedirem 'revisa meu perfil', 'arruma minha bio', 'por que não me seguem', 'o que posto essa semana', 'planeja minha semana', 'o que está funcionando no meu nicho' ou 'analisa esse perfil de referência'."
license: MIT
---

# Perfil e plano da semana

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Esta skill olha a vitrine (o perfil) e organiza a semana. Estratégia, plano, frequência e horário da conta ficam aqui.
A esteira de produção com estados e aprovações está em `pipeline-de-conteudo-social`. Aqui entra o que é
específico do Instagram: como o perfil é lido por quem chega e como uma semana se encaixa nele.

Placeholders: `[SUA MARCA]`, `[SEU NICHO]`, `[SEU PÚBLICO]`, `[SEU @]`, `[SUA OFERTA]`.

---

## 0. Pergunte o que falta (não invente)

Antes de produzir, confira estes pontos. Pergunte só o que a pessoa ainda não disse.

1. **Qual é o perfil e o objetivo dele?** Vender, agendar, ser lembrado, ganhar audiência.
2. **Quem é o público?** Em uma frase, nas palavras da pessoa.
3. **Que dados da conta existem?** Estatísticas do perfil, peças que foram melhor e pior. Sem dados, o plano é hipótese.
4. **Quanto tempo por semana ela tem para produzir?** A frequência sai daqui, não de regra geral.

Se a pessoa não souber responder, ajude a decidir. Sem o insumo, entregue marcado como **PROVISÓRIO** e diga o que falta; não invente nome, número, depoimento, preço, cor ou fala da marca.

## Parte 1: Auditoria de perfil

### 1.1 O ponto de vista: a visita de dez segundos

Quem chega ao perfil vem de um Reel, de uma marcação ou de uma busca. A auditoria simula essa visita e responde a três
perguntas, nesta ordem:

1. **Do que é esta conta?** (dá para dizer em uma frase depois de olhar o topo?)
2. **É para mim?** (a pessoa se reconhece no público descrito ou mostrado?)
3. **O que eu faço agora?** (seguir, ver um fixado, clicar no link, mandar mensagem: está claro?)

Cada item abaixo existe para responder a uma dessas perguntas. Se a pessoa não tem acesso aos dados da conta, peça um
print do perfil (topo + primeiras linhas da grade) e, se possível, as estatísticas de visitas ao perfil e cliques no link.

### 1.2 Os itens e o que observar

| Item | Responde a | O que observar | Defeito típico |
|---|---|---|---|
| **Foto** | 1 | legível em miniatura; rosto ou marca reconhecível | logo com texto pequeno, foto escura |
| **Nome (campo de nome, não o @)** | 1 | o campo de nome aparece na busca; pode ter o nome + o assunto | só o nome da pessoa, sem o tema |
| **@** | 1 | fácil de dizer em voz alta e de digitar | números e pontos aleatórios |
| **Bio, linha 1** | 1 e 2 | o que a conta entrega e para quem | slogan abstrato ("transformando vidas") |
| **Bio, linha 2** | 2 | prova ou diferença concreta, com fonte | lista de títulos e cargos |
| **Bio, linha 3** | 3 | a ação e o que a pessoa ganha com ela | "link abaixo" sem dizer o que tem |
| **Link** | 3 | leva a um lugar que cumpre a promessa da bio | página inicial genérica; vários links sem ordem |
| **Destaques** | 2 e 3 | poucos, com nomes que dizem o conteúdo; o primeiro é o mais útil para quem chega | "Stories 3", capas bonitas sem nome legível, destaque abandonado |
| **Fixados** | 1, 2 e 3 | cada um com um papel (ver 1.3) | três posts de anúncio, ou o post mais antigo esquecido lá |
| **Grade (primeiras linhas)** | 1 | dá para entender o assunto pelas capas | capas sem texto, temas misturados sem fio |
| **Consistência** | 1 e 2 | assunto, tom e visual reconhecíveis entre os posts recentes | cada post com cara de uma marca diferente |

### 1.3 Os fixados como apresentação

Dê a cada fixado um papel diferente. Uma combinação que funciona para quase todo nicho:

- **Quem é e por que ouvir** (uma história ou um resultado com prova);
- **A melhor peça de consulta** (a que mais gente salvou ou compartilhou, segundo os dados da própria conta);
- **O caminho para a oferta** (o que é, para quem, como chegar).

Troque um fixado quando outra peça fizer o mesmo papel melhor. Fixado não é troféu.

### 1.4 Formato da entrega da auditoria

```
LEITURA EM 10 SEGUNDOS
1. Do que é a conta: [o que um visitante diria]  → [está claro? sim/não, e por quê]
2. É para mim: ...
3. O que faço agora: ...

CONSERTOS (do que mais atrapalha ao que menos)
| item | como está | problema | proposta |

REESCRITAS PRONTAS
- Nome: [2 opções]
- Bio: [2 opções, cada uma com as 3 linhas]
- Destaques: [nomes e ordem]
- Fixados: [qual peça em cada papel]

O QUE MEDIR DEPOIS: visitas ao perfil → seguidores novos; cliques no link (compare as semanas antes e depois da mudança)
```

A auditoria não dá nota de 0 a 100. Ela ordena os consertos por quanto atrapalham as três perguntas.

Modelos de bio por tipo de conta (prestador de serviço, produto, criador, negócio local) em `references/bio-e-destaques.md`.

---

## Parte 2: Pesquisa do nicho sem copiar

### 2.1 O que procurar

O objetivo é entender **por que** algo funcionou para poder aplicar a ideia com a sua voz, nunca reproduzir a peça.

1. **Escolha de 5 a 10 contas** de `[SEU NICHO]`, incluindo contas pequenas que crescem, e não só as gigantes.
2. **Em cada conta, compare a peça com a própria conta.** Um Reel com muitas visualizações numa conta enorme pode estar abaixo do normal dela; um com poucas numa conta pequena pode ser um ponto fora da curva. O sinal interessante é a peça que foi bem **acima do que aquela conta costuma ter**.
3. **Registre a estrutura, não o texto.** Para cada peça que se destacou, anote numa ficha (modelo abaixo).
4. **Procure o padrão entre contas**, não dentro de uma só. Algo que aparece em várias contas diferentes diz mais sobre o público do que sobre o criador.

### 2.2 Ficha de referência

```
CONTA: [@ da referência]  ·  PEÇA: [link]  ·  DATA DA COLETA: [AAAA-MM-DD]
DESTOOU DO NORMAL DA CONTA? [sim/não, e como você sabe]
FORMATO: [Reel rosto / narração / tela / carrossel / imagem]
ABERTURA (estrutura, com suas palavras): [ex.: começa pelo erro do público]
TEMA DE FUNDO: [a dor ou o desejo que a peça toca]
O QUE OS COMENTÁRIOS MOSTRAM: [dúvida, discordância, identificação]
A IDEIA APLICADA À [SUA MARCA]: [com a sua experiência, sua prova, sua voz]
```

### 2.3 A linha que não se cruza

- **Pode:** usar a estrutura (começar pelo erro, comparar dois casos), o tema de fundo, o formato, o tipo de ação.
- **Não pode:** copiar o texto, o roteiro cena a cena, a identidade visual, o bordão, a música de assinatura ou o personagem de outra conta. Repostar peça de outra pessoa só com autorização e crédito.
- **Teste:** se o criador da referência visse a sua peça, reconheceria a dele? Se sim, você copiou.

### 2.4 Fontes que servem

- O próprio Instagram: busca por termo, aba de Reels, perfis de referência.
- Comentários das contas de referência: as perguntas sem resposta são pautas.
- A Biblioteca de Anúncios da Meta (pública) mostra o que concorrentes estão anunciando, o que revela a oferta que eles acham que vende.
- Dúvidas que chegam na sua própria caixa de mensagens (veja `instagram-comunidade`).

Coleta de dados é manual ou por ferramenta oficial. Não use automação que faça login, raspe dados de perfis ou contorne
limites da plataforma. Para estudar um vídeo público em detalhe, use as skills `baixar-referencia` e `transcrever-video`
(uso de estudo, sem republicar).

---

## Parte 3: Plano da semana

### 3.1 Uma ideia central por semana

Em vez de escolher sete assuntos soltos, escolha **uma ideia central** para a semana e faça cada peça olhar para ela de um
ângulo diferente. O público encontra a mesma ideia por caminhos diferentes, e a produção fica mais leve porque a pesquisa
é uma só.

De onde tirar a ideia central (em ordem de preferência):
1. uma pergunta que chegou várias vezes nos comentários ou mensagens;
2. uma peça da conta que destoou para cima nas últimas semanas, retomada de outro ângulo;
3. um padrão que apareceu em várias contas na pesquisa do nicho (Parte 2);
4. um acontecimento real do seu negócio (lançamento, bastidor, erro).

### 3.2 Ângulos para girar a mesma ideia

| Ângulo | Pergunta que responde | Formato que costuma servir |
|---|---|---|
| **O erro** | o que as pessoas fazem de errado aqui? | Reel |
| **O passo a passo** | como se faz direito? | carrossel de consulta |
| **O bastidor** | como isso acontece no meu dia? | stories |
| **A opinião** | o que eu penso que o mercado não fala? | Reel ou legenda longa |
| **A prova** | onde isso funcionou, com que resultado? | carrossel ou Reel com demonstração |
| **A conversa** | o que o público acha? | stories com enquete ou caixa |
| **A oferta** | como eu posso ajudar com isso? | story, ou um post quando fizer sentido |

Use os ângulos que a semana comporta. Uma semana com três peças boas é melhor que uma com sete apressadas.

### 3.3 Grade

```
SEMANA DE [AAAA-MM-DD]  ·  IDEIA CENTRAL: [uma frase]  ·  DE ONDE VEIO: [fonte da 3.1]

| dia | formato | ângulo | abertura (rascunho) | ação | skill que produz | status |
|-----|---------|--------|---------------------|------|------------------|--------|

STORIES DO DIA A DIA: [o que vai aparecer, e em que dia entra a figurinha de pesquisa]
ROTINA DE COMUNIDADE: [quando responder comentários e mensagens; veja instagram-comunidade]
O QUE OBSERVAR NO FIM DA SEMANA: [1 pergunta específica, ex.: "o carrossel de consulta foi mais salvo que o da semana passada?"]
```

Cada linha aponta a skill que produz a peça: `instagram-reel`, `carrossel`, `instagram-legenda-e-stories`.

### 3.4 Horário e frequência

- O melhor horário é o da sua conta. As estatísticas do perfil mostram quando os seguidores estão ativos; comece por ali e compare.
- Frequência é a que a pessoa consegue manter com qualidade. Pergunte quanto tempo ela tem de verdade antes de montar a grade.
- Regras gerais sobre o algoritmo (melhor dia, quantidade ideal de posts) mudam e variam por conta. Trate como hipótese e meça.
- Duração do Reel é a que o assunto pede e a conta sustenta. Compare a retenção dos Reels da própria conta por faixa de
  duração antes de fixar um alvo; número de duração "ideal" sem os dados da conta é palpite.
- Esta seção é a referência de horário, frequência e duração do kit; as outras skills apontam para cá e não repetem número.

### 3.5 Fechando a semana

No fim da semana, compare cada peça com as **peças do mesmo formato** das semanas anteriores (Reel com Reel, carrossel com
carrossel). Anote numa linha o que a semana ensinou sobre a ideia central e leve essa linha para a escolha da próxima.
A coleta de métricas (24 h e 7 dias depois de publicar) está em `pipeline-de-conteudo-social`.

---

## Limites

- A skill analisa e propõe. Mudar bio, link, destaques e fixados é feito pela pessoa, que aprova cada mudança.
- Não invente número de desempenho, nem da conta da pessoa nem das referências. Sem dado, diga que falta o dado.
- Perfil de referência é estudado, não copiado (2.3).
- Se a pessoa cuida de mais de uma marca, cada auditoria e cada plano ficam separados, sem misturar voz, dado ou pauta.
