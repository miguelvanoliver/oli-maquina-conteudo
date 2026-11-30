# Desempenho de animação no navegador

## O que o navegador faz a cada quadro
1. **Estilo** — calcula o CSS que vale para cada elemento.
2. **Layout** — calcula tamanho e posição de tudo.
3. **Pintura** — desenha pixels em camadas.
4. **Composição** — junta as camadas na tela (pode rodar na GPU).

Animar uma propriedade refaz a etapa dela **e todas as seguintes**. Por isso:

| Propriedade | Refaz | Custo |
|---|---|---|
| `transform` (x, y, scale, rotation), `opacity` | só composição | baixo |
| `color`, `background-color`, `box-shadow`, `border-radius` | pintura + composição | médio |
| `filter: blur()` grande, `backdrop-filter` | pintura pesada | alto, piora no celular |
| `width`, `height`, `top`, `left`, `margin`, `padding`, `font-size` | layout + tudo | alto |

A 60 quadros por segundo sobram ~16 ms por quadro, e o navegador usa parte disso. Em telas de 120 Hz, metade.

## Trocas que resolvem quase tudo
- Mover: `x`/`y` em vez de `left`/`top`.
- Crescer: `scale` em vez de `width`/`height`. Se o texto distorce, anime o contêiner com `scale` e compense o filho, ou use Flip.
- Sombra que cresce: anime a `opacity` de um pseudo-elemento que já tem a sombra final.
- Desfoque: anime a `opacity` entre a versão nítida e uma versão já desfocada, em vez de animar o raio do `blur`.
- Revelar com recorte: `clip-path: inset()` é aceitável em áreas pequenas; em tela cheia, teste no celular.

## Layout thrashing (ler e escrever intercalado)
Ler uma medida (`offsetHeight`, `getBoundingClientRect()`) logo depois de escrever um estilo força o navegador a recalcular o layout na hora. Num laço, isso multiplica.
```js
// ruim: lê, escreve, lê, escreve…
itens.forEach((el) => { el.style.height = el.scrollHeight + "px"; });

// bom: lê tudo, depois escreve tudo
const alturas = itens.map((el) => el.scrollHeight);
itens.forEach((el, i) => { el.style.height = alturas[i] + "px"; });
```
O GSAP já agrupa leituras e escritas dos próprios tweens. O risco está no seu código em volta: callbacks de `onUpdate`, eventos de `scroll` e `mousemove`.

## Hábitos
- **Eventos rápidos** (`mousemove`, `pointermove`, `scroll`): não crie tween novo por evento. `const moveX = gsap.quickTo(el, "x", { duration: 0.4, ease: "power3" })` e chame `moveX(valor)`.
- **`will-change`**: aplique pouco antes de animar e tire depois (`clearProps: "willChange"` ou `onComplete`). Fixo em dezenas de elementos consome memória de GPU e pode piorar.
- **Fora da tela não anima**: animação contínua (loop de fundo, marquee) pausa quando sai da viewport. `ScrollTrigger.create({ trigger, onToggle: (s) => s.isActive ? tl.play() : tl.pause() })`.
- **Aba em segundo plano**: o GSAP já desacelera com `requestAnimationFrame`; não force `setInterval`.
- **Imagens grandes animando `scale`**: sirva a imagem no tamanho de exibição, não 4000 px escalada.
- **Quantidade**: dezenas de elementos animando ao mesmo tempo, ok. Centenas de nós de texto (SplitText por letra em parágrafo longo), repense.

## Medir em vez de achar
1. DevTools > Performance > CPU 4× mais lenta > gravar enquanto rola ou dispara a animação.
2. Procure blocos roxos (layout) e verdes (pintura) repetindo a cada quadro e quadros vermelhos na faixa "Frames".
3. DevTools > Rendering > "Paint flashing" mostra o que está repintando. Se a tela inteira pisca durante uma animação de um botão, algo está errado.
4. "Layer borders" mostra camadas promovidas. Muitas = memória demais.
5. Teste num celular real de entrada quando o site depende de animação. O notebook de desenvolvimento esconde o problema.
