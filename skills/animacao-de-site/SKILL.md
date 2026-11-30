---
name: animacao-de-site
description: Escreve e corrige animação de site com GSAP — tweens, curvas, stagger, timeline com parâmetro de posição, ScrollTrigger (pin, scrub, gatilhos), plugins (SplitText, Flip, ScrollSmoother, DrawSVG), uso em React/Next, Vue e Svelte, gsap.matchMedia, prefers-reduced-motion e desempenho. Use quando o pedido citar GSAP, ScrollTrigger, timeline, "animar a entrada", "texto entrando por linha", pin de seção ou animação que trava, vaza memória ou some no React. Não use para decidir SE algo deve animar (isso é a revisao-de-animacao) nem para o roteiro de um site guiado pela rolagem (isso é o site-com-rolagem).
license: MIT
---

# Animação de site com GSAP

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

Skill de implementação. Recebe uma intenção de movimento já decidida ("o título entra por linhas", "a seção fica presa enquanto os cards trocam") e entrega código GSAP correto, limpo e que não pesa.

Tudo aqui é local e gratuito: o GSAP e todos os plugins estão liberados no npm desde a versão 3.13. Nenhuma etapa exige serviço pago.

## Antes de escrever código

1. **Confirme a intenção.** Se ninguém decidiu ainda o que deve se mover e por quê, passe pela skill `revisao-de-animacao` primeiro. Código bonito para um movimento sem propósito continua sendo excesso.
2. **Descubra a pilha.** HTML puro, React/Next, Vue/Nuxt ou Svelte/SvelteKit? Isso muda só a forma de criar e limpar (veja `references/frameworks.md`); a API do GSAP é a mesma.
3. **Instale e registre uma vez.**
   ```bash
   npm i gsap            # núcleo + todos os plugins
   npm i @gsap/react     # só se for React
   ```
   ```js
   import { gsap } from "gsap";
   import { ScrollTrigger } from "gsap/ScrollTrigger";
   gsap.registerPlugin(ScrollTrigger); // registre no topo do módulo, uma vez
   ```
   Sem bundler, use os arquivos do CDN (jsDelivr ou cdnjs) com versão fixa, nunca "latest".

## O núcleo em 6 ideias

### 1. Três verbos e um atalho
- `gsap.to(alvo, vars)` vai do estado atual até `vars`.
- `gsap.from(alvo, vars)` parte de `vars` e volta ao estado do CSS. Bom para entradas, porque o layout final fica no CSS.
- `gsap.fromTo(alvo, de, para)` controla os dois lados. Use quando o estado inicial do CSS não é confiável.
- `gsap.set(alvo, vars)` aplica na hora, sem animar.

Prefira os atalhos de transformação: `x`, `y`, `xPercent`, `yPercent`, `scale`, `rotation`. Use `autoAlpha` em vez de `opacity` quando o elemento deve sumir de verdade (ele liga `visibility: hidden` no zero e evita clique fantasma).

```js
gsap.from(".hero-titulo", { y: 40, autoAlpha: 0, duration: 0.8, ease: "power3.out" });
```

### 2. Curva é personalidade
Nomes do GSAP: `power1` a `power4` (do suave ao forte), `expo`, `sine`, `back`, `elastic`, `bounce`, cada um com `.in`, `.out` e `.inOut`. Regra de bolso:
- **Entrando na tela:** `.out` (chega rápido e assenta). `power2.out` a `power4.out`, `expo.out` para algo mais seco.
- **Saindo:** `.in`, mais curto que a entrada.
- **Indo de um lugar a outro na tela:** `.inOut`.
- **Ligado à rolagem com scrub:** `"none"`, porque quem dita o ritmo é o dedo.
- `back` e `elastic` só onde há intenção lúdica; em interface séria eles cansam.

Defina padrões por projeto e pare de repetir: `gsap.defaults({ duration: 0.6, ease: "power2.out" })`.

