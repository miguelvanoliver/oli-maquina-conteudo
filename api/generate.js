/**
 * Máquina de Conteúdo — geração
 * A chave de IA fica AQUI (variável de ambiente do servidor), nunca no navegador.
 * Variáveis: GEMINI_API_KEY (grátis) OU ANTHROPIC_API_KEY  ·  OLI_MODELO (opcional)  ·  OLI_MOCK=1 (teste sem gastar API)
 */

const FORMATOS = {
  legenda: {
    nome: 'Legenda de post',
    regras: 'Uma legenda de 60 a 120 palavras. Primeira linha é o gancho (sem hashtag). Um parágrafo por ideia. Fecha com a chamada para ação.'
  },
  carrossel: {
    nome: 'Carrossel',
    regras: 'De 6 a 8 slides. Formate como "SLIDE 1:", "SLIDE 2:"… Slide 1 é o gancho (máx. 8 palavras). Um argumento por slide, no máximo 25 palavras cada. Último slide é a chamada para ação.'
  },
  'roteiro-reels': {
    nome: 'Roteiro de Reels',
    regras: 'Roteiro falado de 30 a 45 segundos. Marque [GANCHO 0-3s], [DESENVOLVIMENTO], [FECHAMENTO]. Escreva como fala, não como texto de ler. Frases curtas.'
  },
  linkedin: {
    nome: 'Post de LinkedIn',
    regras: 'De 120 a 200 palavras. Abre com uma afirmação concreta, não com pergunta genérica. Sem hashtag no meio. Fecha com uma pergunta real ou a chamada para ação.'
  }
};

function montarPrompt(cfg, formato, briefing, extra) {
  const f = FORMATOS[formato] || FORMATOS.legenda;
  const evitar = (cfg.tom && cfg.tom.evitar || []).join('; ');
  const pilares = (cfg.pilares || []).filter(Boolean).join(' · ');
  const exemplos = (cfg.exemplos || []).slice(0, 3);

  let p = `Você escreve conteúdo para a marca "${cfg.marca}" (${cfg.segmento || 'negócio'}).

PÚBLICO: ${cfg.publico || 'clientes da marca'}
VOZ: ${(cfg.tom && cfg.tom.voz) || 'direto e claro'}, em ${(cfg.tom && cfg.tom.pessoa) || 'primeira pessoa'}.
EVITAR: ${evitar || 'clichê e promessa exagerada'}.
${pilares ? 'TEMAS DA MARCA: ' + pilares + '.\n' : ''}
FORMATO PEDIDO — ${f.nome}: ${f.regras}

REGRAS DE ESCRITA (obrigatórias):
- Escreva em português do Brasil, natural, como uma pessoa escreve.
- Nada de "além disso", "crucial", "aprimorar", "robusto", "no cenário atual".
- Especificidade acima de generalidade. Nunca invente número, data ou caso.
- Ritmo variado: frases curtas alternadas com uma mais longa.
- Não use hashtag a menos que o briefing peça.
- Entregue SOMENTE o conteúdo final, sem introdução nem explicação.`;

  if (exemplos.length) {
    p += `\n\nEXEMPLOS DO TOM DA MARCA (imite o jeito, não copie o conteúdo):\n`;
    exemplos.forEach((e, i) => { p += `--- exemplo ${i + 1} ---\n${e}\n`; });
  }
  p += `\n\nBRIEFING DO POST:\n${briefing}`;
  if (extra) p += `\n\nAJUSTE PEDIDO:\n${extra}`;
  if (cfg.cta_padrao) p += `\n\nCHAMADA PARA AÇÃO PADRÃO (adapte, não cole literal): ${cfg.cta_padrao}`;
  return p;
}

module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).json({ erro: 'Use POST' });

  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {});
    const { cfg, formato, briefing, extra } = body;

    if (!briefing || !String(briefing).trim())
      return res.status(400).json({ erro: 'Descreva sobre o que é o post.' });
    if (!cfg || !cfg.marca)
      return res.status(400).json({ erro: 'Configuração da marca não encontrada.' });

    const prompt = montarPrompt(cfg, formato, briefing, extra);

    // modo teste: valida todo o fluxo sem gastar API
    if (process.env.OLI_MOCK === '1') {
      return res.status(200).json({
        texto: '[MODO TESTE — nenhuma API foi chamada]\n\nFormato: ' +
          ((FORMATOS[formato] || FORMATOS.legenda).nome) +
          '\nMarca: ' + cfg.marca +
          '\nTamanho do prompt: ' + prompt.length + ' caracteres.',
        mock: true, promptChars: prompt.length
      });
    }

    // ---- provedor: Gemini (nível gratuito, sem cartão) ou Anthropic ----
    const gem = process.env.GEMINI_API_KEY;
    const ant = process.env.ANTHROPIC_API_KEY;

    if (!gem && !ant) return res.status(500).json({
      erro: 'Falta a chave de IA. Adicione GEMINI_API_KEY (gratuita) ou ANTHROPIC_API_KEY nas variáveis de ambiente do projeto na Vercel.'
    });

    let texto = '', uso = null;

    if (gem) {
      const modelo = process.env.OLI_MODELO || 'gemini-2.0-flash';
      const r = await fetch(
        'https://generativelanguage.googleapis.com/v1beta/models/' + modelo + ':generateContent?key=' + gem,
        {
          method: 'POST',
          headers: { 'content-type': 'application/json' },
          body: JSON.stringify({
            contents: [{ parts: [{ text: prompt }] }],
            generationConfig: { maxOutputTokens: 1500, temperature: 0.85 }
          })
        }
      );
      if (!r.ok) {
        const t = await r.text();
        return res.status(502).json({ erro: 'A IA recusou a chamada (' + r.status + ').', detalhe: t.slice(0, 300) });
      }
      const data = await r.json();
      const cand = (data.candidates || [])[0];
      texto = (((cand || {}).content || {}).parts || []).map(x => x.text || '').join('').trim();
      uso = data.usageMetadata || null;
      if (!texto) return res.status(502).json({ erro: 'A IA devolveu vazio. Tente reescrever o briefing.' });

    } else {
      const r = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: {
          'content-type': 'application/json',
          'x-api-key': ant,
          'anthropic-version': '2023-06-01'
        },
        body: JSON.stringify({
          model: process.env.OLI_MODELO || cfg.modelo || 'claude-sonnet-5',
          max_tokens: 1500,
          messages: [{ role: 'user', content: prompt }]
        })
      });
      if (!r.ok) {
        const t = await r.text();
        return res.status(502).json({ erro: 'A IA recusou a chamada (' + r.status + ').', detalhe: t.slice(0, 300) });
      }
      const data = await r.json();
      texto = (data.content || []).map(c => c.text || '').join('').trim();
      uso = data.usage || null;
    }

    return res.status(200).json({ texto, uso });

  } catch (err) {
    return res.status(500).json({ erro: 'Falha na geração.', detalhe: String(err).slice(0, 200) });
  }
};
