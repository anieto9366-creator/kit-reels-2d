# Reel de ejemplo · «Por qué ChatGPT se inventa datos» · escenario: un noticiero de televisión.
# El robot es el presentador, de pie delante de la mesa, y da noticias inventadas; el personaje es el reportero
# que comprueba con la lupa. Plató azul, pantalla grande detrás. Cópialo como punto de partida para tus reels.
import os, sys
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(T + '/../../../../motor'))
import base2d
OL = '#1b1236'

# ---------- fondo: plató de noticias (mundo de -360 a 1440) ----------
F = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-360 0 1800 1920" width="1800" height="1920"><defs>',
     '<linearGradient id="wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1f4d"/><stop offset="1" stop-color="#16368a"/></linearGradient>',
     '<linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10204a"/><stop offset="1" stop-color="#050b1f"/></linearGradient>',
     '<radialGradient id="sp" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#cfe8ff" stop-opacity=".45"/><stop offset="1" stop-color="#cfe8ff" stop-opacity="0"/></radialGradient></defs>',
     '<rect x="-360" width="1800" height="1920" fill="url(#wl)"/>']
# globo terráqueo de líneas detrás de la pantalla
F += [f'<ellipse cx="540" cy="440" rx="{r}" ry="420" fill="none" stroke="#3b82f6" stroke-opacity=".35" stroke-width="4"/>' for r in (60, 160, 260, 360, 420)]
F += [f'<path d="M120 {y} H960" stroke="#3b82f6" stroke-opacity=".3" stroke-width="4"/>' for y in range(120, 820, 100)]
# paneles laterales con lucecitas
for x in (-300, 1160):
    F += [f'<rect x="{x}" y="160" width="220" height="1000" rx="20" fill="#0a1638" stroke="{OL}" stroke-width="10"/>']
    F += [f'<circle cx="{x + 40 + (k % 4) * 46}" cy="{210 + (k // 4) * 60}" r="11" fill="{["#22d3ee", "#e11d48", "#ffd23f"][k % 3]}" fill-opacity=".85"/>' for k in range(60)]
# focos del techo
for x in (-120, 300, 780, 1200):
    F += [f'<path d="M{x - 40} 0 h80 l-14 60 h-52 z" fill="#1f2937" stroke="{OL}" stroke-width="8"/>', f'<path d="M{x - 26} 60 L{x - 260} 1500 H{x + 260} L{x + 26} 60 Z" fill="url(#sp)"/>']
# suelo brillante
F += ['<rect x="-360" y="1480" width="1800" height="440" fill="url(#fl)"/>', f'<path d="M-360 1480 H1440" stroke="#22d3ee" stroke-width="10"/>']
F += [f'<path d="M{x} 1480 L{(x - 540) * 1.8 + 540} 1920" stroke="#22d3ee" stroke-opacity=".18" stroke-width="5"/>' for x in range(-360, 1441, 120)]
F += ['</svg>']
FONDO = ''.join(F)

# pantalla grande del plató y mesa del noticiero (en el mundo, detrás de los personajes)
DETRAS = ('<div id="scr"><div class="sIn">'
          '<div class="sc" id="sc0"><div class="ult">ÚLTIMA HORA</div><div class="hl"><span class="gato">🐱</span><b>El 90 % de los gatos<br>habla francés</b><span class="gato">🇫🇷</span></div></div>'
          '<div class="sc" id="sc1"><div class="globo">🌐</div><b class="sb">BUSCANDO EN INTERNET…</b></div>'
          '<div class="sc" id="sc2"><b class="sb ok">✓ COMPROBADO</b><div class="fuentes"><i>🔗 fuente 1</i><i>🔗 fuente 2</i><i>🔗 fuente 3</i></div></div>'
          '<div class="sc" id="sc3"><b class="sg">¡SÍGUEME!</b><span id="sFol"><em id="sfA">Seguir</em><em id="sfB">✓ Siguiendo</em></span></div>'
          '</div><div class="tick"><div class="tickIn">NOTICIAS IA · ÚLTIMA HORA · NOTICIAS IA · ÚLTIMA HORA · NOTICIAS IA · ÚLTIMA HORA · NOTICIAS IA · ÚLTIMA HORA ·</div></div></div>'
          '<div id="mesa"><div class="logo">📺 NOTICIAS IA</div></div>')

