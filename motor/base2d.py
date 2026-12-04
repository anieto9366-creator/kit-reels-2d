# Motor 2D «dinámico». Regla: que cada video cambie de escenario y de posición del personaje,
# que el robot actúe y que siempre haya movimiento.
# Parte del estándar 2D (plantilla_2d.html: personajes, motor de brazos, subtítulos, ayudantes de cámara) y añade:
#  - el personaje de cuerpo entero dentro de #adrW (posición, tamaño y caminar con ADR.walk), sin la mesa delante.
#  - El robot libre: ROB {x,y,s,dir,walk,hop,lean,on}, caras con rface(t,f), utilería con rprop('iLupa',a,b).
#  - Fondo ancho (1800 px, de -360 a 1440) para paneos y caminatas.
#  - Caras de el personaje forzadas con aface(t,f): 0 normal, 1 boca abierta, 2 risa, 3 sorpresa, 4 ojos cerrados, 5 serio; -1 automático.
#    Caras del robot: 0 normal, 1 feliz, 2 sorpresa, 3 concentrado, 4 enfadado, 5 parpadeo.
# Uso desde el escena.py de cada reel: base2d.construye(T, cfg) y base2d.armar(T, KW, extra).
import os, re, json, shutil, unicodedata, difflib
AQUI = os.path.dirname(os.path.abspath(__file__))
PLANTILLA = AQUI + '/plantilla_2d.html'

def tramo(o, a, b): return o[o.index(a):o.index(b)]

def prepara(T):
    """Copia los personajes, gsap y los sonidos a la carpeta de trabajo del reel (una vez)."""
    if not os.path.exists(f'{T}/reel2d/assets'):
        shutil.copytree(AQUI + '/assets', f'{T}/reel2d/assets')
    if not os.path.exists(f'{T}/reel/assets'):
        shutil.copytree(AQUI + '/sonidos', f'{T}/reel/assets')
    for f in ('ritmo_suave.py', 'mezcla_web.py'):
        if not os.path.exists(f'{T}/{f}'): shutil.copy(f'{AQUI}/{f}', f'{T}/{f}')

CSS_BASE = r'''
/* ===== motor dinámico ===== */
#adrW{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:545px 1855px}
#bg{position:absolute;left:-360px;top:0;width:1800px;height:1920px}
.prop{position:absolute;opacity:0}
.bw{position:absolute;left:0;right:0;text-align:center;font-size:120px;line-height:1;font-weight:900;color:#ffd23f;-webkit-text-stroke:16px #1b1236;paint-order:stroke;text-shadow:0 12px 0 #1b1236;opacity:0;z-index:30;white-space:nowrap}
.cen{position:absolute;left:0;right:0;display:flex;justify-content:center;z-index:31;opacity:0}
.stamp{padding:8px 34px;border:11px solid #e11d48;border-radius:24px;color:#e11d48;font-size:96px;font-weight:900;letter-spacing:.02em;background:rgba(255,255,255,.92);white-space:nowrap;text-transform:uppercase;transform:rotate(-8deg);line-height:1.05;text-align:center}
.stamp.ok{border-color:#16a34a;color:#16a34a}
.tg{left:50%;top:110px;transform:translateX(-50%) rotate(-2deg);font-size:54px}
/* cabezas del personaje: 446x509 px con pelo; la barbilla cae donde caía la original */
#head .hd{left:-37px;top:-74px;width:410px}
'''

