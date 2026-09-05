# Máquina de Conteúdo — seu sistema de IA

Este é **seu** sistema. Roda na sua conta, com a sua chave de IA. Ninguém tem acesso ao que você gera.

## Instalar (uma vez, ~3 minutos)

1. Clique no botão de publicar que você recebeu. Ele cria uma cópia deste projeto na **sua** conta.
2. Quando pedir a variável de ambiente, cole a sua chave de IA.

   **Opção grátis (recomendada para começar) — Google Gemini:**
   - Vá em `aistudio.google.com/apikey`, entre com sua conta Google e clique em *Create API key*.
   - Não pede cartão. Cole em `GEMINI_API_KEY`.

   **Opção paga (qualidade superior) — Anthropic:**
   - `console.anthropic.com` → API Keys → Create Key (exige crédito pré-pago).
   - Cole em `ANTHROPIC_API_KEY`.

   Se você preencher as duas, o sistema usa a do Gemini.
3. Espere terminar. Abra o endereço que aparecer. Pronto.

## Usar

- **Gerar** — escreva o briefing como falaria com um colega, escolha o formato, clique em gerar.
  Edite o resultado direto na tela, copie e publique.
- **Marca** — a identidade que entra em toda geração (voz, público, temas, o que evitar).
  Ajuste sempre que a marca evoluir. Cole 1 a 3 textos seus em "exemplos" — é o que mais melhora o resultado.
- **Kit de skills** — as regras que o sistema aplica. São suas: leia, copie, adapte.

## Custo

No Gemini, o nível gratuito costuma cobrir o uso de um negócio pequeno — você gera sem pagar nada.
Se usar Anthropic, o custo vai direto para a sua conta lá (poucos centavos por geração).
Em qualquer caso é a **sua** conta: sem mensalidade para ninguém, sem intermediário.

## Ajustar o comportamento

- Identidade da marca: aba **Marca** (salva no seu navegador).
- Padrão do projeto: arquivo `oli.config.json`.
- Regras de cada formato: `api/generate.js`, no objeto `FORMATOS`.
- Trocar o modelo: variável `OLI_MODELO` nas configurações do projeto.

## Testar sem gastar

Defina `OLI_MOCK=1` nas variáveis de ambiente. O sistema responde sem chamar a IA.
Remova quando quiser gerar de verdade.
