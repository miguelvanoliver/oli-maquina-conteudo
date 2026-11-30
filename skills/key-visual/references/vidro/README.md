# vidro.js v0.1 — vidro fosco com refração em WebGL2

Motor único: **copie** `vidro.js` para o projeto junto com o número da versão. Não edite a cópia;
mudança vira versão nova aqui. É WebGL2 puro, sem dependências, roda local e não tem custo.

## O que faz
- Refração com índice diferente por canal de cor: franja cromática só onde o vidro inclina, na borda.
- Bisel pela distância à borda (retângulo arredondado: card, pílula, círculo/lente).
- Fosco por mipmap + disco de 16 amostras: suave mesmo sobre fundo de pontos esparsos.
- Luz de contorno com um ângulo único (`luz`, em graus), realce de Fresnel na borda e sombra suave.
- **Determinístico:** o mesmo estado gera o mesmo quadro. Para provar no seu projeto, renderize o mesmo
  `t` duas vezes e compare os pixels (diferença zero); renderize um `t` diferente como controle (tem de mudar).

## Uso
```html
<canvas id="c" width="1080" height="1920"></canvas>
<script src="vidro.js"></script>
<script>
  const img = new Image(); img.src = 'fundo.jpg';
  img.onload = () => {
    const v = criarVidro(document.getElementById('c'), { fundo: img });
    if (!v.ok) { /* sem WebGL2: usar o fallback CSS */ return; }
    v.desenhar({ luz: -55, formas: [
      { x: 100, y: 520, w: 520, h: 92, r: 46, espessura: 22, fosco: 18 },   // pílula
      { x: 100, y: 720, w: 640, h: 300, r: 40, espessura: 40, fosco: 22 },  // card
    ]});
  };
</script>
```
Coordenadas em pixels do canvas (origem no topo-esquerdo). `r` = raio do canto (`w/2` = pílula ou círculo).
Até 8 formas por canvas.

## Presets de partida
| Peça | Parâmetros |
|---|---|
| pílula | `r: h/2, espessura: 22, fosco: 18, borda: [.5,.67,1,.7]` |
| card | `r: 40, espessura: 40, fosco: 22` (resto no padrão: força 1,6; ior 1,10/1,12/1,14; tinta escura 28%) |
| lente | `r: w/2, espessura: 120, fosco: 0, forca: 1.0, ior: [1.27,1.30,1.33], tinta: [0,.18,.55,.10], borda: [.55,.9,1,.9]` |

Ajuste `tinta` e `borda` para a cor da sua marca (`[r, g, b, intensidade]`, de 0 a 1).

Dois erros já evitados: fosco com 24 amostras puras gera chuvisco sobre pontos; lente com força alta (~2,2)
e ior muito espalhado gera estrias de cor.

## Em vídeo renderizado quadro a quadro (HTML → vídeo)
1. Na cena, um `<canvas width=1080 height=1920>` atrás do texto, e o fundo como `<img>` ou `<video>` do mesmo enquadramento.
2. Crie o vidro com `const v = criarVidro(canvas, { fundo: el })`.
3. Na timeline de animação (ex.: GSAP), faça tween de um objeto de estado com `onUpdate: () => v.desenhar(estado)`.
   O quadro passa a depender só de `t`.
4. Texto e ícones ficam no DOM, por cima. O vidro é só a superfície.
5. Sem WebGL2 (`v.ok === false`), use o fallback CSS:
   `backdrop-filter: blur(20px) saturate(180%); background: rgba(255,255,255,.06–.18); border-top: 1px solid rgba(255,255,255,.3)`.

## Limite
O WebGL não enxerga o DOM atrás dele: o fundo precisa ser uma imagem, vídeo ou canvas conhecido.
Se o fundo é outro canvas (ex.: uma cena de pontos), passe esse canvas como `fundo`.

## Teste local
No Chrome headless com arquivo local, use as flags
`--allow-file-access-from-files --use-angle=swiftshader --enable-unsafe-swiftshader`.