CSS = r'''
#scr{position:absolute;left:110px;top:170px;width:860px;height:560px;border-radius:16px;background:#071233;border:16px solid #1e293b;box-shadow:0 0 0 8px #1b1236,0 0 90px rgba(34,211,238,.35)}
.sIn{position:absolute;inset:0 0 70px 0;overflow:hidden}
.sc{position:absolute;inset:0;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px}
.ult{padding:10px 34px;background:#e11d48;color:#fff;font-size:50px;font-weight:900;border:6px solid #1b1236;border-radius:12px;letter-spacing:.06em}
.hl{display:flex;align-items:center;gap:20px}.hl b{font-size:54px;line-height:1.1;color:#fff;text-align:center;-webkit-text-stroke:3px #1b1236;paint-order:stroke}
.gato{font-size:110px}
.globo{font-size:220px;line-height:1}
.sb{font-size:52px;font-weight:900;color:#22d3ee;-webkit-text-stroke:3px #1b1236;paint-order:stroke}.sb.ok{color:#4ade80}
.fuentes{display:flex;gap:18px}.fuentes i{font-style:normal;font-size:34px;font-weight:900;padding:8px 18px;border-radius:14px;background:#fff;border:5px solid #1b1236}
#sc3{gap:34px}.sg{font-size:120px;font-weight:900;color:#ffd23f;-webkit-text-stroke:6px #1b1236;paint-order:stroke}
#sFol{position:relative;width:420px;height:110px;border-radius:55px;background:#ff3b5c;border:7px solid #1b1236;font-size:54px;font-weight:900;color:#fff;display:flex;align-items:center;justify-content:center}
#sFol em{position:absolute;font-style:normal}#sfB{opacity:0}
.tick{position:absolute;left:0;right:0;bottom:0;height:70px;background:#ffd23f;border-top:6px solid #1b1236;overflow:hidden}
.tickIn{position:absolute;left:0;top:8px;white-space:nowrap;font-size:40px;font-weight:900;color:#1b1236}
#mesa{position:absolute;left:520px;top:1190px;width:760px;height:300px;border-radius:30px 30px 0 0;background:linear-gradient(#e2e8f0,#94a3b8);border:10px solid #1b1236;box-shadow:inset 0 -40px 0 #64748b}
#mesa .logo{position:absolute;left:50%;top:70px;transform:translateX(-50%);padding:10px 30px;border-radius:16px;background:#1d4ed8;color:#fff;font-size:52px;font-weight:900;border:6px solid #1b1236;white-space:nowrap}
#k1{top:120px}
#stInv{top:820px}
#cafe{position:absolute;left:170px;top:900px;font-size:150px;opacity:0;z-index:29}
.gota{position:absolute;width:26px;height:26px;border-radius:50%;background:#7a3a1d;border:4px solid #1b1236;opacity:0;z-index:29}
.card{position:absolute;border-radius:28px;background:#fff;border:7px solid #1b1236;box-shadow:0 14px 0 #1b1236;opacity:0;z-index:29}
#nube{left:120px;top:230px;width:840px;height:520px;border-radius:200px;background:#f1f5f9;display:flex;flex-wrap:wrap;align-content:center;justify-content:center;gap:18px;padding:40px 70px;box-sizing:border-box}
.pz{padding:10px 24px;border-radius:30px;border:5px solid #1b1236;background:#e9e4ff;font-size:40px;font-weight:900;color:#1b1236;opacity:0}
#falso{position:absolute;left:50%;bottom:-70px;transform:translateX(-50%);padding:12px 34px;border-radius:20px;background:#e11d48;color:#fff;font-size:50px;font-weight:900;border:6px solid #1b1236;opacity:0;white-space:nowrap}
#prom{position:absolute;left:0;right:0;top:170px;display:flex;flex-direction:column;align-items:center;gap:40px;z-index:30}
#prom .tag{position:relative;font-size:70px;opacity:0}
#nums{display:flex;gap:40px}
.num{width:170px;height:170px;border-radius:50%;background:#ffd23f;border:10px solid #1b1236;box-shadow:0 12px 0 #1b1236;display:flex;align-items:center;justify-content:center;font-size:110px;font-weight:900;color:#1b1236;opacity:0}
#busca{left:90px;top:230px;width:900px;height:520px}
.bar2{height:74px;border-bottom:5px solid #1b1236;background:#efeaff;display:flex;align-items:center;padding:0 28px;font-size:32px;font-weight:800;border-radius:22px 22px 0 0}
#sw{position:absolute;left:40px;top:120px;display:flex;align-items:center;gap:24px;font-size:44px;font-weight:900;color:#1b1236}
#swB{position:relative;width:150px;height:80px;border-radius:40px;background:#cbd5e1;border:6px solid #1b1236}
#swK{position:absolute;left:6px;top:6px;width:56px;height:56px;border-radius:50%;background:#fff;border:5px solid #1b1236}
.res{position:absolute;left:40px;right:40px;height:80px;border-radius:16px;border:5px solid #1b1236;background:#f8fafc;display:flex;align-items:center;gap:16px;padding:0 20px;font-size:34px;font-weight:800;color:#1d4ed8;opacity:0}
#r1{top:240px}#r2{top:335px}#r3{top:430px}
#fuente{left:80px;top:220px;width:920px;height:560px;padding:30px 40px;box-sizing:border-box}
#fuente h3{margin:0 0 24px;font-size:50px;font-weight:900;color:#1d4ed8}
.dt{display:flex;align-items:center;gap:20px;margin:0 0 26px;font-size:42px;font-weight:900;color:#1b1236}
.dt span{min-width:190px}
.dt em{font-style:normal;padding:8px 20px;border-radius:16px;background:#dbeafe;border:5px solid #1b1236;color:#1d4ed8;opacity:0;white-space:nowrap}
#comp{left:60px;top:210px;width:960px;height:600px}
.col{position:absolute;top:30px;width:420px;font-size:38px;font-weight:900;color:#1b1236;text-align:center}
#cA{left:30px}#cB{right:30px}
.col h4{margin:0 0 20px;font-size:36px;padding:8px;border-radius:14px;background:#efeaff;border:4px solid #1b1236}
.vl{height:120px;margin:0 0 30px;border-radius:18px;border:5px solid #1b1236;display:flex;align-items:center;justify-content:center;font-size:56px;opacity:0;background:#fff}
.mk{position:absolute;left:50%;transform:translateX(-50%);font-size:110px;opacity:0;z-index:3}
#m1{top:170px}#m2{top:320px}
#lupaA{position:absolute;left:120px;top:380px;width:260px;opacity:0;z-index:32}
#vs{position:absolute;left:0;right:0;top:330px;flex-direction:column;align-items:center;display:flex;gap:40px;z-index:30}
.chip{padding:16px 34px;font-size:60px;border-radius:40px;border:6px solid #1b1236;background:#fff;box-shadow:0 8px 0 #1b1236;font-weight:900;opacity:0}
#cNo{color:#9ca3af;position:relative}#cNo:after{content:"";position:absolute;left:16px;right:16px;top:50%;height:9px;background:#e11d48;border-radius:5px;transform:scaleX(var(--x,0));transform-origin:left}
#stOk{top:1080px}
#ojo{left:50%;top:150px;transform:translateX(-50%) rotate(-3deg);font-size:70px;background:#e11d48;color:#fff}
#frase{left:100px;top:330px;width:880px;height:330px;background:#fffbe6;padding:40px 50px;box-sizing:border-box;transform:rotate(-2deg)}
#frase p{margin:0;font-size:58px;font-weight:900;line-height:1.2;color:#1b1236}
#fTx{display:inline-block;overflow:hidden;white-space:nowrap;vertical-align:bottom;max-width:0}
#stRec{top:1060px}
#tagH{left:50%;top:110px;transform:translateX(-50%) rotate(-2deg);font-size:52px}
#noSe{position:absolute;left:470px;top:700px;width:520px;opacity:0;z-index:30}
#noSe svg{width:100%;height:auto}
#conf{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:28;pointer-events:none}
#conf i{position:absolute;width:22px;height:34px;border-radius:5px;opacity:0}
'''
COL = ['#2563eb', '#16a34a', '#7c5cff', '#e11d48', '#0ea5e9', '#f59e0b', '#14b8a6']
CONF = ''.join(f'<i style="left:{(i * 83) % 1060}px;top:{-60 - (i * 47) % 300}px;background:{COL[i % 7]};transform:rotate({(i * 37) % 180}deg)"></i>' for i in range(36))
GOTAS = ''.join(f'<div class="gota" id="g{i}" style="left:{250 + i * 12}px;top:930px"></div>' for i in range(7))
LUPA = (f'<svg viewBox="0 0 300 380"><rect x="128" y="190" width="44" height="170" rx="20" fill="#a0522d" stroke="{OL}" stroke-width="12"/>'
        f'<circle cx="150" cy="110" r="96" fill="#bdf2ff" fill-opacity=".55" stroke="{OL}" stroke-width="16"/><path d="M105 80 q20 -30 55 -32" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/></svg>')
