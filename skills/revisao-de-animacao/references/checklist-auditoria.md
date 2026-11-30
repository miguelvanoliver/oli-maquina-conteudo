# Checklist de auditoria de movimento

Use numa tela, num fluxo ou num site inteiro. Leia o código e grave a tela; não avalie de memória.

## Passo 1 — Inventário (fonte: código)
Procure no projeto:
Em bash (macOS, Linux, Git Bash), com o caminho entre aspas e sem varrer `node_modules`:
```bash
# CSS
grep -rnE "transition|animation|@keyframes|cubic-bezier|will-change|@starting-style|view-transition" "[PASTA DO PROJETO]" \
  --include=*.{css,scss,html,js,jsx,ts,tsx,vue,svelte} --exclude-dir=node_modules
# JS
grep -rnE "gsap\.|animate\(|motion\.|useSpring|requestAnimationFrame|IntersectionObserver|ScrollTrigger|addEventListener\([\"'](scroll|mousemove|pointermove)" "[PASTA DO PROJETO]" \
  --include=*.{js,jsx,ts,tsx,vue,svelte,html} --exclude-dir=node_modules
```
No PowerShell (o mesmo padrão; `Select-String` usa regex do .NET):
```powershell
Get-ChildItem "[PASTA DO PROJETO]" -Recurse -Include *.css,*.scss,*.html,*.js,*.jsx,*.ts,*.tsx,*.vue,*.svelte |
  Where-Object FullName -notmatch 'node_modules' |
  Select-String -Pattern 'transition|animation|@keyframes|cubic-bezier|will-change|@starting-style|view-transition|gsap\.|animate\(|requestAnimationFrame|IntersectionObserver|ScrollTrigger'
```
Monte a tabela:

| # | Elemento | Gatilho | Propriedades | Duração | Curva | Frequência |
|---|---|---|---|---|---|---|
| 1 | dropdown do usuário | clique | transform, opacity | 300 ms | ease | alta (várias por sessão) |

Frequência: **alta** (várias vezes por sessão), **média** (uma vez por sessão), **baixa** (primeira visita).

## Passo 2 — Propósito
Para cada linha, escreva o propósito em uma frase: explicar mudança, mostrar origem, confirmar ação, indicar espera, guiar o olhar, caráter de marca. Se não sair uma frase honesta, o propósito é "nenhum".

## Passo 3 — Perguntas por item
**Necessidade**
- [ ] Tem propósito?
- [ ] A frequência combina com a duração? (alta frequência → ≤ 200 ms ou nenhuma)
- [ ] A resposta ao clique acontece no primeiro quadro?

**Forma**
- [ ] Curva de entrada desacelera; saída acelera; troca de lugar usa as duas?
- [ ] Duração dentro da faixa do tamanho do elemento?
- [ ] Origem do `transform` faz sentido (vem de quem o abriu)?
- [ ] Escala inicial ≥ 0,9 (nada surge do zero sem motivo)?
- [ ] Saída mais curta que a entrada?
- [ ] Interromper no meio continua do ponto atual?

**Conjunto**
- [ ] Coisas que acontecem juntas têm curvas e tempos coerentes entre si?
- [ ] Há no máximo um foco de movimento por vez na tela?
- [ ] Cascatas terminam em até ~400 ms?

**Custo**
- [ ] Só `transform` e `opacity` (ou justificativa para outra propriedade)?
- [ ] Nada de `blur`/`backdrop-filter` animado em área grande?
- [ ] `will-change` só durante a animação?
- [ ] Loops pausam fora da tela?

**Acesso**
- [ ] Versão para `prefers-reduced-motion` existe e foi testada?
- [ ] Movimento automático longo tem pausa?
- [ ] Nada pisca 3× por segundo ou mais?
- [ ] Foco do teclado visível durante e depois?

## Passo 4 — Veredito
| # | Problema | Veredito | Proposta |
|---|---|---|---|
| 1 | 300 ms com `ease` padrão, cresce do centro, uso frequente | ajustar | 160 ms, `cubic-bezier(0.22,1,0.36,1)`, origem no botão, saída 110 ms só opacidade |
| 2 | logo gira a cada carregamento de rota | cortar | — |

Ordene por impacto: primeiro os cortes, depois o que a pessoa vê com mais frequência, depois o resto.

## Passo 5 — Prova
- Grave antes e depois (gravação de tela ou capturas em sequência).
- Rode o painel Performance com CPU 4× mais lenta nas animações que ficaram.
- Teste com movimento reduzido ligado.
- Registre o que foi medido e o que não foi (ex.: "não testado em celular real").
