# Reel inteiro em pontos (repouso nítido)

Padrão para um reel em que **tudo** passa por nuvem de pontos (personagem, cards, cenário, logo) e mesmo assim o texto
continua legível. Junta as correções de vários reels reais para ninguém repetir. Custo zero: Chrome local (Playwright
ou HyperFrames) + mapa de profundidade com Depth Anything V2 **Small** (Apache-2.0) só nas falas
(ver skill `nuvem-de-pontos`).

## 1. A regra visual
- **O vídeo INTEIRO é em pontos.** Ponto só na entrada das falas parece efeito colado.
- **Mas o repouso de cada cena é o quadro REAL e nítido.** Ciclo por cena: nuvem → pontos se formam → dissolve no
  quadro real (~1,3 s após o corte) → texto 100% legível → volta a pontos ~0,8 s antes do corte. Texto ilegível em
  pontos é reprovação certa.
- **Transição = o objeto se desfaz numa nuvem volumétrica e a nuvem condensa no próximo.** O logo ou símbolo final
  também nasce da nuvem (nuvem mais longa, ~1,1 s).
- **Elementos de assinatura da marca sempre presentes** (ex.: órbitas tracejadas inclinadas, ligações entre pontos de
  âncora com um pulso que viaja), mais um HUD de rastreio discreto.
- Pessoa em pontos: **cor real + brilho leve**. Rampa monocromática na pele costuma sair com cor estranha; contorno
  aceso pelo salto de profundidade; cenário rarefeito recuando.

## 2. Câmera (só onde fizer sentido)
- Cada cena mora num lugar do "mundo"; um **whip** (lateral ou vertical) leva a câmera até a próxima, com nuvem parcial
  (0,6) para o conteúdo ser **arrastado**, não sumir.
- Planos por cena: `fala` (push lento) · `texto` (pan seguindo o texto) · `escada` (descida diagonal) · `plano3d`
  (chão inclinado) · `foco` (de card em card) · `logo` (aproxima girando).
- **Curso curto:** deslocamento lateral ≤ 0,03 da largura e zoom ≥ 1,52. Mais que isso corta texto na margem ou
  empurra os cards para a faixa da legenda.

## 3. Camadas: o que nunca vai para os pontos
- **Legenda, barra do topo e botões ficam NÍTIDOS:** renderize um quadro base sem interface + uma camada de UI em PNG
  com alfa, composta por cima depois dos pontos.
- Cortina preta e clarão de transição do motor de cena também saem do quadro base: a nuvem já faz a transição; senão
  aparece um buraco escuro de ~0,7 s.
- Especificidade de CSS: na camada de UI, um seletor amplo (`#root *`) vence uma classe mesmo com `!important`.
  Esconda tudo com o seletor amplo e reabra só a UI das cenas.
- HUD: **nada sobre o rosto** e nada abaixo de 62% da altura (faixa da legenda); rótulos de âncoras próximas em
  alturas e lados diferentes. Nas cenas de texto, só cantoneiras, sem coordenadas (cobrem o texto).
- Nas cenas de texto, **sem relevo** (profundidade ~0,1 e sem recuo do fundo): relevo borra as letras.
- Plano aberto (orador pequeno, plateia na frente) só funciona porque termina no quadro real; em pontos puros a plateia
  vira o primeiro plano e o orador some.

## 4. Conteúdo
- **Gancho = caso real com dano verificável** (prejuízo, multa, decisão errada com custo). Boato óbvio não sustenta.
  Separe a data do fato da data da reportagem. Nome de vítima: sem foto e com cuidado editorial.
- **"Como checar a resposta da IA" = prompts de extração**, nunca perguntas rasas: (1) separe fonte de dedução, com
  link e data, e permita "sem fonte"; (2) dê o melhor argumento contra a própria resposta; (3) liste as premissas
  sobre o meu caso que você assumiu e me pergunte as que mudam a resposta. Na tela, como card de prompt para copiar.
- Se a narração muda o que um trecho reaproveitado ensina, corte o trecho que contradiz.
- Texto sem tiques de IA ("não é X, é Y").

## 5. Pipeline e armadilhas
1. Voz → segmentos de cena → mix → cenas → preparação dos quadros → passe de pontos → composição da UI → encode.
2. **O áudio do reel vem da mix do episódio**, não de um mp4 antigo (um render de versão anterior corta o vídeo).
3. Loudness final: o `loudnorm` de uma passada fica ~1 dB abaixo; use ganho + `alimiter` e **meça** com `ebur128`.
4. Windows: servir os quadros ao Chrome por servidor HTTP local pode derrubar conexão e ficar lento demais por quadro.
   Use interceptação de requisição do Playwright (`page.route`) para entregar os arquivos.
5. Render longo **fora da sessão interativa** (processo separado, retomável). Arquivo de profundidade truncado por
   queda: valide com `PIL.Image.open(p).load()` e apague o corrompido antes de retomar.
6. Chrome headless às vezes não abre a página (navigation timeout): 3 tentativas, menos workers. Se um antivírus
   apagar arquivo do Chromium baixado, aponte o motor para o Chrome do sistema.
7. **Patch por substituição de texto: comentário em linha própria.** Comentário colado no meio da linha já engoliu o
   resto do código (quebrou a sintaxe numa vez; deixou CSS inválido em silêncio noutra). Depois de um patch, imprima o
   valor resultante.
8. **Valide o instrumento:** legenda "dobrada" parecia bug do motor de pontos; era o quadro base renderizado com UI.
   Compare quadro base × camada de UI × pontos antes de mexer no motor.

## 6. Entrega e limpeza
- Cópia final numa pasta de entregas, backup da versão anterior, prévia leve (720p, ≤ 30 MB) para conferir no celular.
  Publicar só com o "sim" do dono.
- **Quadros são temporários:** aprovado e copiado, apague as pastas de quadros (base, UI, pontos) e os pilotos. Um reel
  desses pode deixar vários GB para trás. Re-render custa tempo, não dinheiro.
