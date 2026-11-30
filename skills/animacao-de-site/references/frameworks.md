# GSAP em React, Vue e Svelte

O problema é sempre o mesmo: o componente monta, cria animações e gatilhos, desmonta, e as animações continuam vivas apontando para nós que não existem mais. A solução também é sempre a mesma: criar tudo dentro de um **contexto** e reverter o contexto no desmonte.

## React e Next.js

```bash
npm i gsap @gsap/react
```

```jsx
"use client"; // Next.js App Router: animação só roda no cliente
import { useRef } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";
gsap.registerPlugin(useGSAP, ScrollTrigger);

export function Hero({ ativo }) {
  const raiz = useRef(null);

  const { contextSafe } = useGSAP(
    () => {
      // seletores aqui só enxergam o que está dentro de `raiz`
      gsap.from(".titulo", { y: 40, autoAlpha: 0, duration: 0.8 });
      gsap.to(".fundo", { yPercent: 20, ease: "none", scrollTrigger: { trigger: raiz.current, scrub: true } });
    },
    { scope: raiz, dependencies: [ativo], revertOnUpdate: true }
  );

  // animação criada por evento precisa entrar no contexto também
  const aoPassar = contextSafe(() => gsap.to(".cta", { scale: 1.04, duration: 0.2 }));

  return (
    <section ref={raiz}>
      <div className="fundo" />
      <h1 className="titulo">[SUA MARCA]</h1>
      <button className="cta" onMouseEnter={aoPassar}>Comece</button>
    </section>
  );
}
```
- `scope` limita os seletores ao componente. Sem ele, `.titulo` pega todos os títulos da página.
- `dependencies` refaz a função quando o valor muda; `revertOnUpdate: true` desfaz a versão anterior antes.
- O `useGSAP` já lida com o duplo montar do StrictMode em desenvolvimento.
- Sem o hook: `useLayoutEffect(() => { const ctx = gsap.context(() => {...}, raiz); return () => ctx.revert(); }, [])`.
- Em Next, nunca acesse `window` no corpo do módulo. Tudo que lê a janela vai dentro do hook.
- Troca de rota com layout persistente: chame `ScrollTrigger.refresh()` depois que a nova página renderizar.

## Vue 3 e Nuxt

```vue
<script setup>
import { ref, onMounted, onUnmounted } from "vue";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);

const raiz = ref(null);
let ctx;

onMounted(() => {
  ctx = gsap.context(() => {
    gsap.from(".item", { y: 20, autoAlpha: 0, stagger: 0.05, scrollTrigger: { trigger: raiz.value, start: "top 80%" } });
  }, raiz.value); // segundo argumento = escopo dos seletores
});

onUnmounted(() => ctx && ctx.revert());
</script>
```
Em Nuxt, `onMounted` só roda no cliente; em arquivos fora de componente, proteja com `if (import.meta.client)`.
Para animações que dependem de dado reativo, use `watch` e chame `ctx.add(() => {...})` para incluir as novas no mesmo contexto.

## Svelte 5 e SvelteKit

```svelte
<script>
  import { onMount } from "svelte";
  import { gsap } from "gsap";
  import { ScrollTrigger } from "gsap/ScrollTrigger";
  gsap.registerPlugin(ScrollTrigger);

  let raiz;
  onMount(() => {
    const ctx = gsap.context(() => {
      gsap.from(".linha", { yPercent: 100, stagger: 0.06, duration: 0.7, ease: "expo.out" });
    }, raiz);
    return () => ctx.revert(); // a função devolvida roda no desmonte
  });
</script>

<section bind:this={raiz}>…</section>
```
Em Svelte 5, um `$effect` que devolve a função de limpeza também serve quando a animação depende de estado.

## HTML puro
Se a página não troca de conteúdo, não há desmonte. Mesmo assim, agrupe tudo num `gsap.context()` ou num `gsap.matchMedia()`: fica fácil desligar para teste e reverter quando o breakpoint muda.

## Sinais de limpeza mal feita
- `ScrollTrigger.getAll().length` aumenta a cada navegação.
- Espaço vazio do tamanho de um pin depois de trocar de página.
- Animação "anda duas vezes" em desenvolvimento.
- Erro de "target not found" no console após desmonte.