CARTEL = (f'<svg width="560" height="420" viewBox="0 0 560 420"><rect x="262" y="250" width="36" height="170" fill="#a0522d" stroke="{OL}" stroke-width="10"/>'
          f'<rect x="10" y="10" width="540" height="260" rx="26" fill="#fff" stroke="{OL}" stroke-width="14"/>'
          f'<text x="280" y="175" font-size="120" font-weight="900" fill="#16a34a" text-anchor="middle" font-family="sans-serif">NO LO SÉ</text></svg>')
OVER = f'''
  <div class="bw" id="k1">¿POR QUÉ?</div>
  <div class="cen" id="stInv"><div class="stamp">Se lo inventa</div></div>
  <div id="cafe">☕</div>{GOTAS}
  <div class="card" id="nube"><div class="pz" id="p1">suena bien</div><div class="pz" id="p2">parece cierto</div><div class="pz" id="p3">seguro que sí</div><div class="pz" id="p4">más o menos</div><div class="pz" id="p5">90 %</div><div id="falso">✗ DATO FALSO</div></div>
  <div id="prom"><div class="tag" id="tagP">3 pasos simples</div><div id="nums"><div class="num">1</div><div class="num">2</div><div class="num">3</div></div></div>
  <div class="tag tg" id="tg1">Paso 1 · Que busque en internet</div><div class="tag tg" id="tg2">Paso 2 · El enlace de cada dato</div><div class="tag tg" id="tg3">Paso 3 · Abre y compara</div>
  <div class="card" id="busca"><div class="bar2">ChatGPT · ventas de café en 2026</div>
    <div id="sw"><div id="swB"><div id="swK"></div></div>🌐 Buscar en internet</div>
    <div class="res" id="r1">🔗 informe-oficial.org</div><div class="res" id="r2">🔗 periodico-del-dia.com</div><div class="res" id="r3">🔗 estudio-universidad.edu</div></div>
  <div class="card" id="fuente"><h3>📰 Tus datos</h3>
    <div class="dt" id="d1"><span>Dato 1</span><em>🔗 informe-oficial.org</em></div>
    <div class="dt" id="d2"><span>Dato 2</span><em>🔗 periodico-del-dia.com</em></div>
    <div class="dt" id="d3"><span>Dato 3</span><em>🔗 estudio-universidad.edu</em></div></div>
  <div class="card" id="comp"><div class="col" id="cA"><h4>ChatGPT dice</h4><div class="vl" id="vA1">📈 +40 %</div><div class="vl" id="vA2">📈 +90 %</div></div>
    <div class="col" id="cB"><h4>El enlace dice</h4><div class="vl" id="vB1">📈 +40 %</div><div class="vl" id="vB2">📈 +9 %</div></div>
    <div class="mk" id="m1">✅</div><div class="mk" id="m2">❌</div></div>
  <div id="lupaA">{LUPA}</div>
  <div id="vs"><div class="chip" id="cSi">🔗 Con enlaces ✓</div><div class="chip" id="cNo">🤷 Sin enlaces</div></div>
  <div class="cen" id="stOk"><div class="stamp ok">Comprobado</div></div>
  <div class="tag" id="ojo">¡Pero ojo!</div>
  <div class="card" id="frase"><p>«<span id="fTx">Si no lo sabes,</span><br><span id="fTx2" style="opacity:0">dime que no lo sabes</span>»</p></div>
  <div class="cen" id="stRec"><div class="stamp">Dato sin enlace<br>= no se usa</div></div>
  <div class="tag" id="tagH">¡Sígueme!</div>
  <div id="noSe">{CARTEL}</div>
  <div id="conf">{CONF}</div>
'''