JS_MOTOR = r'''
/* ===== movimiento: el personaje de cuerpo entero, robot libre, cámara que nunca para ===== */
const ADR={walk:0,lean:0};
const ROB={x:-300,y:1800,s:.3,dir:1,walk:0,hop:0,lean:0,on:0};
const AF=[],RF=[],RP=[],RPN=[];
/* utilería propia en la mano derecha del robot: robMano('<div id="iBrocha" ...>') y rprop('iBrocha',a,b) */
const robMano=h=>document.getElementById('rpropR').insertAdjacentHTML('beforeend',h);
const aface=(t,f)=>AF.push([t,f]);const rface=(t,f)=>RF.push([t,f]);const rprop=(n,a,b)=>RP.push([n,a,b]);
/* el personaje: colocar (x,y = desplazamiento desde el centro del cuadro con los pies en y=1855; s = tamaño) */
const adrSet=(t,x,y,s)=>tl.set('#adrW',{x,y,scale:s},t);
const adrTo=(t,d,x,y,s,ease='power2.inOut')=>tl.to('#adrW',{x,y,scale:s,duration:d,ease},t);
const adrWalk=(t,d,x,y,s)=>{tl.to('#adrW',{x,y,...(s?{scale:s}:{}),duration:d,ease:'none'},t);tl.to(ADR,{walk:1,duration:.12},t);tl.to(ADR,{walk:0,duration:.15},t+d-.12);};
const adrHide=(t,d=.2)=>tl.to('#adrW',{opacity:0,duration:d},t);const adrShow=(t,d=.2)=>tl.to('#adrW',{opacity:1,duration:d},t);
/* robot */
const robSet=(t,v)=>tl.set(ROB,v,t);
const robTo=(t,d,v,ease='power2.inOut')=>tl.to(ROB,{...v,duration:d,ease},t);
const robIn=(t,v={})=>{tl.set(ROB,{...v,on:0},t);tl.to(ROB,{on:1,duration:.45,ease:'back.out(2)'},t);};
const robOut=(t)=>tl.to(ROB,{on:0,duration:.25,ease:'power2.in'},t);
const robWalk=(t,d,x,y)=>{tl.to(ROB,{x,...(y!==undefined?{y}:{}),duration:d,ease:'none'},t);tl.to(ROB,{walk:1,duration:.1},t);tl.to(ROB,{walk:0,duration:.12},t+d-.1);};
const robHop=(t,n=1,h=80,d=.45)=>{for(let i=0;i<n;i++){tl.to(ROB,{hop:h,duration:d/2,ease:'power2.out'},t+i*d);tl.to(ROB,{hop:0,duration:d/2,ease:'power2.in'},t+i*d+d/2);}};
/* cámara: plano que empieza en a=[s,px,py,r] y se mueve hasta b durante d (nunca quieta) */
const cam=(t,d,a,b,ease='sine.inOut')=>{shot(t,...a);move(t+.01,Math.max(.05,d-.02),...b,ease);};
const pan=(t,d,b,ease='power2.inOut')=>move(t,d,...b,ease);
const zoomPunch=(t,k=1.08)=>{tl.to('#cam',{scale:k,duration:.08,ease:'power2.out'},t);tl.to('#cam',{scale:1,duration:.3,ease:'power2.inOut'},t+.08);};
function drawAdr(t){
  const w=inWord(t);let f=w?(((t-w[0])/.11|0)%2?0:1):0;
  const o=pick(AF,t,-1);if(o>=0)f=(o===1)?f:(o===0&&w?f:o);
  if(o<0&&!w&&(t%3.3)>3.2)f=4;
  vis('#head .hd','h'+f);
  const talk=w?1:0;
  const r=talk*2.5*Math.sin(t*7)+1.5*Math.sin(t*1.3)+ADR.lean;
  $('head').style.transform=`translateY(${talk*3*Math.sin(t*14)}px) rotate(${r}deg)`;
  const wb=ADR.walk;
  $('adr').style.transform=`translateY(${-Math.abs(Math.sin(t*9))*18*wb}px) rotate(${Math.sin(t*9)*2.6*wb}deg) scaleY(${1+.012*Math.sin(t*2.2)})`;
  vis('#handR img','fR'+pick(HANDS.R,t,1));vis('#handL img','fL'+pick(HANDS.L,t,1));
  arms.t=t;arms('R','armR','foreR','handR');arms('L','armL','foreL','handL');
}
function drawRob(t){
  $('rob').style.display=ROB.on>.01?'block':'none';
  const bob=Math.abs(Math.sin(t*11))*26*ROB.walk,sq=ROB.hop>3?-.05:0;
  $('rob').style.transform=`translate(${ROB.x}px,${ROB.y-bob-ROB.hop}px)`;
  $('robIn').style.transform=`rotate(${ROB.lean+2*Math.sin(t*1.7)+Math.sin(t*11)*4*ROB.walk}deg) scale(${ROB.s*ROB.on*ROB.dir*(1+sq)},${ROB.s*ROB.on*(1-sq)})`;
  $('rhead').style.transform=`translateY(${-Math.abs(Math.sin(t*3))*6}px) rotate(${Math.sin(t*1.9)*4}deg) scale(1.45)`;
  let f=pick(RF,t,0);if(f===0&&(t%2.4)>2.25)f=5;vis('#rhead .rh','rh'+f);
  const on=n=>RP.some(([m,a,b])=>m===n&&t>=a&&t<b);
  ['iLupa','iTel','iNota',...RPN].forEach(n=>{const e=$(n);if(e&&n!=='pLap'&&n!=='pPap')e.style.opacity=on(n)?1:0;});
  ['pLap','pPap'].forEach(n=>{const k=on(n)?1:0;$(n).style.opacity=k;$(n).style.transform=`scale(${Math.max(.01,k)})`;});
  vis('#rforeR img','rR'+pick(HANDS.rR,t,1));vis('#rforeL img','rL'+pick(HANDS.rL,t,1));
  arms.t=t;arms('rR','rarmR','rforeR');arms('rL','rarmL','rforeL');
}
'''

JS_FIN = r'''
hand('R',1,0);hand('L',1,0);hand('rR',1,0);hand('rL',1,0);
for(const S in KEYS){KEYS[S].sort((a,b)=>a.t-b.t);HANDS[S].sort((a,b)=>a[0]-b[0]);}
AF.sort((a,b)=>a[0]-b[0]);RF.sort((a,b)=>a[0]-b[0]);
RPN.push(...new Set(RP.map(r=>r[0])));
const DR={t:0};const dibuja=t=>{drawAdr(t);drawRob(t);};
tl.to(DR,{t:END,duration:END,ease:'none',onUpdate:()=>dibuja(DR.t)},0);dibuja(0);
tl.to({},{duration:END},0);
window.__timelines=window.__timelines||{};window.__timelines['reel']=tl;
</script></body></html>
'''

