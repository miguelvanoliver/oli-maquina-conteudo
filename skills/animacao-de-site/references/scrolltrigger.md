# ScrollTrigger na prática

## Como ler `start` e `end`
`start: "top 80%"` = "quando o **topo do gatilho** encostar em **80% da altura da tela**". A primeira palavra é do elemento; a segunda, da janela.
- Palavras válidas: `top`, `center`, `bottom`, ou valores em px e %.
- `end: "+=800"` mede a partir do `start`. Útil com pin: é quanto a seção fica presa.
- `end: "bottom top"` = quando o fundo do gatilho sair pelo topo da tela.
- Função também vale: `end: () => "+=" + painel.scrollWidth` (recalculada a cada refresh se usar `invalidateOnRefresh: true`).

## Propriedades que você vai usar
| Propriedade | Para quê |
|---|---|
| `trigger` | o elemento que define as posições |
| `scrub` | `true` ou segundos de atraso; liga o progresso à rolagem |
| `toggleActions` | `"play none none reverse"`: entrar, sair, voltar entrando, voltar saindo |
| `once` | roda uma vez e se destrói |
| `pin` | segura o gatilho (ou outro elemento) no lugar |
| `pinSpacing` | `true` (padrão) empurra o conteúdo seguinte; `false` deixa sobrepor |
| `anticipatePin: 1` | reduz o "pulo" quando o pin começa em rolagem rápida |
| `snap` | número, array, `"labels"` ou objeto `{ snapTo, duration, ease }` |
| `invalidateOnRefresh` | recalcula valores de função ao redimensionar |
| `onEnter`, `onLeave`, `onEnterBack`, `onLeaveBack`, `onUpdate`, `onToggle` | callbacks; `self.progress` e `self.direction` disponíveis |
| `markers` | depuração visual; nunca em produção |

## Padrões

### Revelar ao entrar, uma vez
```js
gsap.utils.toArray(".revela").forEach((el) => {
  gsap.from(el, {
    y: 30, autoAlpha: 0, duration: 0.7, ease: "power2.out",
    scrollTrigger: { trigger: el, start: "top 85%", once: true },
  });
});
```

### Muitos elementos: `batch`
Um gatilho por card numa grade de 60 itens custa caro. `batch` agrupa os que entram juntos. O `set` que esconde os
cards fica **no mesmo contexto** do `batch` (o mesmo `mm.add` ou `gsap.context`): quando o contexto é desfeito (troca
para movimento reduzido, desmonte do componente), o `set` é desfeito junto e os cards voltam a aparecer. Com o `set`
fora, os cards ficam invisíveis para sempre no modo reduzido.
```js
const mm = gsap.matchMedia(); // ou o mm que a página já usa
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.set(".card", { y: 30, autoAlpha: 0 });
  ScrollTrigger.batch(".card", {
    start: "top 90%",
    onEnter: (lote) => gsap.to(lote, { y: 0, autoAlpha: 1, stagger: 0.05, overwrite: true }),
  });
});
```

### Seção presa com etapas
```js
const tl = gsap.timeline({
  scrollTrigger: { trigger: ".etapas", start: "top top", end: "+=2000", pin: true, scrub: 0.4, snap: "labels" },
});
tl.addLabel("e1")
  .to(".etapa-1", { autoAlpha: 0, y: -40 })
  .from(".etapa-2", { autoAlpha: 0, y: 40 }, "<")
  .addLabel("e2")
  .to(".etapa-2", { autoAlpha: 0, y: -40 })
  .from(".etapa-3", { autoAlpha: 0, y: 40 }, "<")
  .addLabel("e3");
```

### Faixa horizontal presa
```js
const faixa = document.querySelector(".faixa");
const anda = gsap.to(faixa, {
  x: () => -(faixa.scrollWidth - window.innerWidth),
  ease: "none",
  scrollTrigger: {
    trigger: ".faixa-wrap", start: "top top",
    end: () => "+=" + (faixa.scrollWidth - window.innerWidth),
    pin: true, scrub: 0.5, invalidateOnRefresh: true,
  },
});
// gatilhos DENTRO da faixa usam containerAnimation:
gsap.from(".faixa .item-3", {
  autoAlpha: 0, y: 30,
  scrollTrigger: { trigger: ".faixa .item-3", containerAnimation: anda, start: "left 70%" },
});
```

### Ler o progresso sem animar
```js
ScrollTrigger.create({
  trigger: ".artigo", start: "top top", end: "bottom bottom",
  onUpdate: (self) => barra.style.transform = `scaleX(${self.progress})`,
});
```

## Armadilhas conhecidas
1. **`scrollTrigger` em tween filho de timeline.** Coloque o `scrollTrigger` na timeline, nunca nas peças dentro dela.
2. **Ordem de criação.** Crie os gatilhos na ordem em que aparecem na página. Se não der, use `refreshPriority` nos que precisam ser calculados primeiro (os de cima, principalmente com pin).
3. **Imagens sem tamanho.** Imagem que carrega depois muda a altura da página e todas as posições ficam erradas. Dê `width`/`height` ou `aspect-ratio` às imagens, ou chame `ScrollTrigger.refresh()` quando terminarem de carregar.
4. **Fontes.** Troca de fonte muda a altura dos blocos de texto. `document.fonts.ready.then(() => ScrollTrigger.refresh())`.
5. **Pin dentro de pai com `transform`, `filter` ou `will-change`.** `position: fixed` passa a se referir ao pai, e o pin "anda". Tire o transform do ancestral ou use `pinReparent: true` com cuidado.
6. **`from()` com gatilho.** O estado inicial é aplicado na hora (`immediateRender`). Se dois `from()` mexem no mesmo elemento, o segundo parte do estado errado. Use `fromTo()` ou `immediateRender: false`.
7. **Barra de endereço no celular.** A altura da janela muda quando a barra recolhe e dispara refresh. `ScrollTrigger.config({ ignoreMobileResize: true })` evita recálculo desnecessário. Prefira `svh`/`lvh` a `vh` em seções presas.
8. **SPA.** Ao trocar de rota, os gatilhos antigos continuam vivos se você não limpou. Veja `frameworks.md`.
9. **Rolagem suave de terceiros (Lenis).** Integre com o ticker do GSAP e avise o ScrollTrigger a cada rolagem:
   ```js
   const lenis = new Lenis();
   lenis.on("scroll", ScrollTrigger.update);
   gsap.ticker.add((t) => lenis.raf(t * 1000));
   gsap.ticker.lagSmoothing(0);
   ```
   Use um só sistema de suavização por página: Lenis **ou** ScrollSmoother.

## Depurar
- `markers: true` e `id: "nome"` no gatilho para identificar os marcadores.
- `ScrollTrigger.getAll()` no console mostra quantos existem. Se o número cresce a cada navegação, há vazamento.
- `ScrollTrigger.refresh()` no console: se a página "conserta" depois disso, o problema é ordem ou conteúdo que mudou de altura.