ESC = r'''
/* base: el personaje a la izquierda (reportero), el robot presentador delante de la mesa a la derecha */
adrSet(0,-300,-300,.6);
robSet(0,{x:880,y:1640,s:.32,dir:-1,on:1});
tl.to('.tickIn',{x:-1400,duration:END,ease:'none'},0);

/* ===== A · gancho: la noticia inventada ===== */
cam(0,T.porque,[1.35,540,560],[1.0,540,960],'power2.inOut');
tl.set('#sc0',{opacity:1},0);
pop('#k1',.05,.4);
tl.fromTo('.ult',{scale:0},E({scale:1,duration:.3,ease:'back.out(3)'}),.3);
tl.fromTo('.hl',{opacity:0,y:60},E({opacity:1,y:0,duration:.35,ease:'back.out(2)'}),.6);
tl.to('.gato',{rotation:12,duration:.18,yoyo:true,repeat:7},.9);
pop('#cafe',T.inventa-.25,.5);
document.querySelectorAll('.gota').forEach((e,i)=>{tl.set(e,{opacity:1},T.inventa);tl.to(e,{x:(i-3)*60,y:-120-(i%3)*60,duration:.25,ease:'power2.out'},T.inventa);tl.to(e,{y:250,opacity:0,duration:.45,ease:'power2.in'},T.inventa+.25);});
pop('#stInv',T.inventa+.1,.2);shake(T.inventa+.15,16,6);
off(['#k1','#stInv','#cafe'],T.porque-.2,.15);

/* ===== B · porque: contesta de memoria con lo que suena bien ===== */
cam(T.porque-.2,T.quedate-T.porque,[1.25,860,1300],[1.1,760,1120]);
show('#nube',T.memoria-.3);
['#p1','#p2','#p3','#p4'].forEach((s,i)=>tl.fromTo(s,{opacity:0,scale:.3,rotation:-15},E({opacity:1,scale:1,rotation:0,duration:.3,ease:'back.out(2.4)'}),T.memoria+.1+i*.25));
tl.to(['#p1','#p2','#p3','#p4'],{x:0,y:0,scale:.6,opacity:0,duration:.35,ease:'power2.in'},T.cierto-.5);
tl.fromTo('#p5',{opacity:0,scale:.3},E({opacity:1,scale:2.2,duration:.35,ease:'back.out(2)'}),T.cierto-.2);
pop('#falso',T.cierto+.1,.4);shake(T.cierto+.15,12,5);
off(['#nube'],T.quedate-.2,.15);

/* ===== C · promesa: tres pasos simples ===== */
cam(T.quedate-.2,T.paso1-T.quedate,[1.4,240,1120],[1.3,260,1090]);
pop('#tagP',T.quedate-.05,.5);
document.querySelectorAll('.num').forEach((e,i)=>tl.fromTo(e,{opacity:0,y:-500,rotation:(i-1)*20},E({opacity:1,y:0,rotation:0,duration:.45,ease:'bounce.out'}),T.tres-.1+i*.18));
tl.to('.num',{scale:1.12,duration:.12,yoyo:true,repeat:1,stagger:.08},T.simples);
off(['#prom'],T.paso1-.2,.15);

/* ===== D · paso 1: que busque en internet ===== */
cam(T.paso1-.2,T.paso2-T.paso1,[1.05,600,900],[1.15,620,980]);
adrWalk(T.paso1-.3,1.0,-120,-290,.6);
pop('#tg1',T.paso1);
show('#busca',T.paso1+.5);
tl.to('#swK',{x:70,duration:.2,ease:'back.out(2)'},T.internet-.1);tl.to('#swB',{background:'#22c55e',duration:.2},T.internet-.1);
tl.set('#sc0',{opacity:0},T.internet);tl.set('#sc1',{opacity:1},T.internet);
tl.fromTo('.globo',{rotation:0},{rotation:360,duration:2.4,ease:'none'},T.internet);
['#r1','#r2','#r3'].forEach((s,i)=>tl.fromTo(s,{opacity:0,x:-120},E({opacity:1,x:0,duration:.25,ease:'back.out(2)'}),T.fuentes-.3+i*.18));
flash(T.internet,.25);
off(['#busca','#tg1'],T.paso2-.25,.15);

/* ===== E · paso 2: el enlace de cada dato ===== */
cam(T.paso2-.25,T.paso3-T.paso2,[1.2,700,1100],[1.08,560,1000]);
pop('#tg2',T.paso2);
show('#fuente',T.paso2+.4);
['#d1 em','#d2 em','#d3 em'].forEach((s,i)=>tl.fromTo(s,{opacity:0,scale:.3},E({opacity:1,scale:1,duration:.3,ease:'back.out(3)'}),[T.enlace,T.cada,T.salio][i]));
zoomPunch(T.salio,1.05);
off(['#fuente','#tg2'],T.paso3-.25,.15);

/* ===== F · paso 3: abre y compara con la lupa ===== */
cam(T.paso3-.25,T.listo-T.paso3,[1.1,540,980],[1.2,560,1040]);
adrWalk(T.paso3-.3,.9,60,-290,.62);
pop('#tg3',T.paso3);
show('#comp',T.abre-.2);
['#vA1','#vB1'].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:-40},E({opacity:1,y:0,duration:.25}),T.abre+i*.2));
tl.fromTo('#lupaA',{opacity:0,x:0,y:0},E({opacity:1,duration:.2}),T.abre+.3);
tl.to('#lupaA',{x:520,duration:.7,ease:'power1.inOut'},T.abre+.5);
tl.fromTo('#m1',{opacity:0,scale:3},E({opacity:1,scale:1,duration:.25,ease:'power4.in'}),T.mismo);
['#vA2','#vB2'].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:-40},E({opacity:1,y:0,duration:.25}),T.salva-.3+i*.2));
tl.to('#lupaA',{x:0,y:150,duration:.6,ease:'power1.inOut'},T.salva);tl.to('#lupaA',{x:520,duration:.6,ease:'power1.inOut'},T.salva+.6);
tl.fromTo('#m2',{opacity:0,scale:3},E({opacity:1,scale:1,duration:.25,ease:'power4.in'}),T.eso);shake(T.eso+.1,14,6);
tl.to('#vA2',{rotation:-12,y:60,opacity:.4,duration:.3},T.eso+.15);
off(['#comp','#tg3','#lupaA'],T.listo-.25,.15);

/* ===== G · y listo: datos que puedes defender ===== */
cam(T.listo-.25,T.pero-T.listo,[1.0,540,960],[1.08,540,1000]);
tl.set('#sc1',{opacity:0},T.listo);tl.set('#sc2',{opacity:1},T.listo);
document.querySelectorAll('.fuentes i').forEach((e,i)=>tl.fromTo(e,{scale:0},E({scale:1,duration:.25,ease:'back.out(3)'}),T.listo+.2+i*.12));
pop('#cSi',T.listo+.1,.4);pop('#cNo',T.listo+.4,.4);tl.to('#cNo',{'--x':1,duration:.25},T.defender-.2);
tl.fromTo('#stOk',{opacity:0,scale:2.6},E({opacity:1,scale:1,duration:.28,ease:'power4.in'}),T.defender);flash(T.defender+.05,.25);
document.querySelectorAll('#conf i').forEach((e,i)=>{tl.set(e,{opacity:1},T.defender+i*.02);tl.to(e,{y:2100,rotation:'+=540',duration:2.2,ease:'none'},T.defender+i*.02);tl.set(e,{opacity:0},T.defender+2.3+i*.02);});
off(['#vs','#stOk'],T.pero-.25,.15);

/* ===== H · pero ojo: la frase que le da permiso de no saber ===== */
cam(T.pero-.25,T.recuerda-T.pero,[1.15,700,1000],[1.25,820,1150]);
adrTo(T.pero-.3,.5,-240,-290,.62);
pop('#ojo',T.pero,.4);
show('#frase',T.frase-.3);
tl.to('#fTx',{maxWidth:900,duration:.7,ease:'none'},T.frase+.3);
tl.to('#fTx2',{opacity:1,duration:.3},T.dime);
off(['#ojo'],T.permiso-.3,.15);
tl.to('#frase',{y:-120,scale:.8,duration:.4,ease:'power2.inOut'},T.permiso-.3);
off(['#frase'],T.recuerda-.25,.15);

/* ===== I · recuerda ===== */
cam(T.recuerda-.2,T.sigueme-T.recuerda,[1.05,540,980],[1.15,540,1040]);
adrTo(T.recuerda-.3,.5,-80,-300,.7);
tl.fromTo('#stRec',{opacity:0,scale:2.6},E({opacity:1,scale:1,duration:.28,ease:'power4.in'}),T.sin-.1);shake(T.sin,18,7);flash(T.sin,.3);
off(['#stRec'],T.sigueme-.3,.15);

/* ===== J · sígueme: la pantalla del plató ===== */
tl.set('#sc2',{opacity:0},T.sigueme-.15);
tl.fromTo('#sc3',{opacity:0,scale:.5},E({opacity:1,scale:1,duration:.4,ease:'back.out(2)'}),T.sigueme-.15);
cam(T.sigueme-.2,END-T.sigueme+.2,[1.2,540,640],[1.02,540,900]);
adrTo(T.sigueme-.3,.5,-260,-300,.66);
pop('#tagH',T.sigueme);
tl.to('#sFol',{scale:.88,duration:.08,yoyo:true,repeat:1},T.sigueme+1.15);
tl.to('#sFol',{background:'#e9e4ff',color:'#1b1236',duration:.12},T.sigueme+1.23);
tl.set('#sfA',{opacity:0},T.sigueme+1.23);tl.set('#sfB',{opacity:1},T.sigueme+1.23);
off(['#tagH'],END-.4,.3);
'''

