---
name: operacao-de-conteudo
description: "Desenha a esteira de produção de conteúdo de ponta a ponta: briefing, produção em lote, aprovação humana, agendamento, publicação e análise, com gates humanos nos pontos irreversíveis. Use quando o assunto for pipeline de conteúdo, automação de redes, esteira de produção, calendário automatizado ou produzir e publicar conteúdo em escala."
license: MIT
---

# Operação de conteúdo

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Padrão de operação de conteúdo que serve a qualquer marca e canal. Marca, nicho e canais entram por placeholder: `[SUA MARCA]`, `[SEUS CANAIS]`, `[SUA CADÊNCIA]`.
A implementação concreta para redes sociais (estados por post, pastas, esquema da pauta) está em `pipeline-de-conteudo-social`.

## O fluxo (estados + gates)

```
briefing → produção em lote → [GATE: aprovação humana] → agendamento →
publicação → análise → (volta para o briefing)
```

### 1. Briefing (determinístico)
Disparado por agenda (ex.: toda segunda de manhã) ou pela pauta. Puxa tema, formato e objetivo de funil.
O que é regra fixa (formato por canal, dimensão, horário) fica em código ou planilha, não em IA.

### 2. Produção em lote
Gera copy e visual no tom da marca (consome o arquivo de voz da skill `voz-da-marca`, passa pela `texto-humano`).
Produza em lote, não um por um: o contexto carregado uma vez serve a vários posts.

### 3. GATE de aprovação humana (obrigatório)
Nada é publicado sem aprovação. Em ponto irreversível, uma pessoa decide.
- A aprovação fica registrada: quem, quando, decisão, nota
- Aprovação vale para aquele post, não para a semana inteira
- Mensagem automática ou de outro agente não conta como aprovação

### 4. Agendamento + publicação
Pela API oficial do canal ou por um agendador (Buffer, Later, Meta Business Suite...). Imagem por link assinado quando o canal pede URL.
Credencial de publicação fica fora do código e de arquivos versionados, numa variável de ambiente ou cofre de senhas.

### 5. Análise → realimentação
Coleta métricas (24 h e 7 dias depois) e alimenta o próximo briefing:
- O que funcionou vira padrão (gancho, formato, horário)
- O que falhou vira regra de "não fazer"
- O aprendizado entra no arquivo de voz e na pauta seguinte

Sem esse passo, a esteira só produz; com ele, ela melhora a cada ciclo.

## Filtro de custo: script ou IA?
Antes de colocar IA num passo, pergunte: é dado estruturado? É regra fixa "se X, então Y"? O resultado é único e previsível?
Se sim, é script (automação no-code, Python, SQL). Trocar estado, agendar, publicar e coletar métrica são determinísticos.
IA entra só onde há linguagem, tom ou criatividade: escrever copy, propor ângulo, criar visual.

## Custos
Toda etapa com ferramenta paga (geração de imagem, vídeo, voz, API cobrada por uso) tem gate próprio:
1. Estime o custo (por unidade e total)
2. Peça aprovação explícita
3. Só execute depois do "sim"
4. Se o custo real passar do estimado, pare e peça de novo

## Falha silenciosa
Esteira automatizada falha calada: um post que não foi gerado, um arquivo vazio, um agendamento que não subiu.
- Conte o resultado contra o esperado (pediu 7 posts, tem 7 arquivos com conteúdo?)
- Registre a idade de cada resultado: um "ok" de três dias atrás não diz nada sobre hoje
- Alerta para uma pessoa quando a contagem não bate

## Isolamento
A esteira é genérica. Nenhuma marca, credencial ou pauta de cliente entra no artefato reutilizável.
Se você opera várias marcas: uma pasta, um arquivo de voz e uma credencial de publicação por marca, sem nada compartilhado.

## Gate final
☐ Estados definidos? ☐ Aprovação humana antes de todo passo irreversível? ☐ Script onde dá, IA só onde precisa?
☐ Gate de custo antes de toda ferramenta paga? ☐ Contagem contra falha silenciosa? ☐ A análise volta para o briefing?
☐ Placeholders de marca e canal, sem dado de cliente?