### 3. Stagger, o atraso em cascata
```js
gsap.from(".card", {
  y: 24, autoAlpha: 0,
  stagger: { each: 0.06, from: "start" }, // ou amount: 0.4 para dividir um tempo total
});
```
`from` aceita `"start"`, `"center"`, `"end"`, `"edges"`, `"random"` ou um índice. Para grade, `grid: "auto"` faz a onda sair do ponto escolhido. Mantenha o total da cascata abaixo de ~0,5 s: lista longa com `each` fixo vira espera.

### 4. Timeline e parâmetro de posição
Timeline é onde a coreografia vive. O terceiro argumento diz **quando** cada peça entra:

| Posição | Significa |
|---|---|
| `1.2` | no segundo 1,2 da timeline |
| `"+=0.3"` | 0,3 s depois do fim da timeline atual |
| `"-=0.2"` | 0,2 s antes do fim (sobrepõe) |
| `"<"` | junto com o início da anterior |
| `">"` | no fim da anterior (o padrão) |
| `"<0.15"` | 0,15 s depois do início da anterior |
| `"<50%"` | na metade da anterior |
| `"titulo"` / `"titulo+=0.2"` | num rótulo criado com `addLabel` |

```js
const tl = gsap.timeline({ defaults: { duration: 0.7, ease: "power3.out" } });
tl.from(".nav", { y: -20, autoAlpha: 0 })
  .from(".hero-titulo", { y: 40, autoAlpha: 0 }, "<0.1")
  .from(".hero-sub", { y: 20, autoAlpha: 0 }, "<0.15")
  .addLabel("cta")
  .from(".hero-cta", { scale: 0.96, autoAlpha: 0, duration: 0.4 }, "cta");
```
Controle: `tl.play()`, `pause()`, `reverse()`, `seek("cta")`, `progress(0.5)`, `timeScale(2)`, `kill()`. Sobreposição pequena (`"<0.1"`, `"-=0.2"`) é o que faz uma sequência parecer ensaiada em vez de enfileirada.

### 5. ScrollTrigger: a rolagem como gatilho ou como controle
Dois modos, escolha um por animação:
- **Gatilho:** a animação roda sozinha quando o elemento entra. `toggleActions: "play none none reverse"` (ordem: entrar, sair, voltar entrando, voltar saindo) ou `once: true`.
- **Scrub:** o progresso da animação segue a barra de rolagem. `scrub: true` (colado) ou `scrub: 0.6` (segundos de suavização).

```js
gsap.timeline({
  scrollTrigger: {
    trigger: ".secao-produto",
    start: "top top",        // topo do gatilho encosta no topo da tela
    end: "+=1500",           // dura 1500 px de rolagem
    pin: true,               // segura a seção enquanto isso
    scrub: 0.5,
    // markers: true,        // ligue só para depurar
  },
})
  .to(".produto-img", { scale: 1.15, ease: "none" })
  .to(".produto-texto", { yPercent: -30, autoAlpha: 1, ease: "none" }, "<");
```
Detalhes que quebram projetos estão em `references/scrolltrigger.md`: ordem de criação, `refresh()` depois de imagens, pin dentro de pai com transform, rolagem horizontal com `containerAnimation`, `batch`.

### 6. Plugins mais usados
Resumo aqui, uso completo em `references/plugins.md`:
- **SplitText** quebra texto em linhas, palavras e letras; `mask: "lines"` faz a linha subir por trás de uma máscara; `autoSplit: true` + `onSplit` refaz a quebra quando a fonte carrega ou a largura muda.
- **Flip** anima mudança de layout (filtro de grade, item que vira destaque, troca de contêiner): grava o estado, muda o DOM, anima a diferença.
- **ScrollSmoother** suaviza a rolagem nativa e dá `data-speed`/`data-lag` para parallax simples. Depende do ScrollTrigger.
- **DrawSVG** desenha traço de SVG (`drawSVG: "0%"` → `"100%"`).
- Também: ScrollToPlugin (rolar até âncora), Observer (gestos e roda sem rolagem), MotionPath (seguir caminho), CustomEase (curva própria), Draggable + Inertia (arrastar com inércia).

