# Guia de prompt para vídeo IA (Google Flow / Veo 3.1)

Referência de apoio da skill `video-ia-flow`. Base: guias oficiais do Google para Veo 3.1 + prática de campo.

## 1. Modos do Flow
| Modo | O que faz | Quando |
|---|---|---|
| **Text to Video** | prompt puro vira clipe | estabelecer look e mood antes de travar personagem ou produto |
| **Frames to Video** | você dá o 1º e/ou o último quadro e o modelo cria o movimento entre eles | controlar onde o plano começa e termina; match-cut |
| **Ingredients to Video** | várias imagens de referência (personagem, produto, estilo) | consistência de marca entre planos; essencial em campanha |
| **Extend / Scenebuilder** | continua a ação a partir do último quadro | sequências longas sem perder personagem |
| **Camera Controls** | movimento, ângulo e perspectiva por comando | em vez de torcer para o prompt acertar o movimento |
| **Insert / Remove** | adiciona elemento com luz e sombra casadas / apaga e reconstrói o fundo | retoque dentro do Flow (confira se está liberado na sua conta) |

## 2. Fórmula do prompt
Ordem: **[Câmera] + [Sujeito] + [Ação] + [Contexto] + [Estilo e áudio]**.
Regras de ouro: presente do indicativo; **uma ação e um movimento de câmera dominantes por clipe**; sem contradições;
evite número exato de pessoas ou objetos; concreto vence adjetivo.

```
[Shot type + camera movement], [subject: age, build, hair, wardrobe], [one specific action],
in [setting with foreground/midground/background]. [Optical effect: what is sharp, what falls out of focus].
[Lighting + time of day], [mood + color palette]. [Film style / era].
Audio: [ambient], [SFX tied to the action], [dialogue in quotes]. No subtitles.
```

**Áudio na 1ª metade do prompt:** instrução no fim tende a ser ignorada. Diga inclusive o silêncio
("Audio: quiet office ambience, no music"), senão o modelo inventa plateia ou trilha.

## 3. Lição paga: o modelo desenha o que lê
Num teste real, o prompt dizia "LENS: 85mm", "35mm film grain", "tiny mono labels", "cyan data reflections".
O vídeo saiu com uma lente gigante flutuando no peito do personagem, letreiros "35mm" no ar e chuva de números.
O modelo de vídeo **renderiza** jargão técnico como objeto.

| Nunca escrever | Escrever assim |
|---|---|
| `85mm, shallow depth of field` | `background falls softly out of focus, compressed perspective` |
| `35mm film grain` | `subtle photographic texture` |
| `HUD`, `labels`, `crosshair` | (cortar) |
| `cyan data reflections` | `cool light reflected in the eyes` |
| `9:16, 1080x1920, 30fps` | no campo de formato da ferramenta, nunca no texto |

O número da lente pode ficar no **roteiro** para quem lê; no prompt vai só o efeito óptico.

## 4. Bloco de Identidade (consistência entre ferramentas)
Ferramentas externas não têm memória: a identidade viaja **dentro do prompt, sempre**. Monte um bloco fixo da sua
marca/personagem e cole no topo de todo prompt. Modelo:

```
=== [SUA MARCA] VISUAL IDENTITY (do not deviate) ===
STYLE: [tipo de imagem da marca].
SUBJECT: [idade aproximada, traços, cabelo, expressão]. [bloco de pele real da anti-cara-de-ia].
WARDROBE: [peças, cores base + 1 acento]. [O que NUNCA vestir].
LOCATION: [tipos de lugar reais da marca]. Never an empty void.
LIGHT: [de onde vem a luz principal e como cai a sombra].
COLOR GRADE: [balanço de branco, saturação, contraste; cor da marca; cores proibidas].
SIGNATURE MOVEMENT: [o movimento de câmera ou gesto que se repete em todo vídeo da marca].
TEXTURE: [textura da imagem].
NEGATIVE: [o que nunca aparece].
=== END IDENTITY ===
```

Exemplo fictício preenchido (um guia de trilhas que filma os próprios passeios):
```
=== TRILHA DO VALE VISUAL IDENTITY (do not deviate) ===
STYLE: documentary handheld footage, natural colors, everyday outdoor places.
SUBJECT: man in his 50s, weathered tanned skin, short white beard, calm squint. Real skin texture, sun spots, no retouching.
WARDROBE: faded olive field shirt, cargo trousers, worn leather boots, canvas hat. Never sportswear logos or shiny jackets.
LOCATION: forest trail, river crossing, gravel road, small-town bus stop.
LIGHT: overcast daylight or low early sun from the side; soft shadows.
COLOR GRADE: neutral white balance, greens slightly muted, mild contrast. Never orange-and-blue grading.
SIGNATURE MOVEMENT: the camera walks behind him and stops when he stops.
TEXTURE: light handheld shake, flare only when the real sun is in frame.
NEGATIVE: drone shots, studio light, slow-motion hair, text, distorted hands.
=== END IDENTITY ===
```
**Consistência real = Bloco de Identidade + imagem-âncora carregada toda vez + mesma seed** (quando a ferramenta
permitir). O texto sozinho leva boa parte do caminho (impressão de uso, não medida); o rosto só trava com imagem
de referência.