POSES = r'''
/* --- el personaje: reportero --- */
['R','L'].forEach(S=>{osc(S,'u',0,END,1.5,.8);osc(S,'f',0,END,2.5,.8,1);});
/* gancho: escupe el café, cara de susto, manos a la cabeza */
aface(0,0);aface(T.inventa-.2,3);aface(T.porque,-1);
['R','L'].forEach(S=>{key(S,T.inventa-.15,{u:150,f:-150,h:0},.3,'back');hand(S,2,T.inventa-.1);key(S,T.porque-.1,'rest',.3,'io');hand(S,1,T.porque-.1);});
/* porque: señala al robot */
key('R',T.memoria-.2,{u:104,f:4,h:-10},.4,'back');hand('R',2,T.memoria-.15);osc('R','u',T.memoria+.3,T.cierto,4,3);key('R',T.cierto,'rest',.3,'io');hand('R',1,T.cierto);
aface(T.cierto,5);
/* promesa: mira a cámara y levanta la mano */
aface(T.quedate-.1,2);
key('L',T.quedate-.1,{u:150,f:-20,h:0},.35,'back');hand('L',4,T.quedate);osc('L','f',T.tres,T.paso1-.3,8,3);key('L',T.paso1-.3,'rest',.3,'io');hand('L',1,T.paso1-.3);
aface(T.paso1-.2,-1);
/* paso 1: camina y señala la pantalla */
key('R',T.internet-.2,{u:150,f:-20,h:0},.35,'back');hand('R',2,T.internet-.15);key('R',T.paso2-.3,'rest',.3,'io');hand('R',1,T.paso2-.3);
/* paso 2: cuenta con la mano */
key('L',T.enlace-.2,{u:104,f:4,h:-10},.4,'back');hand('L',2,T.enlace-.15);osc('L','u',T.enlace+.3,T.paso3-.4,5,3);key('L',T.paso3-.35,'rest',.3,'io');hand('L',1,T.paso3-.3);
/* paso 3: puño con el ✓ y susto con el ✗ */
key('R',T.mismo-.12,{u:8,f:-70,h:0},.1,'io');key('R',T.mismo-.02,{u:60,f:124,h:-6},.32,'back');hand('R',4,T.mismo);key('R',T.salva,'rest',.3,'io');hand('R',1,T.salva);
aface(T.mismo,2);aface(T.eso,3);aface(T.listo-.1,-1);
/* listo: brazos arriba */
aface(T.defender-.1,2);
['R','L'].forEach(S=>{key(S,T.listo-.05,{u:150,f:-20,h:0},.35,'back');osc(S,'f',T.listo+.3,T.pero-.3,10,3);key(S,T.pero-.3,'rest',.3,'io');});
aface(T.pero-.1,-1);
/* pero ojo: dedo arriba */
key('R',T.pero-.1,{u:66,f:-168,h:-8},.35,'back');osc('R','f',T.pero+.3,T.permiso-.3,6,2.5);key('R',T.permiso-.3,'rest',.3,'io');
/* recuerda: dedo arriba otra vez */
key('L',T.recuerda-.15,{u:66,f:-168,h:-8},.35,'back');osc('L','f',T.sin,T.sigueme-.5,6,2.5);key('L',T.sigueme-.45,'rest',.3,'io');
/* cierre: señala la pantalla y saluda */
key('R',T.sigueme-.1,{u:150,f:-20,h:0},.4,'back');hand('R',2,T.sigueme-.05);osc('R','u',T.sigueme+.3,END-.6,4,3.2);
key('L',T.sigueme+.2,{u:66,f:-168,h:-8},.38,'back');osc('L','f',T.sigueme+.6,END-.4,9,3.1);osc('L','h',T.sigueme+.6,END-.4,14,3.1,1.2);aface(END-1,2);

/* --- robot: presentador muy seguro de sí mismo --- */
rface(0,1);
['rR','rL'].forEach((S,i)=>{key(S,.3,{u:120,f:-40},.3,'back');osc(S,'f',.5,T.inventa,14,3,i);key(S,T.inventa,'rest',.3,'io');});
rprop('iNota',.2,T.inventa);
rface(T.inventa,2);
/* porque: no mira ningún papel, piensa */
rface(T.porque,3);key('rR',T.memoria,{u:150,f:-120},.3,'back');osc('rR','u',T.memoria+.3,T.cierto,6,2);key('rR',T.cierto,'rest',.3,'io');
rface(T.cierto,1);robHop(T.cierto+.1,1,60,.4);
/* promesa: camina hacia el centro */
robWalk(T.quedate,.9,760,1640);rface(T.tres,2);
/* paso 1: le llega internet y salta */
rface(T.internet,2);robHop(T.internet,2,90,.36);
/* paso 2: lee las fuentes en su portátil */
['rR','rL'].forEach((S,i)=>{key(S,T.enlace-.2,{u:28,f:-112},.25,'back');osc(S,'f',T.enlace,T.paso3-.3,12,8,i*Math.PI);key(S,T.paso3-.25,'rest',.25,'io');});
rprop('pLap',T.enlace-.2,T.paso3-.25);rface(T.enlace,3);
/* paso 3: se asusta con el ✗ */
robWalk(T.paso3-.2,.8,960,1640);rface(T.eso,4);robHop(T.eso,1,70,.35);
/* listo: celebra */
rface(T.listo,1);['rR','rL'].forEach((S,i)=>{key(S,T.listo,{u:160,f:12},.25,'back');osc(S,'f',T.listo+.25,T.pero-.3,16,4,i);key(S,T.pero-.3,'rest',.3,'io');});
robHop(T.defender,2,90,.4);
/* pero ojo: aliviado, levanta el cartel «NO LO SÉ» */
robWalk(T.pero,.8,820,1640);rface(T.frase,3);
key('rR',T.permiso-.25,{u:150,f:-30},.25,'back');osc('rR','u',T.permiso,T.recuerda-.3,8,1.2);key('rR',T.recuerda-.25,'rest',.25,'io');
tl.fromTo('#noSe',{opacity:0,y:200,rotation:-10},E({opacity:1,y:0,rotation:4,duration:.4,ease:'back.out(2)'}),T.permiso-.2);tl.to('#noSe',{rotation:-3,duration:.3,yoyo:true,repeat:3},T.permiso+.3);tl.to('#noSe',{opacity:0,duration:.15},T.recuerda-.25);rface(T.permiso,1);robHop(T.inventar,1,60,.4);
/* recuerda y cierre */
rface(T.sin,4);robWalk(T.sigueme-.3,.7,940,1640);rface(T.sigueme+1.2,1);robHop(T.sigueme+1.25,2,100,.38);
'''

