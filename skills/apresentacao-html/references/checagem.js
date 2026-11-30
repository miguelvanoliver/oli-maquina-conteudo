/* checagem.js — mede no render o texto que estoura, colide ou parte palavra.
 * Uso: com o deck aberto, cole no console (ou inclua com <script>) e chame:
 *   checarDeck()                  -> lista problemas
 *   checarDeck({ controle: true }) -> planta um erro conhecido e confirma que o detector acusa
 * Convenções: palco lógico 1920x1080, slides em .slide, texto de layout em .t, cartões/formas em .caixa,
 * margem em --margem.
 * OLI Growth · licença MIT
 */
function checarDeck(opcoes = {}) {
  const RESPIRO = opcoes.respiro ?? 16;   // px lógicos entre blocos de texto
  const TOL = 1;                           // tolerância de arredondamento
  const deck = document.querySelector('.deck');
  const slides = [...document.querySelectorAll('.slide')];
  const margem = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--margem')) || 120;
  const escala = deck.getBoundingClientRect().width / 1920 || 1;

  // caixa de LINHA de cada linha de texto, em px lógicos relativos ao slide.
  // Range.getClientRects() devolve a área da fonte, que passa da linha quando a entrelinha é < ~1,3
  // e gera falso alarme; por isso a altura é trocada pela entrelinha, centrada (a meia-entrelinha é simétrica).
  function linhas(el, origem) {
    const cs = getComputedStyle(el);
    const lh = cs.lineHeight === 'normal' ? parseFloat(cs.fontSize) * 1.2 : parseFloat(cs.lineHeight);
    const r = document.createRange();
    r.selectNodeContents(el);
    return [...r.getClientRects()]
      .filter(q => q.width > 0 && q.height > 0)
      .map(q => {
        const cy = ((q.top + q.bottom) / 2 - origem.top) / escala;
        return { x0: (q.left - origem.left) / escala, x1: (q.right - origem.left) / escala, y0: cy - lh / 2, y1: cy + lh / 2 };
      });
  }
  const perto = (a, b, d) => a.x0 < b.x1 + d && b.x0 < a.x1 + d && a.y0 < b.y1 + d && b.y0 < a.y1 + d;
  const nome = el => (el.textContent || '').trim().slice(0, 40);

  function larguraPalavra(el, palavra) {
    const cs = getComputedStyle(el);
    const s = document.createElement('span');
    s.textContent = palavra;
    s.style.cssText = `position:absolute;visibility:hidden;white-space:nowrap;font:${cs.font};letter-spacing:${cs.letterSpacing};text-transform:${cs.textTransform}`;
    el.parentNode.appendChild(s);
    const w = s.getBoundingClientRect().width / escala;
    s.remove();
    return w;
  }

  function examinar() {
    const problemas = [];
    slides.forEach((slide, i) => {
      const origem = slide.getBoundingClientRect();
      const textos = [...slide.querySelectorAll('.t')];
      const caixas = textos.map(el => ({ el, l: linhas(el, origem) }));

      caixas.forEach(({ el, l }) => {
        // 1. fora da margem de segurança
        if (l.some(q => q.x0 < margem - TOL || q.y0 < margem - TOL || q.x1 > 1920 - margem + TOL || q.y1 > 1080 - margem + TOL))
          problemas.push({ slide: i + 1, teste: 'fora da margem', texto: nome(el) });
        // 2. sai da caixa (.caixa: cartão, forma, faixa) que o contém
        const caixa = el.parentElement && el.parentElement.closest('.caixa');
        if (caixa) {
          const c = caixa.getBoundingClientRect();
          const cx0 = (c.left - origem.left) / escala, cy0 = (c.top - origem.top) / escala;
          const cx1 = (c.right - origem.left) / escala, cy1 = (c.bottom - origem.top) / escala;
          if (l.some(q => q.x0 < cx0 - TOL || q.y0 < cy0 - TOL || q.x1 > cx1 + TOL || q.y1 > cy1 + TOL))
            problemas.push({ slide: i + 1, teste: 'sai da caixa', texto: nome(el) });
        }
        // 3. palavra que não cabe na largura disponível (vai partir no meio)
        const cs = getComputedStyle(el);
        const util = el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
        const maior = (el.textContent || '').split(/\s+/).filter(Boolean).sort((a, b) => b.length - a.length)[0];
        if (maior && util > 0 && larguraPalavra(el, maior) > util + TOL)
          problemas.push({ slide: i + 1, teste: 'palavra partida', texto: maior });
      });

      // 4. texto x texto com respiro mínimo
      for (let a = 0; a < caixas.length; a++) for (let b = a + 1; b < caixas.length; b++) {
        const A = caixas[a], B = caixas[b];
        if (A.el.contains(B.el) || B.el.contains(A.el)) continue;
        if (A.l.some(qa => B.l.some(qb => perto(qa, qb, RESPIRO))))
          problemas.push({ slide: i + 1, teste: `texto x texto < ${RESPIRO}px`, texto: `${nome(A.el)} | ${nome(B.el)}` });
      }
    });
    return problemas;
  }

  if (opcoes.controle) {
    // erro plantado: texto com palavra enorme, por cima do primeiro texto e saindo da margem
    const alvo = slides[0];
    const primeiro = alvo.querySelector('.t');
    const p = document.createElement('p');
    p.className = 't';
    p.textContent = 'Controle INCONSTITUCIONALISSIMAMENTEINCONSTITUCIONALISSIMAMENTE';
    p.style.cssText = `position:absolute;left:40px;top:${primeiro ? primeiro.offsetTop : 40}px;width:300px;font-size:64px;margin:0`;
    alvo.appendChild(p);
    const achados = examinar().filter(x => x.slide === 1 && /Controle|INCONST/.test(x.texto));
    p.remove();
    const ok = achados.length >= 3;
    console[ok ? 'log' : 'error'](ok
      ? `controle OK: o detector acusou ${achados.length} problemas no erro plantado`
      : 'CONTROLE FALHOU: o detector não acusou o erro plantado; não confie no resultado');
    window.__checagem = { controle: ok, achados };
    return window.__checagem;
  }

  const problemas = examinar();
  if (problemas.length) console.table(problemas); else console.log('checagem: nenhum problema em', slides.length, 'slides');
  window.__checagem = { problemas };
  return window.__checagem;
}
