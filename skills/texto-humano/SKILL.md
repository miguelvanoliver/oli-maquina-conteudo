---
name: texto-humano
description: "Passagem final que tira a cara de texto de IA antes de publicar: varre os sinais típicos, reescreve com voz e faz um último teste. Use em todo texto que vai ao público: legenda, copy de anúncio, artigo, newsletter, roteiro de vídeo, narração, proposta, e-mail."
license: MIT
---

# Texto humano: tirar a cara de IA antes de publicar

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Texto com cara de máquina tira credibilidade da marca. Escrever com IA tudo bem. O que o público percebe é um texto em que ninguém tomou decisão nenhuma.
Esta passagem vale para texto público. Relatório interno, tabela de status e anotação de trabalho não precisam dela.

## Passo 1: varrer os sinais

Leia o texto procurando cada item abaixo. Marque toda ocorrência.

**Conteúdo inflado**
- Importância exagerada: "um verdadeiro marco", "momento decisivo", "cenário em constante evolução", "testemunho de"
- Linguagem de folheto: "vibrante", "de tirar o fôlego", "imperdível", "inovador", "de ponta"
- Conclusão genérica e otimista: "o futuro é promissor", "as possibilidades são infinitas"
- Generalização sem dono: "especialistas apontam", "muitos acreditam" (quem?)

**Estrutura de máquina**
- Paralelismo negativo: "não é só X, é Y", "não se trata de X, mas de Y"
- Regra de três forçada: sempre três adjetivos, três exemplos, três benefícios
- Ciclo de sinônimos: trocar a palavra a cada frase só para não repetir
- Falsa amplitude: "de pequenas empresas a grandes corporações", "do básico ao avançado"
- Frase que termina em gerúndio vazio: "..., garantindo maior eficiência", "..., contribuindo para o sucesso"
- Lista com título-dois-pontos em todo item ("**Agilidade:** ...", "**Economia:** ...")

**Vocabulário de IA**
- "além disso", "ademais", "crucial", "fundamental", "aprofundar", "mergulhar em", "robusto", "potencializar", "alavancar", "tapeçaria", "jornada", "no mundo de hoje", "em suma"

**Pontuação e forma**
- Travessão em excesso (um por parágrafo já chama atenção)
- Negrito mecânico espalhado pelo texto
- Emoji decorativo no início de cada linha
- Aspas curvas misturadas com retas

**Postura**
- Cautela em excesso: "pode ser que", "talvez seja interessante considerar"
- Restos de chatbot: "espero que ajude", "ótima pergunta", "fique à vontade para"
- Abertura genérica: "No mundo dinâmico de hoje..."

## Passo 2: reescrever com voz

- **Tome posição.** Uma opinião clara vale mais que um panorama neutro.
- **Varie o ritmo.** Frase curta. Depois uma mais longa, que desenvolve a ideia e respira. Outra curta.
- **Primeira pessoa quando cabe.** "Testei", "errei", "vi isso acontecer".
- **Especificidade no lugar do vago.** Troque "muito tempo" por "3 horas por semana" (número de exemplo), desde que o número seja real. Sem o dado,
  deixe `[DADO REAL: …]` e pergunte.
- **Corte o que não muda nada.** Se a frase sai e o texto continua igual, ela sai.
- **Deixe alguma aspereza.** Texto polido demais soa fabricado. Uma frase solta, uma pergunta sem resposta, uma repetição de propósito.
- **Escreva no tom do arquivo de voz** da marca (skill `voz-da-marca`).

**Exemplo (fictício)**
Antes: "No cenário atual, a automação se tornou crucial para empresas que buscam potencializar seus resultados, garantindo eficiência, agilidade e economia."
Depois: "Sua equipe passa a segunda-feira copiando dado de planilha. Isso dá para automatizar em uma tarde."

## Passo 3: passe final

1. Pergunte: **"o que aqui ainda soa a IA?"**
2. Responda em 1 linha, apontando o trecho.
3. Corrija esse trecho.
4. Leia em voz alta. Onde você tropeçar, reescreva.

## Regras que não mudam
- **Nunca invente número, fonte, citação ou caso para soar humano.** Especificidade só com dado real. Sem dado, descreva a situação com detalhe.
- **Roteiro que alguém vai ler em voz alta** já nasce em tom falado: frases curtas, palavras que a pessoa usa, nada de construção de texto escrito.
- Data de um fato e data da reportagem sobre ele são coisas diferentes. Confira as duas antes de escrever "em [ANO] aconteceu X".

## Checklist
☐ Varri os 5 grupos de sinais? ☐ O texto toma posição? ☐ O ritmo varia?
☐ Todo número tem fonte? ☐ Fiz o passe final e corrigi o que apontei? ☐ Soa como a marca, não como gerador?
