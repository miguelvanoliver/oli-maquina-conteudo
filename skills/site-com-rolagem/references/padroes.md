# Padrões de rolagem com código

Exemplos curtos, em JS puro com GSAP + ScrollTrigger. Ajuste nomes de classe e caminhos ao projeto. Todos supõem:
```js
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
const mm = gsap.matchMedia();
```

## 1. Sequência de quadros no canvas
```html
<section class="giro">
  <canvas class="giro-tela" aria-label="[DESCRIÇÃO DO QUE A SEQUÊNCIA MOSTRA]" role="img"></canvas>
  <p class="giro-legenda">[TEXTO QUE ACOMPANHA]</p>
</section>
```
```js
function criarSequencia({ canvas, pasta, total }) {
  const ctx = canvas.getContext("2d");
  const imgs = new Array(total);
  let atual = -1;

  const src = (i) => `${pasta}/q_${String(i + 1).padStart(4, "0")}.webp`;
  const carregar = (i) => {
    if (imgs[i]) return imgs[i];
    const img = new Image();
    img.decoding = "async";
    img.src = src(i);
    img.onload = () => i === atual && desenhar(i, true);
    return (imgs[i] = img);
  };

  function ajustar() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = canvas.clientWidth * dpr;
    canvas.height = canvas.clientHeight * dpr;
    desenhar(Math.max(atual, 0), true);
  }

  function desenhar(i, forcar = false) {
    if (i === atual && !forcar) return;      // só desenha quando o índice muda
    atual = i;
    const img = carregar(i);
    if (!img.complete || !img.naturalWidth) return;
    // "cover": preenche o canvas sem distorcer
    const e = Math.max(canvas.width / img.naturalWidth, canvas.height / img.naturalHeight);
    const w = img.naturalWidth * e, h = img.naturalHeight * e;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.drawImage(img, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
  }

  // pré-carrega em lotes depois do primeiro quadro
  carregar(0).onload = () => {
    desenhar(0, true);
    let i = 1;
    (function lote() {
      for (const fim = Math.min(i + 12, total); i < fim; i++) carregar(i);
      if (i < total) setTimeout(lote, 60);
    })();
  };

  addEventListener("resize", ajustar);
  ajustar();
  return { desenhar, total };
}

mm.add("(prefers-reduced-motion: no-preference)", () => {
  const retrato = matchMedia("(orientation: portrait)").matches;
  const seq = criarSequencia({
    canvas: document.querySelector(".giro-tela"),
    pasta: retrato ? "/quadros/retrato" : "/quadros/paisagem",
    total: 120,
  });
  const estado = { q: 0 };
  gsap.to(estado, {
    q: seq.total - 1, ease: "none", snap: "q",
    scrollTrigger: { trigger: ".giro", start: "top top", end: "+=250%", pin: true, scrub: 0.3 },
    onUpdate: () => seq.desenhar(estado.q),
  });
});

mm.add("(prefers-reduced-motion: reduce)", () => {
  // sem pin: mostra um quadro escolhido como imagem fixa, da pasta da orientação da tela
  const c = document.querySelector(".giro-tela");
  const retrato = matchMedia("(orientation: portrait)").matches;
  const img = Object.assign(new Image(), {
    src: `/quadros/${retrato ? "retrato" : "paisagem"}/q_0060.webp`,
    alt: c.getAttribute("aria-label") || "",
  });
  c.hidden = true;            // esconde, não remove: o canvas tem de existir se a preferência mudar
  c.after(img);
  return () => { img.remove(); c.hidden = false; };   // desfaz ao sair do modo reduzido
});
```
O ramo reduzido **esconde** o canvas em vez de trocá-lo (`replaceWith`). Com a troca, quem abre a página com movimento
reduzido e depois desliga a preferência volta ao ramo normal sem canvas: `getContext` de `null` e a seção fica vazia.
Se a orientação mudar com a página aberta, recarregar a sequência é aceitável; para isso, crie a sequência dentro de `mm.add` com as condições `(orientation: portrait)` e `(orientation: landscape)` separadas.

## 2. Camadas em parallax
```html
<section class="cena">
  <img class="camada" data-v="0.15" src="/img/fundo.webp" alt="" width="1600" height="1000">
  <img class="camada" data-v="0.35" src="/img/meio.webp" alt="" width="1600" height="1000">
  <h2 class="camada" data-v="0.6">[TÍTULO DA SEÇÃO]</h2>
</section>
```
```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.utils.toArray(".cena .camada").forEach((el) => {
    const v = parseFloat(el.dataset.v);       // 0 = parado; maior = anda mais
    gsap.fromTo(el, { yPercent: -10 * v * 2 }, {
      yPercent: 10 * v * 2, ease: "none",
      scrollTrigger: { trigger: ".cena", start: "top bottom", end: "bottom top", scrub: true },
    });
  });
});
```
- A seção precisa de `overflow: hidden` e as camadas de sobra de tamanho para não mostrar borda.
- Três camadas costumam bastar. Diferenças pequenas de velocidade já dão profundidade.
- No celular, reduza `v` pela metade ou desligue: a tela é estreita e o efeito vira tremedeira.