def construye(T, cfg):
    """cfg: titulo, fondo (svg 1800x1920), delante (html en el mundo, delante de el personaje), detras (html en el mundo, detrás de el personaje),
    css, over (html fuera del mundo: rótulos, ventanas), esc (js: cámara y escenas), poses (js: brazos, caras, robot)."""
    prepara(T)
    o = open(PLANTILLA, encoding='utf-8').read()
    open(f'{T}/reel2d/assets/fondo.svg', 'w').write(cfg['fondo'])
    head = o[:o.index('</style>')].replace('<title>Reel radar · 2D</title>', f'<title>{cfg["titulo"]}</title>') + CSS_BASE + cfg.get('css', '') + '</style></head><body>\n'
    mundo = tramo(o, '<div id="root"', '  <div class="tag w" id="tagT">')
    a = '<img class="L" id="bg" src="assets/fondo_cuarto_1080.png">'; assert a in mundo
    mundo = mundo.replace(a, '<img id="bg" src="assets/fondo.svg">' + cfg.get('detras', ''))
    assert mundo.count('<div id="adr">') == 1
    mundo = mundo.replace('<div id="adr">', '<div id="adrW"><div id="adr">')
    i = mundo.index('  <img class="L" id="fg"'); j = mundo.index('<div class="zz" id="z1"')
    mundo = mundo[:i] + '  </div>\n' + cfg.get('delante', '') + '\n  ' + mundo[j:]
    ayud = tramo(o, 'gsap.defaults', 'const W0=')
    subs = tramo(o, '/* ===== subtítulos', '/* ===== motor')
    motor = tramo(o, '/* ===== motor', 'const hopsL=')
    over = cfg.get('over', '') + '\n </div>\n <div id="cap"></div>\n <div id="flash"></div>\n</div>\n<script>\n'
    out = head + mundo + over + ayud + subs + motor + JS_MOTOR + cfg['esc'] + cfg['poses'] + JS_FIN
    open(f'{T}/plantilla.html', 'w', encoding='utf-8').write(out)
    return len(out)

def _n(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())

def armar(T, KW, extra=None, cola=1.4):
    """Empareja whisper_check.json con narracion.txt palabra a palabra, saca los tiempos T de las palabras clave
    KW = [(nombre, palabra, despues_de_nombre|None)], y escribe subs.json y reel2d/index.html."""
    E = T.rsplit('/_trabajo', 1)[0]
    txt = open(E + '/narracion.txt').read().split()
    wh = [p for s in json.load(open(T + '/whisper_check.json'))['segmentos'] for p in s['p']]
    NUM = {'1': 'uno', '2': 'dos', '3': 'tres', '10': 'diez', '5': 'cinco'}
    A = [_n(w) for w in txt]; B = [NUM.get(_n(w[2]), _n(w[2])) for w in wh]
    W = [None] * len(txt)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1): W[i1 + k] = [wh[j1 + k][0], wh[j1 + k][1], txt[i1 + k]]
        elif tag == 'replace':
            a, b = wh[j1][0], wh[j2 - 1][1]; d = (b - a) / (i2 - i1)
            for k in range(i2 - i1): W[i1 + k] = [round(a + k * d, 3), round(a + (k + 1) * d, 3), txt[i1 + k]]
    ok = sum(1 for w in W if w)
    for i in range(len(W)):
        if not W[i]:
            a = W[i - 1][1] if i else 0; j = i
            while j < len(W) and not W[j]: j += 1
            b = W[j][0] if j < len(W) else a + .4; W[i] = [a, round(a + (b - a) / (j - i), 3), txt[i]]
    W = [[round(a, 3), round(b, 3), w] for a, b, w in W]
    END = round(W[-1][1] + cola, 2)
    C, cur = [], []
    for i, (a, b, w) in enumerate(W):
        cur.append(i)
        if len(cur) == 3 or re.search(r'[.,!?…:;»]$', w) or (i + 1 < len(W) and W[i + 1][0] - b > 0.35):
            C.append(cur); cur = []
    if cur: C.append(cur)
    t = {}
    for nombre, pal, despues in KW:
        desde = t[despues] if despues else -1.0
        try: t[nombre] = next(p[0] for p in W if _n(p[2]) == _n(pal) and p[0] > desde)
        except StopIteration: raise SystemExit(f'No encuentro «{pal}» después de {despues}')
    t['end'] = END
    if extra: extra(t)
    json.dump({'W': W, 'C': C, 'T': t, 'END': END}, open(f'{T}/subs.json', 'w'), ensure_ascii=False)
    H = open(f'{T}/plantilla.html', encoding='utf-8').read()
    H = H.replace('{{SUBS}}', json.dumps({'W': W, 'C': C}, ensure_ascii=False)).replace('{{T}}', json.dumps(t)).replace('{{END}}', str(END))
    open(f'{T}/reel2d/index.html', 'w', encoding='utf-8').write(H)
    print('emparejadas', ok, 'de', len(txt), '· END', END, '· grupos', len(C))
    return t
