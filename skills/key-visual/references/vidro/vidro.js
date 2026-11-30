/* vidro.js v0.1 — vidro fosco com refração em WebGL2 (licença MIT). Motor ÚNICO: quem usa COPIA este arquivo com a versão;
   mudança = nova versão aqui. WebGL2, sem dependências, determinístico (o quadro depende só do estado passado).
   Técnica (padrão estudado, código próprio): refração com índice diferente por canal de cor (franja cromática na borda),
   perfil de bisel pela distância à borda (SDF de retângulo arredondado), fosco por amostragem em disco, luz de contorno
   com ângulo único, brilho de Fresnel na borda e sombra suave fora da forma.
   Limite: o "fundo" precisa ser uma imagem, vídeo ou canvas conhecido (WebGL não lê o DOM atrás de si).

   Uso:
     const v = criarVidro(canvas, { fundo: imgOuVideoOuCanvas });
     v.desenhar({ formas: [{x, y, w, h, r, ior:[1.10,1.12,1.14], fosco: 14, espessura: 34, tinta:[.5,.67,1,.08]}], luz: -55 });
   Coordenadas em pixels do canvas (origem no topo-esquerdo). r = raio do canto (w/2 = pílula ou círculo). */
(function (root) {
  const MAX = 8;
  const VS = `#version 300 es
  in vec2 p; out vec2 uv; void main(){ uv = p*.5+.5; gl_Position = vec4(p,0.,1.); }`;
  const FS = `#version 300 es
  precision highp float;
  in vec2 uv; out vec4 cor;
  uniform sampler2D uFundo; uniform vec2 uRes; uniform vec2 uFundoTam; uniform int uN; uniform float uLuz;
  uniform vec4 uRet[${MAX}];   // x, y, w, h  (px, topo-esquerdo)
  uniform vec4 uPar[${MAX}];   // r (canto), espessura, fosco, força da refração
  uniform vec3 uIor[${MAX}];   // ior R, G, B
  uniform vec4 uTinta[${MAX}]; // rgb + quantidade
  uniform vec4 uBorda[${MAX}]; // rgb da luz de contorno + intensidade

  // fundo em "cover" (como CSS background-size: cover), em coordenadas de pixel do canvas
  vec2 tc(vec2 px){
    float s = max(uRes.x/uFundoTam.x, uRes.y/uFundoTam.y);
    vec2 tam = uFundoTam*s; vec2 off = (uRes - tam)*.5;
    vec2 t = (px - off)/tam; t = clamp(t, vec2(.001), vec2(.999));
    return vec2(t.x, 1.-t.y);
  }
  vec3 fundo(vec2 px){ return textureLod(uFundo, tc(px), 0.).rgb; }
  // escala px do canvas → texel do fundo (para escolher o nível de mipmap do desfoque)
  float escalaTex(){ return min(uFundoTam.x/uRes.x, uFundoTam.y/uRes.y); }
  float sdBox(vec2 p, vec2 b, float r){ vec2 q = abs(p)-b+r; return length(max(q,0.)) + min(max(q.x,q.y),0.) - r; }
  float sd(int i, vec2 px){ vec4 R = uRet[i]; vec2 c = R.xy + R.zw*.5; return sdBox(px-c, R.zw*.5, min(uPar[i].x, min(R.z,R.w)*.5)); }
  vec2 normal(int i, vec2 px){ float e = 1.5; return normalize(vec2(sd(i,px+vec2(e,0))-sd(i,px-vec2(e,0)), sd(i,px+vec2(0,e))-sd(i,px-vec2(0,e))) + 1e-5); }

  // fosco: disco de 16 amostras lidas num nível de mipmap já desfocado (suave, sem chuvisco sobre pontos esparsos)
  vec3 fosco(vec2 px, float raio){
    if (raio < .5) return fundo(px);
    float lod = max(0., log2(raio*escalaTex()/2.));
    vec3 a = vec3(0.); float ga = 2.39996323;
    for (int k=0;k<16;k++){ float rr = sqrt((float(k)+.5)/16.)*raio; float th = float(k)*ga; a += textureLod(uFundo, tc(px + rr*vec2(cos(th),sin(th))), lod).rgb; }
    return a/16.;
  }

  void main(){
    vec2 px = vec2(uv.x, 1.-uv.y)*uRes;
    vec3 base = fundo(px);
    // sombra de todas as formas (fora delas)
    float somb = 0.;
    for (int i=0;i<${MAX};i++){ if(i>=uN) break; float d = sd(i, px - vec2(0., 18.)); somb = max(somb, .45*exp(-max(d,0.)/38.)*step(0.,d)); }
    base *= 1. - somb;
    vec3 res = base;
    for (int i=0;i<${MAX};i++){
      if(i>=uN) break;
      float d = sd(i, px);
      if (d > 1.) continue;
      float esp = uPar[i].y, forca = uPar[i].w;
      float prof = clamp(-d/esp, 0., 1.);             // 0 na borda → 1 no miolo
      float bisel = 1. - sqrt(1. - pow(1.-prof, 2.)); // perfil arredondado: inclinação forte na borda
      vec2 n = normal(i, px);
      // refração por canal: deslocamento proporcional à inclinação e a (ior-1)
      vec3 ior = uIor[i];
      vec2 dR = -n * bisel * forca * (ior.r-1.)*100.;
      vec2 dG = -n * bisel * forca * (ior.g-1.)*100.;
      vec2 dB = -n * bisel * forca * (ior.b-1.)*100.;
      float fr = uPar[i].z;
      vec3 vid = vec3(fosco(px+dR, fr).r, fosco(px+dG, fr).g, fosco(px+dB, fr).b);
      // tinta do vidro (escurece/azula de leve) e realce de Fresnel na borda
      vec4 tn = uTinta[i];
      vid = mix(vid, tn.rgb, tn.a);
      float fres = pow(1.-prof, 3.);
      vid += fres*.10;
      // luz de contorno: faixa de ~2 px na borda, acesa onde a normal encara a luz
      vec2 L = vec2(cos(radians(uLuz)), sin(radians(uLuz)));
      float faixa = smoothstep(2.6, 0., abs(d+1.2));
      float acesa = .35 + .65*max(dot(n, L), 0.);
      vid += uBorda[i].rgb * uBorda[i].a * faixa * acesa;
      // borda oposta: brilho mais fraco (luz que atravessa)
      vid += uBorda[i].rgb * uBorda[i].a * .35 * faixa * max(dot(n, -L), 0.);
      float dentro = smoothstep(1., -1., d);         // antialias
      res = mix(res, vid, dentro);
    }
    cor = vec4(res, 1.);
  }`;

  function sh(gl, t, s) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o);
    if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error('vidro.js: ' + gl.getShaderInfoLog(o)); return o; }

  function criarVidro(canvas, op) {
    op = op || {};
    const gl = canvas.getContext('webgl2', { antialias: false, premultipliedAlpha: false, preserveDrawingBuffer: true });
    if (!gl) { return { ok: false, motivo: 'sem WebGL2: usar o fallback CSS (backdrop-filter)', desenhar() {} }; }
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl, gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl, gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error('vidro.js: ' + gl.getProgramInfoLog(pr));
    gl.useProgram(pr);
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
    const U = n => gl.getUniformLocation(pr, n);
    const tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    let fundo = op.fundo;
    const PADRAO = { r: 40, espessura: 34, fosco: 14, forca: 1.6, ior: [1.10, 1.12, 1.14], tinta: [0.03, 0.07, 0.20, 0.28], borda: [0.80, 0.90, 1.0, 0.55] };
    function desenhar(estado) {
      estado = estado || {};
      if (estado.fundo) fundo = estado.fundo;
      const W = canvas.width, H = canvas.height; gl.viewport(0, 0, W, H);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, fundo);   // vídeo: reenvia o quadro atual
      gl.generateMipmap(gl.TEXTURE_2D);
      const fw = fundo.videoWidth || fundo.naturalWidth || fundo.width, fh = fundo.videoHeight || fundo.naturalHeight || fundo.height;
      gl.uniform1i(U('uFundo'), 0); gl.uniform2f(U('uRes'), W, H); gl.uniform2f(U('uFundoTam'), fw, fh);
      gl.uniform1f(U('uLuz'), estado.luz === undefined ? -55 : estado.luz);
      const F = (estado.formas || []).slice(0, MAX); gl.uniform1i(U('uN'), F.length);
      const ret = [], par = [], ior = [], tin = [], bor = [];
      F.forEach(f => { const g = Object.assign({}, PADRAO, f);
        ret.push(g.x, g.y, g.w, g.h); par.push(g.r, g.espessura, g.fosco, g.forca); ior.push(...g.ior); tin.push(...g.tinta); bor.push(...g.borda); });
      while (ret.length < MAX * 4) { ret.push(0, 0, 0, 0); par.push(0, 1, 0, 0); ior.push(1, 1, 1); tin.push(0, 0, 0, 0); bor.push(0, 0, 0, 0); }
      gl.uniform4fv(U('uRet'), ret); gl.uniform4fv(U('uPar'), par); gl.uniform3fv(U('uIor'), ior); gl.uniform4fv(U('uTinta'), tin); gl.uniform4fv(U('uBorda'), bor);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    return { ok: true, versao: '0.1', desenhar };
  }
  root.criarVidro = criarVidro;
})(typeof window !== 'undefined' ? window : globalThis);
