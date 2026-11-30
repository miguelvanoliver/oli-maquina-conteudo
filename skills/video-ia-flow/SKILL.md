---
name: video-ia-flow
description: "Escreve roteiro e prompts para gerar vídeo com IA do zero (Google Flow / Veo 3.1, clipes de ~10 s) e para editar vídeo existente por prompt (troca de cenário, VFX, talking-head que vira reel premium) em ferramentas como Flow, Kling, Seedance e Gemini. Inclui gramática oficial do Veo, Bloco de Identidade para consistência de personagem, esqueleto de edição e biblioteca de 42 efeitos prontos. Só entrega o PROMPT: quem gera é você, na sua conta. Use quando pedirem vídeo com IA, prompt de vídeo, avatar, talking head, trocar cenário de vídeo, roteiro de reel gerado por IA ou consistência de personagem em vídeo."
license: MIT
---

# Vídeo com IA: gerar (Flow/Veo) e editar por prompt

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Duas frentes, que não se misturam:
1. **GERAR** vídeo do zero (Google Flow / Veo 3.1, ~10 s por clipe).
2. **EDITAR** vídeo existente por prompt (troca de cenário, VFX, talking-head → reel).

Arquivos de apoio (ler antes de escrever o prompt):
- **`veo-guia.md`**: modos do Flow, fórmula do prompt, a lição "o modelo desenha o que lê", modelo do Bloco de
  Identidade, formato de roteiro, arco de 10 s, esqueleto de edição, talking-head, glossário e negativo padrão.
- **`efeitos.md`**: 42 efeitos prontos (câmera, tempo congelado, clones, transições, VFX, escala, arte, comédia), com
  prompt em inglês e explicação em português.

<important>
CUSTO: gerar vídeo nessas ferramentas é PAGO (créditos por geração e por duração). Esta skill só ENTREGA O PROMPT.
Antes de qualquer geração: estime clipes × tomadas × preço, mostre a conta e espere a aprovação de quem paga.
</important>

## Ferramentas (não confundir)
| Ferramenta | Faz | Uso típico |
|---|---|---|
| **Google Flow / Veo 3.1** | GERA clipe do zero com áudio nativo | cena nova, abertura, B-roll |
| **Modelos de edição de vídeo (via Flow ou agregadores)** | EDITAM vídeo existente (cenário, VFX, física) | trocar fundo, efeito com gatilho |
| **Kling / Seedance** | image-to-video, quadro inicial e final | continuidade de personagem |
| **Gemini / Claude / ChatGPT** | analisam o vídeo e escrevem o prompt | engenharia reversa, roteiro |
| **Gerador de imagem** (Nano Banana, Imagen etc.) | imagem-âncora e quadros de referência | travar rosto, roupa e cenário |

## Gramática Veo 3.1 (todo prompt de geração)
Ordem: **[Câmera] + [Sujeito] + [Ação] + [Contexto] + [Estilo e áudio]**. Concreto > adjetivo. **Uma ação e um
movimento de câmera dominantes por clipe.** Presente do indicativo. Sem número exato de pessoas ou objetos.
**Áudio na 1ª metade** do prompt (o fim é ignorado).
```
[Shot type + camera movement], [subject: age, build, hair, wardrobe], [one specific action],
in [setting with foreground/midground/background]. [Optical effect: what is sharp, what falls out of focus].
[Lighting + time of day], [mood + palette]. [Film style / era].
Audio: [ambient], [SFX tied to the action], [dialogue in quotes]. No subtitles.
```
**Nunca escreva spec técnica no prompt** (mm da lente, "grain", "HUD", "labels", resolução): o modelo desenha isso
como objeto na cena. Descreva o efeito óptico. Tabela de troca em `veo-guia.md`, seção 3.

