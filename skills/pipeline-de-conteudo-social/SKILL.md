---
name: pipeline-de-conteudo-social
description: "Esteira de produção de conteúdo social com estados e gates de aprovação, da pauta à publicação. Use quando for rodar a pauta, produzir um post da pauta, avançar o estado de um post, aprovar conteúdo, gerar o conteúdo da semana ou preparar o agendamento."
license: MIT
---

# Pipeline de conteúdo social: estados e gates

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

## Papel

Esta skill diz **em que estado cada post está e o que fazer a seguir**. Nenhum post pula etapa.
A skill `instagram-perfil-e-plano` decide o plano, e `instagram-reel` e `instagram-legenda-e-stories` escrevem o texto; esta controla o fluxo. Para a versão abstrata da esteira (qualquer canal, qualquer marca), veja `operacao-de-conteudo`.

## Máquina de estados (por post)

```
draft-plan        pauta gerada, aguardando aprovação do dono
     ↓ aprovado
brief-approved    brief aprovado → produzir copy + visuais
     ↓ produção sem custo: copy, carrossel em HTML, thread
     ↓ produção paga: GATE DE CUSTO antes de gerar imagem/vídeo/voz
images-selected   dono escolheu 1 de N opções por cena
     ↓ GATE DE CUSTO (vídeo)
media-approved    clipes/voz aprovados
     ↓ edição local
final-approved    peça montada e aprovada
     ↓
scheduled         agendado
     ↓
published         publicado → coletar métricas em 24 h e em 7 dias
```

Regra: um post só muda de estado com registro no histórico (quem, quando, decisão).

## Onde os dados moram

```
[PASTA DO PROJETO]/social/
├── pauta-{AAAA-MM}.json          calendário do mês (lista de posts)
├── posts/{AAAA-MM-DD}_{slug}/
│   ├── brief.md                   pilar, gancho, formato, objetivo
│   ├── copy.md                    legenda final por plataforma
│   ├── status.json                { "estado": "...", "historico": [...] }
│   ├── assets/                    imagens, clipes, áudio, render final
│   ├── approvals.jsonl            cada gate: quem, quando, decisão, nota
│   └── metrics.jsonl              métricas pós-publicação
├── analytics/                     relatórios de desempenho
└── aprendizados.md                o que funcionou e o que não (alimenta a voz da marca)
```

Pasta versionada (git) é o ideal: cada mudança de estado vira um commit e o histórico fica auditável.

## Esquema: pauta-{AAAA-MM}.json

```json
{
  "mes": "2026-06",
  "posts": [
    {
      "id": "2026-06-02_exemplo-de-slug",
      "data": "2026-06-02",
      "hora": "18:30",
      "pilar": "educacao",
      "formato": "reels-ia | reels-gravado | carrossel | estatico | thread | story",
      "plataformas": ["instagram", "tiktok"],
      "gancho": "…",
      "estado": "draft-plan",
      "custo_estimado": 0,
      "moeda": "USD",
      "origem": "analise | manual | ideia-do-dono"
    }
  ]
}
```

## Gates de custo

Antes de QUALQUER geração paga (imagem, vídeo, voz, API com cobrança), escreva o pedido no post:

Uma linha por pedido no `approvals.jsonl` (valores fictícios; o custo real sai da tabela de preço da ferramenta, no dia):
```json
{"ts":"2026-06-01T10:00:00-03:00","gate":"images","quem":"[NOME]","custo_estimado":0.12,"moeda":"USD","status":"aguardando","detalhe":"3 opções × 1 cena no gerador de imagem X"}
```

**Nunca execute até existir uma linha com `"status": "aprovado"`**, vinda de uma pessoa (interface de aprovação, mensagem ou "sim" no chat).

- Estime o custo por unidade e o total antes de pedir
- Se durante a execução o custo passar do estimado: pare, informe o novo valor e peça nova aprovação
- Se gastou sem aprovação por engano: avise na hora com o valor

## Delegação por formato

| Formato | Quem produz | Custo |
|---------|-------------|-------|
| thread | copy pura (`voz-da-marca` + `texto-humano`) | sem custo |
| carrossel | skill `carrossel` (HTML → PNG local) | sem custo |
| estático | skill `key-visual` | pago se usar imagem por IA |
| reels-ia | skill `producao-de-video` (pipeline completo) | pago: imagem + vídeo |
| reels-gravado | skill `producao-de-video` (só edição) | sem custo (edição local) |
| story | HTML → PNG local | sem custo |

## Checklist antes de `final-approved`

☐ Copy passou pela skill `voz-da-marca` (tom validado)
☐ Copy passou pela skill `texto-humano` (sem cara de texto de IA)
☐ Visual segue a identidade da skill `key-visual`
☐ Gancho nos primeiros 2 s / na primeira linha
☐ CTA específico (nunca "curta e compartilhe")
☐ Formato e dimensões certos por plataforma
☐ Todo número e fato tem fonte
☐ `approvals.jsonl` completo, nenhum gate pulado

## Publicação

- **Publicar é decisão humana.** O agendamento só acontece em post `final-approved`, e a publicação, por uma pessoa ou por um agendador que ela autorizou para aquele post.
- Credenciais de publicação nunca entram na pasta do projeto nem em arquivo versionado.

## Comandos sugeridos (se você automatizar)

Se quiser rodar a esteira por script ou automação, separe em ações pequenas e previsíveis:

| Ação | O que faz |
|------|-----------|
| analisar | lê métricas → relatório + ideias |
| planejar-semana | gera pauta de 7 dias a partir do último relatório |
| produzir | produz o próximo post em `brief-approved` (sem custo vai direto; pago para no gate) |
| renderizar | edição/render local do post em `media-approved` |
| agendar | agenda post `final-approved` |
| coletar-metricas | coleta métricas dos posts `published` |
| status | lista todos os posts e seus estados |

Trocar estado, agendar e coletar são passos determinísticos (script). Só a escrita e a criação usam IA.