## 5. Roteiro de videomaker (formato de entrega)
O prompt de geração é a última etapa. Antes vem o roteiro. Cabeçalho: TÍTULO · LOGLINE (1 frase) · SPECS (formato,
duração, fps, paleta) · PERSONAGEM · TOM. Por cena, oito campos, nenhum faltando:
1. **Cena nº + nome + timecode** (0:00–0:04)
2. **Enquadramento:** plano (macro, close, médio, inteiro, aberto) + ângulo (altura dos olhos, contra-plongée, holandês, perfil)
3. **Câmera:** push-in, órbita, whip pan, crash zoom, rack focus, parada
4. **Cenário:** fundo, luz, atmosfera (mesmo neutro, descrever)
5. **Ação:** o que o personagem faz, em ordem, dentro dos segundos da cena
6. **Narração:** a fala entre aspas, com o tom entre parênteses, ou "(silêncio)"
7. **Texto na tela:** a palavra-chave em MAIÚSCULAS e como entra (entra na edição, não no prompt)
8. **Som:** trilha e efeitos da cena
\+ **Transição para a próxima:** corte seco, match-cut, whip, dissolve, flash branco, glitch de 1 quadro.

Depois do roteiro: **um prompt por cena** (Bloco de Identidade + a cena em inglês), um clipe por prompt.

Fala nativa: o Veo gera voz. Escreva `Subject speaks in Brazilian Portuguese: "..."`. Um locutor por clipe (uma voz
acerta muito mais que duas); fala de até ~8 s; nunca diálogo com dois-pontos solto (vira legenda). Se a dicção sair
fraca, gere sem fala e grave a locução na edição (recomendado para peça de marca).

## 6. Arco de 10 s (5 batidas × 2 s)
1. **Gancho** (tensão visual) → 2. **Desenvolvimento** → 3. **Prova ou dado** → 4. **Conceito** → 5. **Assinatura**
(logo entra na edição; CTA vai na legenda do post, não no vídeo).

Cenas-tipo para montar o arco (adapte ao seu Bloco de Identidade):
- **Autoridade:** close médio, contra-plongée leve, push-in lento, sujeito encarando a câmera, luz de fim de tarde.
- **Velocidade:** sujeito parado e nítido num saguão; pessoas passam borradas em longa exposição; câmera quase parada.
- **Trabalho real:** perfil 3/4 numa mesa simples, luz da tela no rosto, tela ilegível no quadro.
- **Textura:** close extremo no olho e na pele, depois recuo para plano aberto com o sujeito caminhando.
- **Assinatura:** único plano travado, sujeito centrado, tudo assenta em quietude, congela no fim.

## 7. Engenharia reversa de referência (3 fases)
1. **Analisar** quadro a quadro: tempo, câmera, sujeito, tipografia, cor, luz, transições, áudio
   (a skill `baixar-referencia` gera o kit de estudo).
2. **Converter** num prompt de 10 s, comprimindo as batidas na proporção.
3. **Customizar** com placeholders: `[marca]`, `[paleta]`, `[copy]`, `[duração]`, `[tom]`, `[adicionar/tirar]`.
Copie atributos (ritmo, câmera, luz), nunca marca, personagem ou tela de terceiros.

## 8. Esqueleto de EDIÇÃO (vídeo existente: troca de cenário, VFX)
Ordem fixa, que converge em todas as boas referências:
1. **TRAVA:** `Lock the original video completely.` Preservar sujeito, rosto, roupa, câmera, enquadramento e cada gesto
   quadro a quadro; manter áudio e sincronia labial.
2. **GATILHO + ELEMENTO NOVO:** o que muda e quando (desde o 1º quadro ou num gatilho, ex.: estalar de dedos).
3. **TIMING + PERSISTÊNCIA:** quando começa e `holds for the remainder of the clip`.
4. **REALISMO:** física, luz casada, sombra de contato, motion blur natural.
5. **EXCLUSÃO:** `No cuts, no zoom, no camera movement. Only add/replace [X].`

