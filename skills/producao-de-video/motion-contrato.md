# Contrato de cena + Motion QA

Método para escrever cena em motion (HTML + GSAP/HyperFrames, Remotion ou qualquer motor quadro a quadro) e provar
que ela se move antes de entregar. Vale para prompt dado a um modelo e para briefing a uma pessoa.

## 1. O prompt de cena é um CONTRATO, não uma descrição
Blocos curtos, com número no lugar de adjetivo. Modelo (preencher por cena):

```
CENA      o que acontece em 1 frase + duração exata (ex.: 4,2 s, 30 fps)
PALETA    hex da sua marca: [FUNDO] · [PRIMÁRIA] · [CLARA] · [ACENTO] · [TEXTO]; cor de alerta só para erro/dano
MOVIMENTO cada pose é função pura de t (sem estado entre quadros); entradas IN/OUT/POP/SLAM/DRAW com tempos definidos
MOLAS     razão de amortecimento por gesto: 0,16 balanço longo · 0,5 pouso com 1 rebote · 1,0 sem passar do ponto
CÂMERA    enquadramento em número (ex.: push 1,00→1,04 na cena toda; whip 0,2 s); sujeito ≥ 170 px de largura em 1080p
PROIBIDO  lista curta do que nunca entra (ex.: degradê roxo genérico, fade-in em tudo, emoji, texto sobre o rosto, raio igual em tudo)
CONTRATO  o quadro t renderiza só a partir de t (seek determinístico: quadro 300 "frio" = quadro 300 depois do 299)
LOOP      (se for loop) o quadro final flui para o 0: pose, velocidade, câmera, luz
QA        stills em t1, t2, t3 · largura do sujeito em px · motion_qa sem trecho congelado fora das pausas
PRONTO    "pronto" = o render passa em TODAS as checagens acima, cada uma reportada com o número medido
```

## 2. Lições
- **Número > adjetivo.** Cada adjetivo trocado por número melhora o resultado ("rápido" → "0,22 s, power3.in").
- **Mola = um número.** A razão de amortecimento decide como o pouso "sente" (tabela acima).
- **Stills mentem: meça o movimento.** Um revisor que olha só quadros parados aprova filme congelado. Use
  `scripts/motion_qa.py`.
- **Escreva o tempo primeiro** (grade de batidas) e diga ao modelo o que é "pronto".
- **Menos regras, melhores.** O modelo obedece demais: regra demais engessa. Proibições curtas e específicas.
- **Revisor ≠ construtor.** Quem checa não é quem fez (outro agente, outra pessoa ou um script).
- **Esforço:** itere em esforço médio, construa a versão final em alto. O máximo custa bem mais e não é melhor de forma
  confiável.
- **O primeiro elemento da cena entra em ≤ 0,4 s.** Se a fala demora a começar, a câmera ou a luz carregam o movimento.
  (Achado típico do QA: "vazios" de ~1,5 s no começo de cena, com tela quase vazia antes do primeiro elemento.)

## 3. Motion QA (ferramenta)
```
python -I scripts/motion_qa.py <video.mp4> [--pausas 92-97.6] [--limiar 0.8] [--min 1.5] [--fps 10]
```
- Mede a diferença média entre quadros a 10 fps (cinza, 270×480) e acusa trecho parado ≥ 1,5 s fora das pausas
  declaradas. Imprime uma barra por segundo e sai 1 se reprovar.
- Validado com controle: clipe com 3 s parados no meio → acusa 3,0–5,9 s; com `--pausas 3-6` → aprova.
- Rode antes de entregar todo reel. Declare o cartão final e os holds intencionais como pausa.
- Requer ffmpeg no PATH e `pip install numpy`.
