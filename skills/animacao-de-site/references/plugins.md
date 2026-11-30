# Plugins do GSAP mais usados

Todos vêm no pacote `gsap` e são gratuitos desde a versão 3.13. Importe pelo subcaminho e registre uma vez:
```js
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";
import { Flip } from "gsap/Flip";
import { ScrollSmoother } from "gsap/ScrollSmoother";
import { DrawSVGPlugin } from "gsap/DrawSVGPlugin";
gsap.registerPlugin(ScrollTrigger, SplitText, Flip, ScrollSmoother, DrawSVGPlugin);
```
Registrar evita que o bundler descarte o plugin por achar que não é usado.

## SplitText — texto por linha, palavra ou letra
```js
SplitText.create(".manchete", {
  type: "lines,words",
  mask: "lines",          // cada linha ganha um invólucro que corta o que passa da borda
  autoSplit: true,        // refaz a quebra quando a fonte carrega ou a largura muda
  onSplit(self) {
    return gsap.from(self.lines, {   // devolver o tween deixa o plugin trocar sem perder progresso
      yPercent: 100, duration: 0.8, ease: "expo.out", stagger: 0.08,
    });
  },
});
```
- `type`: `"chars"`, `"words"`, `"lines"` ou combinações. Quebre só o que vai animar: letras geram muitos nós.
- `mask`: `"lines"`, `"words"` ou `"chars"` (um só).
- `aria: "auto"` (padrão) mantém o texto legível para leitor de tela.
- `linesClass: "linha++"` gera `linha1`, `linha2`…
- Depois de animar algo que não repete, `split.revert()` devolve o HTML original e alivia o DOM.
- Espere a fonte: sem `autoSplit`, crie o split dentro de `document.fonts.ready.then(...)`, senão as linhas são calculadas com a fonte reserva.

## Flip — animar mudança de layout
Grave o estado, mude o DOM ou as classes, anime a diferença.
```js
const itens = gsap.utils.toArray(".grade .item");
const estado = Flip.getState(itens);
grade.classList.toggle("em-lista");          // a mudança real de layout
Flip.from(estado, {
  duration: 0.6, ease: "power2.inOut",
  absolute: true,                             // evita que itens empurrem uns aos outros durante a transição
  stagger: 0.02,
  onEnter: (el) => gsap.fromTo(el, { autoAlpha: 0, scale: 0.9 }, { autoAlpha: 1, scale: 1 }),
  onLeave: (el) => gsap.to(el, { autoAlpha: 0, scale: 0.9 }),
});
```
Bom para: filtro de portfólio, card que abre em destaque, item que muda de contêiner, troca grade/lista. Use `data-flip-id` para ligar elementos diferentes que representam a mesma coisa (miniatura → foto grande).

## ScrollSmoother — rolagem suavizada nativa
Estrutura obrigatória:
```html
<div id="smooth-wrapper">
  <div id="smooth-content">…todo o conteúdo rolável…</div>
</div>
```
```js
ScrollSmoother.create({ smooth: 1, effects: true, smoothTouch: 0.1 });
```
- `data-speed="0.8"` faz o elemento andar mais devagar que a rolagem (parallax). `data-speed="auto"` em imagem dentro de contêiner com `overflow: hidden`.
- `data-lag="0.3"` faz o elemento "chegar atrasado".
- Elementos `position: fixed` ficam **fora** do `#smooth-content`.
- Não use junto com Lenis. Escolha um.

## DrawSVG — traço que se desenha
```js
gsap.from(".linha-mapa path", {
  drawSVG: "0%", ease: "none",
  scrollTrigger: { trigger: ".mapa", start: "top 70%", end: "bottom 40%", scrub: true },
});
```
O caminho precisa de `stroke` visível. `drawSVG: "50% 50%"` começa do meio para as pontas.

## Outros que resolvem casos comuns
- **ScrollToPlugin:** `gsap.to(window, { scrollTo: "#contato", duration: 0.8 })` para âncoras com curva própria.
- **Observer:** detecta roda, toque e arraste sem precisar de rolagem real; base de seções em tela cheia que trocam por gesto.
- **MotionPathPlugin:** objeto seguindo um `path` do SVG, com `autoRotate`.
- **CustomEase:** `CustomEase.create("marca", "M0,0 C0.2,0.8 0.3,1 1,1")` para ter a curva da marca com nome.
- **Draggable + InertiaPlugin:** carrossel arrastável que continua deslizando ao soltar.
- **TextPlugin / ScrambleTextPlugin:** troca de texto letra a letra. Usar com moderação.

## Regra geral de plugin
Se o efeito pode ser feito com um `to()` simples, não traga plugin. Cada plugin a mais é peso, superfície de erro e mais uma coisa para limpar no desmonte.