## Responsivo e movimento reduzido
Use `gsap.matchMedia()` para criar animações diferentes por breakpoint e para respeitar `prefers-reduced-motion`. Tudo criado dentro dele é desfeito sozinho quando a condição deixa de valer.

```js
const mm = gsap.matchMedia();
mm.add(
  {
    desktop: "(min-width: 900px)",
    movimento: "(prefers-reduced-motion: no-preference)", // cobre o celular comum
    reduzir: "(prefers-reduced-motion: reduce)",
  },
  (ctx) => {
    const { desktop, reduzir } = ctx.conditions;
    if (reduzir) {
      gsap.from(".hero-titulo", { autoAlpha: 0, duration: 0.3 }); // só um esmaecer curto
      return;
    }
    gsap.from(".hero-titulo", { y: desktop ? 60 : 30, autoAlpha: 0, duration: 0.9 });
  }
);
```
A função só roda se **alguma** condição bater. Sem `movimento`, um celular sem preferência de movimento reduzido não
bate em `desktop` nem em `reduzir` e fica sem animação nenhuma, sem erro. Inclua sempre um par de condições que cubra
todo visitante (`movimento` + `reduzir`) e use `desktop` só para ajustar valores.
Com movimento reduzido: sem pin longo, sem parallax, sem scrub de grandes deslocamentos. O conteúdo tem que aparecer no estado final e ficar legível.

## Desempenho (resumo)
- Anime `transform` e `opacity`. `width`, `height`, `top`, `left`, `margin` e `box-shadow` forçam layout ou pintura a cada quadro.
- `will-change: transform` só no que está animando agora, e remova depois. Em tudo, gasta memória de GPU.
- Movimento ligado ao mouse: `gsap.quickTo(el, "x", { duration: 0.3 })` em vez de criar tween a cada evento.
- Muitos elementos entrando pela rolagem: `ScrollTrigger.batch` em vez de um gatilho por elemento.
- Não misture leitura e escrita de layout no mesmo laço (veja `references/desempenho.md`).

## Limpeza (onde mais se erra)
Toda animação criada num componente precisa morrer com ele. Em React use `useGSAP`; em Vue e Svelte, `gsap.context()` + `ctx.revert()` no desmonte. Sem isso: ScrollTriggers duplicados, pin que deixa espaço vazio, animação rodando em elemento que já saiu da tela. Receitas em `references/frameworks.md`.

## Checagem antes de entregar
- [ ] Rodei no navegador e olhei (não só "compila"). Com `markers: true` para conferir início e fim do ScrollTrigger, e removi depois.
- [ ] Testei com `prefers-reduced-motion: reduce` ligado (DevTools > Rendering > Emulate CSS media feature).
- [ ] Testei em largura de celular (390 px) e com CPU 4× mais lenta no painel Performance.
- [ ] Recarreguei a página no meio da rolagem: as posições continuam certas?
- [ ] Em framework: naveguei para outra rota e voltei. Nenhum gatilho duplicou.
- [ ] Nenhuma propriedade de layout sendo animada sem motivo.

## Referências desta skill
- `references/scrolltrigger.md` — gatilhos, pin, scrub, snap, horizontal, batch, armadilhas.
- `references/plugins.md` — SplitText, Flip, ScrollSmoother, DrawSVG e os demais, com código.
- `references/frameworks.md` — React/Next (useGSAP, contextSafe), Vue/Nuxt, Svelte/SvelteKit, SSR.
- `references/desempenho.md` — pipeline de renderização, thrashing, medição.

Skills irmãs do kit: `revisao-de-animacao` (decidir se e como animar), `site-com-rolagem` (página inteira guiada pela rolagem), `direcao-de-arte-de-site` (o visual que a animação serve).

---
Autoria: OLI Growth · Licença MIT
