---
name: nuvem-de-pontos
description: "Transforma foto em escultura de pontos de luz em 3D (pontilhismo com profundidade): a foto vira uma nuvem que respira, se desfaz como areia e voa de uma imagem para outra. Para key visual, site, carrossel (antes/depois), capa e reel. Motor único em WebGL2 (references/nuvem.js) + profundidade calculada offline. Use quando pedirem nuvem de pontos, foto em partículas, pontilhismo 3D, foto virando pontos, partículas com profundidade ou efeito de pontos que formam uma imagem."
license: MIT
---

# Nuvem de pontos (foto → pontos de luz em 3D)

Receita própria, escrita do zero por observação de efeitos desse tipo. Nenhum código, texto, cor-assinatura ou HUD de
terceiros. Custo zero: tudo local.

Arquivos de apoio em `references/`:
- `nuvem.js`: o motor (WebGL2). Fonte única: quem usa **copia** com a linha de versão, não edita a cópia.
- `assar_profundidade.py`: gera o mapa de profundidade da foto, offline.
- `teste.html`: página de teste com imagens geradas por código (`teste.html?foto=minha.jpg&prof=minha-prof.webp`).

## Pipeline (4 camadas)
1. **Profundidade (sempre OFFLINE, nunca no navegador do visitante).** Rode Depth Anything V2 **Small** localmente:
   `python -I references/assar_profundidade.py foto.jpg` → `foto-prof.webp` ao lado (claro = perto).
   Na 1ª vez: `--baixar` (99 MB, grátis, em `~/.cache/nuvem-modelos/`). Dependências: `pip install onnxruntime pillow numpy`.
   O script já normaliza por percentis 1–99% e aplica filtro guiado (a borda da profundidade segue a borda da foto).
   Sem modelo à mão: deixe `prof` vazio e o motor usa a luminância desfocada (reserva, pior em rosto).
   - **Licença do modelo: Small = Apache-2.0 (ok para uso comercial e de cliente). Base/Large/Giant = CC-BY-NC:
     proibido em trabalho comercial.**
2. **Amostragem por importância.** Peso por pixel = base + brilho^γ + borda, × proximidade. Percorrer a imagem numa
   curva de Hilbert somando peso e soltar 1 ponto a cada quantum → distribuição uniforme, sem grumos. Feito pelo
   `nuvem.js` ao carregar, em fatias de no máximo 10 ms (não trava a página).
3. **Render.** WebGL2, `gl.POINTS`, disco suave, blend aditivo, sem depth test, ganho automático contra estouro no
   branco. Toda animação no vertex shader, sem estado entre quadros (quadro t depende só de t).
4. **Movimento.** Respiração (~5,6 s, assimétrica), deriva tipo areia num lado, voo entre fotos com curva quíntica
   `6t⁵−15t⁴+10t³` (~1,9 s) e arco `sin(π·e)`. Luz = soma `força/(1+3d²)` no shader, nunca `filter: blur()`.

## Parâmetros de partida (ajustar no olho)
| Parâmetro | Desktop | Celular |
|---|---|---|
| Pontos | 2^18 (262k) | 2^16–2^17 |
| DPR máx. | 2 | 1,5 |
| Tamanho do ponto | 1,3–3,6 px × aleatório 0,6–1,5 | mín. 1,3 px |
| Brilho por profundidade | perto ×1,15 · longe ×0,55 | idem |
| Câmera | perspectiva estreita (~34° vertical) | idem |

## Camada da sua marca (decisão, não default)
O motor vem com uma rampa neutra (`opcoes.rampa`, 4 cores do escuro ao claro). Troque pela sua:
- **Fundo** quase preto da sua paleta. **Pontos monocromáticos numa rampa da cor da marca** por luminância
  (4 paradas, do tom mais escuro ao quase branco). Monocromático com uma cor comprometida lê como marca; a cor real
  da foto lê como filtro genérico. (Se o projeto pedir cor real, adapte o fragment shader para ler a cor da foto.)
- **Uma luz por peça** (`opcoes.luz`, `opcoes.luzPos`) num tom claro da marca.
- **HUD e tipografia** do seu sistema visual. Evite colchetes com coordenadas xyz genéricas: é o clichê do efeito.
- **Fotos reais**, com textura. Imagem gerada lisa vira "pele plástica" amplificada pelos pontos.
- Passe a peça pelo seu gate anti-"cara de IA" antes de entregar.

## Formatos
- **Estática 1080×1350:** renderize a página de teste no Playwright em 2× e reduza; deriva congelada (`deriva: 0`).
- **Carrossel:** slide 1 foto real → slide 2 a mesma foto em pontos → slides seguintes o "desfazer", com o texto no
  vazio que a deriva abre.
- **Reel 1080×1920:** quadros PNG via Playwright → ffmpeg; trocas (`irPara`) na batida da trilha. Para render
  quadro a quadro determinístico, controle o tempo em vez de depender do relógio do navegador.
- **Site:** copie `references/nuvem.js` com a linha de versão, sem editar. Mudança vira nova versão na skill.
  Em site com middleware de login, arquivo em `/public` pode passar pelo login e quebrar a página: carregue por
  `import()` no bundle. Lembre que tudo que vai no bundle é público.

## Contrato do motor (`references/nuvem.js`)
`const n = criarNuvem(canvas, opcoes)` → `null` sem WebGL2 (mostre a foto estática como reserva).
- Opções: `rampa` (4 hex), `deriva` (0–1), `luz` (força), `luzPos` ([x,y,z]), `troca` (s do voo), `amp` (arco), `bits`
  (log2 do nº de pontos).
- `await n.carregar([{foto, prof}])`: imagens já decodificadas; `prof` opcional.
- `n.irPara(i)`: voa para a foto i. `n.atualizar({deriva, luz, ...})`. `n.parar()`: libera o contexto WebGL.
- Respeita `window.__nuvemPausa = true`, `prefers-reduced-motion` (quadro parado) e pausa fora da tela.
- Telemetria em `window.__nuvem` (`n` pontos, `ms` por quadro de CPU).
- **iPhone aguenta pouco contexto WebGL por página:** chame `parar()` ao sair da seção.

## Freios
- Nada de `filter: blur()`, `drop-shadow` ou `backdrop-filter` em elemento fixo ou animado sobre o canvas (trava o
  Safari do iPhone).
- Meça o desempenho **no aparelho real** antes de publicar (`window.__nuvem.ms`). Desktop rápido não prova celular.
- Produza em camadas, com aprovação a cada uma: nuvem parada → respiração → deriva → troca → luz.

## Gate antes de entregar
☐ Profundidade feita offline com o modelo Small? ☐ Rampa e luz da marca (não o default)? ☐ Foto real com textura?
☐ Medido no celular? ☐ `parar()` ao sair da seção? ☐ Sem blur/drop-shadow sobre o canvas?