KW = [('chatgpt', 'chatgpt', None), ('inventa', 'inventa', None), ('porque', 'porque', None), ('memoria', 'memoria', None),
      ('cierto', 'cierto', None), ('quedate', 'quedate', None), ('tres', 'tres', 'quedate'), ('simples', 'simples', None),
      ('paso1', 'paso', 'simples'), ('internet', 'internet', None), ('fuentes', 'fuentes', None), ('paso2', 'paso', 'fuentes'),
      ('enlace', 'enlace', 'paso2'), ('cada', 'cada', None), ('salio', 'salio', None), ('paso3', 'paso', 'salio'), ('abre', 'abre', None),
      ('mismo', 'mismo', None), ('salva', 'salva', None), ('eso', 'eso', None), ('listo', 'listo', None), ('defender', 'defender', None),
      ('pero', 'pero', 'defender'), ('frase', 'frase', None), ('dime', 'dime', None), ('permiso', 'permiso', None), ('inventar', 'inventar', None),
      ('recuerda', 'recuerda', None), ('sin', 'sin', 'recuerda'), ('sigueme', 'sigueme', None)]

def extra(t):
    t['_wh'] = [t['porque'] - .15, t['quedate'] - .2, t['paso1'] - .2, t['paso2'] - .2, t['paso3'] - .2, t['listo'] - .2, t['pero'] - .2, t['recuerda'] - .2, t['sigueme'] - .2]
    t['_cl'] = [t['inventa'] + .1, t['cierto'] + .1, t['tres'], t['internet'], t['enlace'], t['cada'], t['salio'], t['mismo'], t['eso'], t['defender'], t['dime'], t['sin'], t['sigueme'] + 1.15]

if __name__ == '__main__':
    base2d.construye(T, dict(titulo='Ejemplo · noticiero · 2D', fondo=FONDO, detras=DETRAS, delante='', css=CSS, over=OVER, esc=ESC, poses=POSES))
    base2d.armar(T, KW, extra)
