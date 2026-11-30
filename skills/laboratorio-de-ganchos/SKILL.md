---
name: laboratorio-de-ganchos
description: "Gera 10 primeiras linhas que param o scroll: abertura de post, headline, gancho de Reels ou thread, assunto de e-mail, frase de abertura. Use em pedidos como \"me dá ganchos\", \"preciso de uma abertura\", \"como começo esse post\", \"headline para isso\"."
license: MIT
---

# Laboratório de ganchos

Gera primeiras linhas que param o scroll: abertura de post, headline, gancho de vídeo, assunto de e-mail.

## Quando usar
- Antes de escrever qualquer conteúdo (a abertura decide se leem o resto)
- Para testar variações de headline ou assunto
- Sempre que aparecer "gancho", "hook", "abertura", "headline", "como começo"

## Antes de gerar
1. Leia o arquivo de voz da marca (skill `voz-da-marca`). Sem ele, pergunte: público, tom, idioma.
2. Entenda o conteúdo: qual é a ideia principal e qual é o dado concreto disponível.
3. Só use número que exista no material. Gancho com número inventado é proibido.

## Padrões
1. **Contraste:** "Todo mundo faz X. Por isso X parou de funcionar."
2. **Número específico:** "Gastei 3 meses fazendo o que um checklist resolve em 9 minutos."
3. **Afirmação contraintuitiva:** "Mais conteúdo não te dá mais alcance. Te dá menos."
4. **Tensão / custo:** "Cada reunião sem pauta custa [N] horas da sua equipe."
5. **Pergunta com risco real** (nada de retórica preguiçosa): "Quanto custa o cliente que você esqueceu de responder?"
6. **Confissão / erro:** "Errei isso por 1 ano. Foi isto que mudou."
7. **Comando direto:** "Pare de explicar seu serviço do zero em toda conversa."

Os exemplos acima são ilustrativos. Troque pelo assunto e pelos dados do pedido.

## Regras
- Cada gancho funciona **sozinho**, sem contexto e sem "clica para ver".
- Específico vence genérico: número, nome do problema, custo concreto.
- Na voz da marca: frase curta, sem jargão da moda, no idioma do arquivo de voz.
- **10 ganchos por pedido**, variando os padrões. Nunca 10 do mesmo tipo.
- Sem "não é X, é Y", sem "Você sabia que...", sem "Neste post vou...".
- Passe a lista pela skill `texto-humano` antes de entregar.

## Saída
Lista numerada com o padrão entre parênteses, sem preâmbulo:
```
1. [gancho] (Contraste)
2. [gancho] (Número específico)
...
10. [gancho] (Comando direto)
```

Se o pedido for para teste A/B, marque os 3 que você testaria primeiro e por quê, em 1 linha cada.
Como testar: veja `social-media/references/ganchos.md`.