Negativo padrão para anúncio:
```
no subtitles, no captions, no on-screen text, no watermark, no logo, no distorted hands,
no extra fingers, no warped faces, no blurry artifacts, no lip-sync errors, no cartoon effect
```
**Look de cliente:** descreva **atributos**, nunca nome de diretor ou marca ("warm faded colors, camera at
waist height, slow sideways dolly", não "no estilo de [diretor]"). Nome de terceiro traz risco de direito autoral e não diz ao modelo o que fazer.

## Consistência de personagem
**Bloco de Identidade + imagem-âncora carregada toda vez + mesma seed.** Só o texto deriva o rosto.
- Monte o Bloco de Identidade da sua marca/persona uma vez (modelo em `veo-guia.md`, seção 4) e cole no topo de
  todo prompt. Ferramenta externa não tem memória.
- Gere uma **imagem de referência da cena** (personagem já vestido, no cenário, com a luz certa) antes dos clipes e
  anexe em todos. Sem ela, roupa e lugar mudam de um clipe para o outro.
- Kling/Seedance: use a imagem-chave como **quadro inicial**; encadeie usando o último quadro como referência do
  próximo; 1ª e última imagem = quadro inicial e final.
- Avise sempre quem vai gerar: carregar a imagem-âncora não é opcional.

## Regras práticas
- **≤ 10 s por clipe** por passada; divida e costure na edição (CapCut, Premiere, Resolve).
- A IA **erra texto**: no vídeo, no máximo palavras-chave em MAIÚSCULAS, e de preferência nenhum texto gerado.
  Legenda real, tipografia da marca e voz entram na edição.
- Dirija **batida a batida**, nunca "faz estilo X".
- Imagem de referência do 1º quadro aumenta muito a fidelidade (gere o sujeito já no cenário e na pose novos).
- Cada clipe pode ter **dois planos com corte seco** ("SHOT 1 … CUT TO SHOT 2"): cobre melhor uma cena do que um
  plano único. Varie a cobertura: aberto com linhas de fuga, close com fundo desfocado, detalhe de mão ou objeto,
  de baixo, de cima, por cima do ombro. Um movimento por plano.
- Gere 2 ou 3 tomadas por clipe e escolha a melhor **antes** de editar. Confira 1 quadro por segundo de cada tomada e
  liste defeitos (roupa trocada, texto legível, rosto deformado, mão quebrada).

## Esqueleto de EDIÇÃO (vídeo existente)
Ordem fixa: **TRAVA** (`Lock the original video completely` + preservar sujeito, roupa, câmera e gestos quadro a
quadro + áudio e sincronia labial) → **GATILHO + ELEMENTO NOVO** → **TIMING + PERSISTÊNCIA** ("holds for the
remainder") → **REALISMO** (física, luz, sombra, motion blur) → **EXCLUSÃO** (`No cuts, no zoom. Only add/replace [X]`).
Templates completos em `veo-guia.md`, seção 8.

## Talking-head → reel premium
Um prompt monolítico: preservar sujeito, áudio, roupa e sincronia → legenda palavra por palavra → tipografia como
elemento central (texto atrás do sujeito dá profundidade) → paleta extraída do vídeo + acento da sua marca → momentos
de texto gigante → punch-in, speed ramp, B-roll → sound design sincronizado → ritmo rápido → fonte casada com a
referência anexada. Template em `veo-guia.md`, seção 9.

## Gerar do zero (Flow, 10 s)
Roteiro primeiro (8 campos por cena, `veo-guia.md`, seção 5), depois um prompt por cena. Arco de **5 batidas × 2 s**:
gancho → desenvolvimento → prova → conceito → assinatura. CTA vai na legenda do post, não no vídeo.
Engenharia reversa de uma referência: analisar → converter → customizar com placeholders `[marca]`, `[paleta]`,
`[copy]`, `[duração]`, `[tom]`. Para estudar a referência quadro a quadro, use `baixar-referencia`.

## Formato da entrega
Um arquivo `video-prompt.md` por peça com: cabeçalho (título, logline, specs, personagem, tom) → roteiro por cena →
prompts prontos por cena (Bloco de Identidade + cena em inglês) → estimativa de custo (clipes × tomadas × preço) →
lista do que entra na edição (legenda, voz, logo, trilha licenciada).

## Gate antes de entregar
☐ Li `veo-guia.md`? ☐ Separei GERAR de EDITAR? ☐ ≤ 10 s por clipe, sem texto gerado (ou só palavra-chave)?
☐ Bloco de Identidade no topo + aviso de carregar a imagem-âncora? ☐ Gramática Veo + negativo + zero spec técnica
escrita no prompt? ☐ Visual sem "cara de IA" (pele real, imperfeição, nada de default)? ☐ Avisei que gerar é pago e
mostrei a estimativa?
