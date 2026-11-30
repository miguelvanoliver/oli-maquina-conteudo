/* nuvem.js v0.1 — foto + profundidade → nuvem de pontos de luz em WebGL2. Licença MIT.
   Fonte única: a pasta references/ da skill nuvem-de-pontos. Quem usa COPIA com esta linha (e a versão), não edita.
   Contrato: mapas de profundidade assados offline, leitura em fatias ≤10 ms, window.__nuvemPausa = true pausa,
   prefers-reduced-motion = quadro parado, celular com menos pontos e DPR ≤ 1,5. Sem WebGL2 → null (mostrar a foto estática).
   API: n = criarNuvem(canvas, op); await n.carregar([{foto, prof}]); n.irPara(i); n.atualizar({...}); n.parar() */
(function(){
  var VS = '#version 300 es\nprecision highp float;precision highp sampler2D;' +
  'uniform sampler2D uA,uB;uniform int uTW;uniform uint uMask,uPa,uPb;uniform mat4 uVP;' +
  'uniform float uT,uP,uAmp,uDer,uTam,uGanho,uLuzF;uniform vec3 uLuz;out float vB;' +
  'float h(float n){return fract(sin(n)*43758.5453);}' +
  'void main(){uint i=uint(gl_VertexID);uint ia=(i*uPa+40503u)&uMask,ib=(i*uPb+19349u)&uMask;' +
  'vec4 A=texelFetch(uA,ivec2(int(ia)%uTW,int(ia)/uTW),0),B=texelFetch(uB,ivec2(int(ib)%uTW,int(ib)/uTW),0);' +
  'float f=float(i),r1=h(f*.013),r2=h(f*.031+1.7),r3=h(f*.071+3.1);' +
  'float e=clamp(uP*1.6-r1*.6,0.,1.);e=e*e*e*(e*(e*6.-15.)+10.);' +            // quíntica, com atraso por ponto
  'vec3 p=mix(A.xyz,B.xyz,e)+(vec3(r2,r3,r1)-.5)*sin(3.14159*e)*uAmp;float L=mix(A.w,B.w,e);' +
  'float c=fract(uT/5.6),br=c<.42?sin(c/.42*1.5708):cos((c-.42)/.58*1.5708);' +   // respiração assimétrica
  'p.xy*=1.+.011*br;p.z*=1.+.1*br;' +
  'p+=.0035*vec3(sin(p.y*7.+uT*.9+r1*6.),sin(p.z*7.+uT*.8+r2*6.),sin(p.x*7.+uT*.7+r3*6.));' +
  'float lado=p.x*.8+p.y*.6-(.45-.3*uDer)+.03*sin(p.y*9.+uT*.3);' +             // areia indo embora num lado
  'if(lado>0.&&uDer>0.){float v=fract(uT/(3.5+5.5*r2)+r3);p+=vec3(.9,.35,.2)*uDer*.9*v*v;L*=1.-v;}' +
  'vec4 cl=uVP*vec4(p,1.);gl_Position=cl;float perto=clamp(p.z/.35+.5,0.,1.);' +
  'vec3 d=p-uLuz;float luz=uLuzF/(1.+12.8*dot(d,d));' +
  'gl_PointSize=clamp(uTam*mix(.6,1.5,r2)/cl.w*(1.+.5*luz),1.,uTam*2.);' +
  'vB=L*mix(.55,1.15,perto)*uGanho*(1.+luz);}';
  var FS = '#version 300 es\nprecision mediump float;in float vB;uniform vec3 uR0,uR1,uR2,uR3;out vec4 o;' +
  'void main(){float a=smoothstep(1.,.3,length(gl_PointCoord*2.-1.));float b=clamp(vB,0.,1.);' +
  'vec3 c=b<.33?mix(uR0,uR1,b/.33):b<.66?mix(uR1,uR2,(b-.33)/.33):mix(uR2,uR3,(b-.66)/.34);o=vec4(c*a*min(vB,1.5),a);}';

  function hex(h){ var n = parseInt(h.slice(1), 16); return [(n>>16&255)/255, (n>>8&255)/255, (n&255)/255]; }
  function d2xy(n, d){ var x = 0, y = 0, t = d; for(var s = 1; s < n; s *= 2){ var rx = 1 & (t >> 1), ry = 1 & (t ^ rx);
    if(ry === 0){ if(rx === 1){ x = s - 1 - x; y = s - 1 - y; } var k = x; x = y; y = k; } x += s*rx; y += s*ry; t >>= 2; } return [x, y]; }
  function pausa(){ return new Promise(function(r){ setTimeout(r, 0); }); }

  window.criarNuvem = function(cv, op){
    var gl = cv.getContext('webgl2', {antialias:false, alpha:true, premultipliedAlpha:true});
    if(!gl){ return null; }
    op = Object.assign({rampa:['#1B2A4A','#4A6FA5','#9DB4D6','#F2F4F8'], deriva:.6, luz:0, luzPos:[.15,.1,.2], troca:1.9, amp:.12}, op || {});
    var menos = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var cel = Math.max(innerWidth, screen.width) < 820, BITS = op.bits || (cel ? 16 : 18), N = 1 << BITS;
    var TW = 1 << Math.ceil(BITS/2), TH = N/TW, G = cel ? 256 : 512;
    var dpr, W, H, raf = 0, vivo = true, visivel = true, t0 = performance.now(), ini = 0, texs = [], ia = 0, ib = 0;

    function sh(tipo, src){ var s = gl.createShader(tipo); gl.shaderSource(s, src); gl.compileShader(s);
      if(!gl.getShaderParameter(s, gl.COMPILE_STATUS)){ throw new Error(gl.getShaderInfoLog(s)); } return s; }
    var pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS));
    gl.linkProgram(pr); if(!gl.getProgramParameter(pr, gl.LINK_STATUS)){ throw new Error(gl.getProgramInfoLog(pr)); }
    gl.useProgram(pr); var U = {};
    ['uA','uB','uTW','uMask','uPa','uPb','uVP','uT','uP','uAmp','uDer','uTam','uGanho','uLuzF','uLuz','uR0','uR1','uR2','uR3'].forEach(function(k){ U[k] = gl.getUniformLocation(pr, k); });
    var vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    gl.uniform1i(U.uA, 0); gl.uniform1i(U.uB, 1); gl.uniform1i(U.uTW, TW); gl.uniform1ui(U.uMask, N - 1);
    op.rampa.forEach(function(c, k){ gl.uniform3fv(U['uR' + k], hex(c)); });
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_COLOR); gl.disable(gl.DEPTH_TEST);

    function tamanho(){
      dpr = Math.min(cel ? 1.5 : 2, devicePixelRatio || 1); W = cv.clientWidth || innerWidth; H = cv.clientHeight || innerHeight;
      cv.width = W*dpr|0; cv.height = H*dpr|0; gl.viewport(0, 0, cv.width, cv.height);
      var tn = Math.tan(17*Math.PI/180), D = .5/tn/.82, asp = cv.width/cv.height, n = .1, fz = 10;
      var P = [1/(tn*asp),0,0,0, 0,1/tn,0,0, 0,0,(fz+n)/(n-fz),-1, 0,0,2*fz*n/(n-fz),0];
      P[14] += P[10]*-D; P[15] += P[11]*-D;                                   // câmera recuada D no eixo z
      gl.uniformMatrix4fv(U.uVP, false, P);
      var tam = Math.min(3.6*dpr, Math.max(1.3*dpr, cv.height/(D*tn)*Math.sqrt(.6/N)*1.9));
      var areaImg = Math.pow(cv.height*.82, 2)*.6;                               // os pontos se concentram na imagem, não na tela toda
      var E = N*Math.PI*Math.pow(tam*.5, 2)/areaImg;                             // sobreposição média por pixel da imagem
      gl.uniform1f(U.uTam, tam*D); gl.uniform1f(U.uGanho, Math.max(.08, Math.min(1, .62/(E + .12))));
    }
    addEventListener('resize', tamanho); tamanho();
    var io = 'IntersectionObserver' in window ? new IntersectionObserver(function(es){ visivel = es[0].isIntersecting; if(visivel){ laco(); } }) : null;
    if(io){ io.observe(cv); }

    async function amostrar(foto, prof){                                     // foto (+prof) → textura de pontos
      var c = document.createElement('canvas'); c.width = c.height = G; var g = c.getContext('2d', {willReadFrequently:true});
      var asp = (foto.naturalWidth || foto.width)/(foto.naturalHeight || foto.height), sw = asp >= 1 ? G : G*asp, shh = asp >= 1 ? G/asp : G;
      g.drawImage(foto, (G - sw)/2, (G - shh)/2, sw, shh); var px = g.getImageData(0, 0, G, G).data, L = new Float32Array(G*G), Z = new Float32Array(G*G);
      for(var k = 0; k < G*G; k++){ L[k] = (.2126*px[k*4] + .7152*px[k*4+1] + .0722*px[k*4+2])/255*px[k*4+3]/255; }
      if(prof){ g.clearRect(0, 0, G, G); g.drawImage(prof, (G - sw)/2, (G - shh)/2, sw, shh); var pz = g.getImageData(0, 0, G, G).data; for(k = 0; k < G*G; k++){ Z[k] = pz[k*4]/255; } }
      else { g.filter = 'blur(' + (G/64) + 'px)'; g.drawImage(c, 0, 0); var pb = g.getImageData(0, 0, G, G).data; for(k = 0; k < G*G; k++){ Z[k] = pb[k*4]/255; } }  // reserva: brilho desfocado
      var Wt = new Float32Array(G*G), tot = 0;
      for(var y = 1; y < G - 1; y++){ for(var x = 1; x < G - 1; x++){ var i = y*G + x, b = L[i];
        var borda = Math.min(1, 3.5*Math.hypot(L[i+1] - L[i-1], L[i+G] - L[i-G]));
        var w = (.03 + .85*Math.pow(b, 1.2) + .5*borda*(.25 + b))*(.4 + .6*Z[i]); w *= b > .02 ? 1 : .05; Wt[i] = w; tot += w; } }
      var buf = new Float32Array(N*4), q = tot/N, ac = 0, n = 0, d = 0, M = G*G, tz = performance.now();
      while(d < M && n < N){
        var xy = d2xy(G, d), j = xy[1]*G + xy[0]; ac += Wt[j];
        while(ac >= q && n < N){ ac -= q; var o = n*4;
          buf[o] = (xy[0] + Math.random())/G - .5; buf[o+1] = .5 - (xy[1] + Math.random())/G; buf[o+2] = (Z[j] - .5)*.35; buf[o+3] = L[j]; n++; }
        d++; if((d & 4095) === 0 && performance.now() - tz > 10){ await pausa(); tz = performance.now(); }
      }
      for(; n < N; n++){ buf.copyWithin(n*4, (Math.random()*Math.max(1, n)|0)*4, (Math.random()*Math.max(1, n)|0)*4 + 4); }
      var tx = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tx);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, TW, TH, 0, gl.RGBA, gl.FLOAT, buf); return tx;
    }

    function perm(k){ return ((Math.imul(k + 1, 1597334677) ^ 2654435761) >>> 0) & (N - 1) | 1; }   // ímpar → bijeção mod 2^n
    function desenha(){
      var t = menos ? 2.4 : (performance.now() - t0)/1000, pr0 = Math.min(1, (t - ini)/op.troca);
      if(pr0 >= 1 && ia !== ib){ ia = ib; }
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, texs[ia]); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, texs[ib]);
      gl.uniform1ui(U.uPa, perm(ia)); gl.uniform1ui(U.uPb, perm(ib));   // 1 ordem fixa por imagem: sem salto no fim do voo
      gl.uniform1f(U.uT, t); gl.uniform1f(U.uP, ia === ib ? 1 : pr0); gl.uniform1f(U.uAmp, op.amp); gl.uniform1f(U.uDer, menos ? 0 : op.deriva);
      gl.uniform1f(U.uLuzF, op.luz); gl.uniform3fv(U.uLuz, op.luzPos);
      gl.drawArrays(gl.POINTS, 0, N);
    }
    function laco(){
      if(!vivo || raf || !texs.length){ return; }
      raf = requestAnimationFrame(function(){ raf = 0;
        if(window.__nuvemPausa || document.hidden || !visivel){ return setTimeout(laco, 250); }
        var a = performance.now(); desenha(); window.__nuvem = {n:N, ms:performance.now() - a};
        if(!menos){ laco(); } });
    }

    return {
      carregar: async function(lista){ for(var k = 0; k < lista.length; k++){ texs.push(await amostrar(lista[k].foto, lista[k].prof)); } ia = ib = 0; laco(); },
      irPara: function(i){ if(!texs[i] || i === ib){ return; } ia = ib; ib = i; ini = (performance.now() - t0)/1000; laco(); if(menos){ ia = ib; desenha(); } },
      atualizar: function(o){ Object.assign(op, o || {}); if(menos){ desenha(); } },
      parar: function(){ vivo = false; cancelAnimationFrame(raf); removeEventListener('resize', tamanho); if(io){ io.disconnect(); }
        texs.forEach(function(t){ gl.deleteTexture(t); }); gl.deleteProgram(pr); gl.deleteVertexArray(vao);
        var x = gl.getExtension('WEBGL_lose_context'); if(x){ x.loseContext(); } }
    };
  };
})();
