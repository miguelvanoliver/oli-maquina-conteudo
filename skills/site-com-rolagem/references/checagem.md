# Checagem por capturas

O momento de rolagem é verificado olhando quadros parados em pontos fixos do trajeto, em duas larguras. Script local com Playwright, gratuito.

## Preparar (uma vez)
```bash
cd [PASTA DO PROJETO]
npm i -D playwright
npx playwright install chromium   # baixa o navegador (~150 MB)
```
Marque a seção do momento com um atributo: `<section data-momento>`.

## `capturar-rolagem.mjs`
```js
// uso: node capturar-rolagem.mjs http://localhost:3000 [pasta]
import { chromium } from "playwright";
import { mkdirSync } from "node:fs";

const url = process.argv[2] || "http://localhost:3000";
const saida = process.argv[3] || "capturas-rolagem";
mkdirSync(saida, { recursive: true });

const telas = [
  { nome: "desktop", width: 1440, height: 900, mobile: false },
  { nome: "celular", width: 390, height: 844, mobile: true },
];
const pontos = [0, 0.25, 0.5, 0.75, 1];
const modos = ["normal", "reduzido"];

const navegador = await chromium.launch();
for (const modo of modos) {
  for (const t of telas) {
    const ctx = await navegador.newContext({
      viewport: { width: t.width, height: t.height },
      isMobile: t.mobile, hasTouch: t.mobile, deviceScaleFactor: t.mobile ? 2 : 1,
      reducedMotion: modo === "reduzido" ? "reduce" : "no-preference",
    });
    const p = await ctx.newPage();
    const erros = [];
    p.on("pageerror", (e) => erros.push(e.message));
    p.on("requestfailed", (r) => erros.push("falhou: " + r.url()));

    await p.goto(url, { waitUntil: "networkidle" });
    await p.evaluate(() => document.fonts.ready);

    // início e fim do trajeto do momento, em pixels de rolagem
    const faixa = await p.evaluate(() => {
      const el = document.querySelector("[data-momento]");
      if (!el) return null;
      const st = window.ScrollTrigger?.getAll().find((s) => s.trigger === el || el.contains(s.trigger));
      if (st) return { ini: st.start, fim: st.end };          // usa o trajeto real do gatilho
      const topo = el.getBoundingClientRect().top + scrollY;   // sem ScrollTrigger: a altura da seção
      return { ini: topo, fim: topo + el.offsetHeight - innerHeight };
    });
    if (!faixa) { console.log("sem [data-momento] na página"); process.exit(1); }

    for (const f of pontos) {
      const y = Math.round(faixa.ini + (faixa.fim - faixa.ini) * f);
      // chega rolando em passos, como uma pessoa, para o scrub e os gatilhos acompanharem
      await p.evaluate(async (alvo) => {
        const passos = 12, de = scrollY;
        for (let i = 1; i <= passos; i++) { scrollTo(0, de + ((alvo - de) * i) / passos); await new Promise((r) => requestAnimationFrame(r)); }
      }, y);
      await p.waitForTimeout(700); // deixa o scrub e a carga de quadros assentarem
      await p.screenshot({ path: `${saida}/${modo}-${t.nome}-${String(f * 100).padStart(3, "0")}.png` });
    }
    console.log(`${modo}/${t.nome}: ${erros.length ? erros.join(" | ") : "sem erros"}`);
    await ctx.close();
  }
}
await navegador.close();
```
Para o script achar o ScrollTrigger, exponha-o em desenvolvimento: `window.ScrollTrigger = ScrollTrigger`.

## O que olhar nas 20 capturas
Monte as imagens lado a lado (normal × reduzido, desktop × celular) e passe por esta lista:

| Ponto | Pergunta |
|---|---|
| 0% | O pôster (primeiro quadro) já está lá? O texto de abertura legível? |
| 25% / 50% / 75% | O assunto principal está visível e sem texto em cima dele? Algum quadro em branco? A legenda certa para a etapa? |
| 100% | Tudo que devia chegar chegou? Sem espaço vazio depois do pin? |
| celular | Está usando a versão retrato? Nada cortado na lateral? |
| reduzido | Sem pin, sem parallax, conteúdo no estado final e legível? |

## Controle do instrumento
Antes de confiar em capturas "boas":
1. Comente o `pin: true` do momento e rode de novo. As capturas de 25% a 100% **têm** de mudar (a seção vai embora).
2. Aponte a pasta de quadros para um caminho errado. O script **tem** de listar requisições falhas.
Se nenhuma das duas coisas mudar o resultado, o script não está olhando para o momento certo (confira o `[data-momento]` e o `window.ScrollTrigger`).

## Desempenho, depois das capturas
DevTools > Performance > CPU 4× mais lenta > gravar rolando o momento do início ao fim. Quadros vermelhos frequentes: reduza a resolução da sequência, o número de quadros ou de camadas, nessa ordem.

## O que este método não prova
Fluidez percebida, aquecimento e consumo de bateria num celular real. Diga isso na entrega e peça que alguém role a página num aparelho de entrada.