Troca de cenário:
```
Lock the original video completely. Keep the subject — [descrição curta: cabelo, roupa, acessórios] — face, wardrobe
and every hand gesture preserved frame-for-frame with zero deviation. Camera framing stays fixed. Keep original audio
and lipsync. From the very first frame the new environment already exists — no transition, no trigger.
Replace the entire background with [NOVO CENÁRIO: lugar, luz, cor da marca, atmosfera]. Neutral, minimal.
Effect holds for the full duration. Realistic light match, correct shadows, natural motion blur.
No cuts, no zoom, no changes to the subject. Only replace the background.
```

VFX com gatilho:
```
Lock the original video completely. Keep the subject, wardrobe, camera and gestures frame-for-frame; keep audio and
lipsync. At the exact moment [GESTO: raises a hand / snaps fingers], [ELEMENTO NOVO aparece e como], rising smoothly
and holding for the remainder of the clip. Realistic light, contact shadows, motion blur. No cuts, no zoom.
Only add the gesture-triggered [ELEMENTO].
```

## 9. Talking-head cru → reel premium (um prompt)
Anexe o vídeo cru + uma imagem de referência da fonte da marca.
```
Transform this raw talking-head video into a premium, high-retention reel with cinematic motion graphics. Keep the
original speaker, audio and clothing completely unchanged — only add editing layers on top; keep the same gestures
and lipsync. Generate accurate subtitles word-for-word from the spoken audio in Brazilian Portuguese — never
paraphrase. Captions are a main visual element: bold editorial typography, key words become oversized design
elements, layered text with foreground/background depth, key phrases partially masked behind the speaker.
Typography: [FONTE DA MARCA], mixed weights, kinetic, motion-tracked. Color: extract the palette from the footage;
accent [COR DA MARCA em hex]. On every strong point: a huge text moment with scale and depth. Add punch-ins, speed
ramps, motion-blur transitions, relevant B-roll and visual metaphors. Improve grade and contrast without changing the
subject. Add sound design (whooshes, impacts, risers) synced to the audio. Fast pacing, a meaningful visual change
every few seconds. Match typography to the attached font reference.
```

## 10. Glossário rápido (cole em inglês)
- **Enquadramento:** extreme wide / establishing · wide · medium · cowboy · medium close-up · close-up · extreme close-up · macro · over-the-shoulder · POV · aerial · top-down
- **Movimento:** slow dolly in / push-in · pull-back reveal · tracking · pan · tilt · crane up · orbit / 360° arc · whip pan · handheld · steadicam glide · dolly zoom · snap zoom
- **Ângulo:** low angle · high angle · eye-level · dutch angle · bird's-eye · worm's-eye
- **Foco (efeito, sem mm):** background falls softly out of focus · everything sharp front to back · focus shifts from [A] to [B] · strong wide-angle distortion looking up · fisheye-like circular distortion
- **Luz:** golden hour · blue hour · high-key · low-key · chiaroscuro · rim light / backlight · practical lights · volumetric light rays · soft diffused · hard directional · candlelight
- **Look:** subtle photographic texture · grainy handheld documentary · teal-and-orange grade · desaturated / muted · black-and-white noir · 1980s VHS · clean minimalist commercial · claymation / anime / stop-motion
- **Tempo e física:** slow motion · speed ramp to slow motion · time-lapse · hyperlapse · freeze frame · 180° arc around a frozen moment · seamless morph · match cut · realistic physics, natural weight
- **Vários planos num clipe:** `[00:00-00:02] ... [00:02-00:04] ...` (um plano por intervalo)
- **Look de cliente:** descreva atributos, nunca nome de diretor ou marca ("warm faded colors, camera at waist height, slow sideways dolly", não "no estilo de [diretor]").

## 11. Negativo padrão (anúncio)
No Flow, escreva o negativo como o que **não existe** na cena ("a landscape with no buildings"). Bloco para colar:
```
no subtitles, no captions, no on-screen text, no watermark, no logo, no distorted hands,
no extra fingers, no warped faces, no blurry artifacts, no lip-sync errors, no cartoon effect, no jittery motion
```

## 12. Limitações (confira na sua conta, mudam rápido)
- Clipe base curto (~8–10 s); ação longa se monta por batidas + Extend.
- Diálogo com dois locutores é instável: um por clipe.
- Personagem e produto derivam sem ingredientes disciplinados.
- Mãos, física e cenas rápidas ainda falham: gere várias tomadas.
- Formato (16:9 ou 9:16) se define antes; reenquadrar depois é limitado.
- Créditos queimam em toda geração, inclusive nas tomadas ruins: reserve orçamento para iterar.
