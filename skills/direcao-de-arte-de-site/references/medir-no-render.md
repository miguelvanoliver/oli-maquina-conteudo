# Medir no render

Script local com Playwright que abre a página em desktop e celular, salva capturas e mede problemas que o olho deixa passar. Gratuito.

## Preparar (uma vez)
```bash
cd [PASTA DO PROJETO]
npm i -D playwright
npx playwright install chromium   # baixa o navegador (~150 MB)
```

## `medir.mjs`
```js
// uso: node medir.mjs http://localhost:3000 [pasta-de-saida]
import { chromium } from "playwright";
import { mkdirSync, writeFileSync } from "node:fs";

const url = process.argv[2] || "http://localhost:3000";
const saida = process.argv[3] || "capturas";
mkdirSync(saida, { recursive: true });

const telas = [
  { nome: "desktop", width: 1440, height: 900, celular: false },
  { nome: "celular", width: 390, height: 844, celular: true },
];

// roda dentro da página: devolve uma lista de problemas
function auditar(celular) {
  const prob = [];
  const visivel = (el) => {
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return s.display !== "none" && s.visibility !== "hidden" && +s.opacity > 0 && r.width > 0 && r.height > 0;
  };
  const nome = (el) => el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") +
    (el.classList[0] ? "." + el.classList[0] : "") + ` "${(el.textContent || "").trim().slice(0, 30)}"`;

  // 1. rolagem horizontal
  const sobra = document.documentElement.scrollWidth - window.innerWidth;
  if (sobra > 1) prob.push({ tipo: "rolagem-horizontal", detalhe: `${sobra}px além da tela` });

  // 2. blocos de texto: caixa da LINHA (Range), não do elemento
  const textos = [...document.querySelectorAll("h1,h2,h3,h4,p,li,a,button,span,figcaption,blockquote,label")]
    .filter((el) => visivel(el) && [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()));
  const caixas = textos.map((el) => {
    const range = document.createRange();
    range.selectNodeContents(el);
    return { el, r: range.getBoundingClientRect() };
  });

  for (const { el, r } of caixas) {
    const s = getComputedStyle(el);
    // 3. texto vazando do próprio contêiner
    if (el.scrollWidth > el.clientWidth + 1 && s.overflowX === "visible")
      prob.push({ tipo: "texto-vaza", detalhe: nome(el) });
    // 4. linha longa demais (só parágrafos)
    if (el.tagName === "P") {
      const cpl = r.width / (parseFloat(s.fontSize) * 0.5); // aproximação: média de 0,5 em por caractere
      if (cpl > 85) prob.push({ tipo: "linha-longa", detalhe: `${nome(el)} ~${Math.round(cpl)} caracteres` });
    }
    // 5. fonte pequena no celular
    if (celular && ["P", "LI"].includes(el.tagName) && parseFloat(s.fontSize) < 16)
      prob.push({ tipo: "fonte-pequena", detalhe: `${nome(el)} ${s.fontSize}` });
  }

  // 6. texto sobre texto (pares de caixas de linha que se cruzam)
  for (let i = 0; i < caixas.length; i++) {
    for (let j = i + 1; j < caixas.length; j++) {
      const a = caixas[i], b = caixas[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const x = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
      const y = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (x > 4 && y > 4) prob.push({ tipo: "texto-sobre-texto", detalhe: `${nome(a.el)} × ${nome(b.el)}` });
    }
  }

  // 7. alvo de toque pequeno no celular
  if (celular) {
    for (const el of document.querySelectorAll("a,button,input,select,[role=button]")) {
      if (!visivel(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 44 || r.height < 44) prob.push({ tipo: "toque-pequeno", detalhe: `${nome(el)} ${Math.round(r.width)}×${Math.round(r.height)}` });
    }
  }

  // 8. imagem distorcida
  for (const img of document.images) {
    if (!visivel(img) || !img.naturalWidth) continue;
    const r = img.getBoundingClientRect();
    const fit = getComputedStyle(img).objectFit;
    const dif = Math.abs(r.width / r.height - img.naturalWidth / img.naturalHeight);
    if (fit === "fill" && dif > 0.02) prob.push({ tipo: "imagem-distorcida", detalhe: img.currentSrc.split("/").pop() });
  }

  // 9. fontes que não carregaram
  for (const f of document.fonts) if (f.status === "error") prob.push({ tipo: "fonte-falhou", detalhe: f.family });

  return prob;
}

const navegador = await chromium.launch();
const relatorio = {};
for (const t of telas) {
  const pagina = await navegador.newPage({ viewport: { width: t.width, height: t.height }, isMobile: t.celular, hasTouch: t.celular });
  await pagina.goto(url, { waitUntil: "networkidle" });
  await pagina.evaluate(() => document.fonts.ready);
  // rola até o fim para acordar imagens preguiçosas e animações de entrada, depois volta
  await pagina.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += innerHeight / 2) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 120)); }
    scrollTo(0, 0);
  });
  await pagina.waitForTimeout(800);
  await pagina.screenshot({ path: `${saida}/${t.nome}.png`, fullPage: true });
  relatorio[t.nome] = await pagina.evaluate(auditar, t.celular);
  await pagina.close();
}
await navegador.close();

writeFileSync(`${saida}/relatorio.json`, JSON.stringify(relatorio, null, 2));
for (const [tela, lista] of Object.entries(relatorio)) {
  console.log(`\n${tela}: ${lista.length} problema(s)`);
  for (const p of lista) console.log(`  - ${p.tipo}: ${p.detalhe}`);
}
```

## Como ler o resultado
| Tipo | Correção típica |
|---|---|
| `rolagem-horizontal` | elemento com largura fixa ou `100vw` + margem; procure o mais largo com `[...document.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > innerWidth)` |
| `texto-vaza` | `white-space: nowrap`, palavra longa sem quebra (`overflow-wrap: anywhere`), largura fixa |
| `texto-sobre-texto` | posicionamento absoluto, margem negativa, título display que cresceu com `clamp()` |
| `linha-longa` | limite com `max-width: 65ch` no parágrafo |
| `fonte-pequena` | token de corpo abaixo de 16 px no celular |
| `toque-pequeno` | aumentar `padding` (não o texto) |
| `imagem-distorcida` | `object-fit: cover` + `aspect-ratio` |
| `fonte-falhou` | caminho do arquivo, `font-display`, licença/servidor |

## Controle (faça antes de confiar)
1. Coloque temporariamente um título com `style="white-space:nowrap;font-size:20vw"`.
2. Rode o script. Ele **tem** de acusar `rolagem-horizontal` e `texto-vaza`.
3. Remova o defeito. Só então leia "0 problemas" como verdade.

## Limites do script
- A conta de caracteres por linha é aproximada; use como alerta.
- Ele não julga beleza, hierarquia nem tom. Isso fica para quem olha as capturas.
- Elementos que aparecem só com animação podem estar com `opacity: 0` na hora da medição; o script rola a página antes para acordá-los, mas confira as capturas.