## 3. Caminho SVG que se desenha (sem plugin)
```html
<svg class="trajeto" viewBox="0 0 400 1200" preserveAspectRatio="xMidYMin meet" aria-hidden="true">
  <path d="M200 0 C 380 200, 20 400, 200 600 S 380 1000, 200 1200" fill="none" stroke="currentColor" stroke-width="3"/>
</svg>
```
```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  const p = document.querySelector(".trajeto path");
  const L = p.getTotalLength();
  gsap.set(p, { strokeDasharray: L, strokeDashoffset: L });
  gsap.to(p, {
    strokeDashoffset: 0, ease: "none",
    scrollTrigger: { trigger: ".trajeto", start: "top 70%", end: "bottom 60%", scrub: true },
  });
});
```
Para marcar pontos ao longo do caminho (etapas), crie um gatilho por ponto com `start` na posição dele e acenda o rótulo quando a linha chegar. Com o plugin DrawSVG o código encurta (`drawSVG: "0%"`), mas o resultado é o mesmo.

## 4. Faixa lateral presa
```html
<section class="faixa-wrap">
  <div class="faixa">
    <article class="painel">[ETAPA 1]</article>
    <article class="painel">[ETAPA 2]</article>
    <article class="painel">[ETAPA 3]</article>
    <article class="painel">[ETAPA 4]</article>
  </div>
</section>
```
```css
.faixa-wrap { overflow: hidden; }
.faixa { display: flex; width: max-content; }
.painel { width: min(80vw, 900px); height: 100svh; flex: none; }
@media (prefers-reduced-motion: reduce), (max-width: 600px) {
  .faixa { display: grid; width: auto; }       /* vira lista vertical */
  .painel { width: auto; height: auto; }
}
```
```js
mm.add("(prefers-reduced-motion: no-preference) and (min-width: 601px)", () => {
  const faixa = document.querySelector(".faixa");
  const distancia = () => faixa.scrollWidth - innerWidth;
  gsap.to(faixa, {
    x: () => -distancia(), ease: "none",
    scrollTrigger: {
      trigger: ".faixa-wrap", start: "top top", end: () => "+=" + distancia(),
      pin: true, scrub: 0.4, invalidateOnRefresh: true,
      snap: { snapTo: 1 / (faixa.children.length - 1), duration: 0.3, ease: "power1.inOut" },
    },
  });
});
```
A distância de rolagem fica igual à largura percorrida: a sensação é de que o dedo empurra a faixa. No celular estreito, a lista vertical costuma ler melhor que a faixa.

## 5. Tipografia que se move
Uma frase grande que atravessa a tela enquanto a seção passa.
```html
<section class="frase-wrap"><p class="frase">[FRASE CURTA DE IMPACTO]</p></section>
```
```css
.frase-wrap { overflow: hidden; padding-block: 20svh; }
.frase { white-space: nowrap; font-size: clamp(3rem, 12vw, 12rem); line-height: 1; }
```
```js
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.fromTo(".frase", { xPercent: 10 }, {
    xPercent: -60, ease: "none",
    scrollTrigger: { trigger: ".frase-wrap", start: "top bottom", end: "bottom top", scrub: true },
  });
});
```
- A frase tem de caber legível em algum momento do trajeto. Confira na captura de 50%.
- Com movimento reduzido, a frase quebra em linhas (`white-space: normal`) e fica parada.
- Variação: palavras que acendem uma a uma conforme a rolagem (opacidade de 0,2 para 1 com `stagger` dentro de um `scrub`).

## 6. Revelações
Peças pequenas que dão vida sem prender ninguém.

**Imagem que abre por recorte**
```js
gsap.utils.toArray(".abre").forEach((el) => {
  gsap.fromTo(el, { clipPath: "inset(12% 12% 12% 12%)" }, {
    clipPath: "inset(0% 0% 0% 0%)", ease: "none",
    scrollTrigger: { trigger: el, start: "top 85%", end: "top 35%", scrub: true },
  });
});
```

**Cor de fundo que troca por seção**
```js
gsap.utils.toArray("[data-fundo]").forEach((sec) => {
  ScrollTrigger.create({
    trigger: sec, start: "top 50%", end: "bottom 50%",
    onToggle: (s) => s.isActive && gsap.to("body", { backgroundColor: sec.dataset.fundo, duration: 0.5 }),
  });
});
```
Confira o contraste do texto com cada cor de fundo, não só com a primeira.

**Bloco que encaixa** (sobe e assenta uma vez)
```js
gsap.set(".encaixa", { y: 28, autoAlpha: 0 }); // estado inicial antes de rolar, evita piscar
ScrollTrigger.batch(".encaixa", {
  start: "top 88%", once: true,
  onEnter: (lote) => gsap.to(lote, { y: 0, autoAlpha: 1, duration: 0.6, ease: "power3.out", stagger: 0.06 }),
});
```

## Depois de montar
- `ScrollTrigger.refresh()` quando fontes e imagens terminarem de carregar.
- Rode a checagem de `checagem.md` antes de mostrar a qualquer pessoa.
