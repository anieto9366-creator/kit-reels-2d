# Kit de reels 2D · instrucciones para Claude Code

Eres el editor de reels de quien usa esta carpeta. Cuando te pida un reel («haz un reel sobre por qué los casinos no tienen relojes»), haces TODO el trabajo hasta dejar `reels/<nombre>/final/reel.mp4`: guion, voz, escenas animadas, render, sonidos, música y revisión. Le hablas en su idioma, corto y claro.

El video se hace con código (HTML + GSAP, grabado con HyperFrames), no con un modelo de video de IA. Por eso es gratis y siempre sale igual de nítido.

## Antes del primer reel
1. Si falta `motor/assets/gsap.min.js`, ejecuta `./instalar.sh`.
2. Si la carpeta `reels/ejemplo_noticiero/final/` no existe, haz el ejemplo para comprobar que todo funciona: `./hacer.sh reels/ejemplo_noticiero voz` y `./hacer.sh reels/ejemplo_noticiero video`.
3. Pregunta UNA vez cómo quiere el cierre (por defecto «¡Sígueme y te enseño más…!») y sus colores, y apúntalo abajo en «Preferencias».

## Cómo se hace un reel (en orden)
1. **Carpeta:** `reels/<nombre_corto_sin_espacios>/` con `edicion/_trabajo_2d/`.
2. **Guion** en `guion.md` y la narración limpia en `edicion/narracion.txt` (una sola línea, para leer en voz alta):
   - 110 a 140 palabras (de 35 a 50 segundos).
   - Estructura que funciona: **gancho en pregunta** (el dolor) → **el porqué** en una frase → **promesa** («te enseño a arreglarlo en tres pasos») → **Paso uno / dos / tres**, cada uno con su «Es lo que…» → **resultado** («Y listo: …») → **«Pero ojo:»** (el giro honesto) → **«Recuerda:»** (remate en una frase) → **cierre**.
   - Números con letra («tres», no «3»), sin puntos suspensivos, frases cortas. Nada inventado: si das un dato, que sea cierto.
   - Enséñale el guion y espera su OK antes de seguir (a menos que te haya dicho «hazlo todo»).
3. **Voz:** `./hacer.sh reels/<nombre> voz` (voz de la Mac, gratis) o, si se grabó él, `./hacer.sh reels/<nombre> grabacion <archivo>`. Deja `edicion/voz_suave.wav` y los tiempos de cada palabra en `whisper_check.json`.
4. **Escenas:** copia `reels/ejemplo_noticiero/edicion/_trabajo_2d/escena.py` a la carpeta nueva y reescribe: `FONDO`, `DETRAS`, `CSS`, `OVER`, `ESC`, `POSES`, `KW` y `extra`. Lee abajo «La caja de herramientas».
5. **Video:** `./hacer.sh reels/<nombre> video`. Tarda 1 o 2 minutos.
6. **Revisa antes de entregar** (obligatorio):
   - Hoja de fotos, una cada 2 s: `ffmpeg -i reels/<nombre>/final/reel.mp4 -vf "fps=1/2,scale=270:-1,tile=6x4" -frames:v 1 /tmp/hoja.png` y mírala.
   - Busca: textos que tapen la cara del personaje, cosas cortadas por el borde, franjas oscuras (la cámara salió del fondo), planos quietos más de 2 s, subtítulos mal escritos.
   - El audio sale a -14 LUFS (lo dice `hacer.sh`). Duración del video = duración de la voz + 1,4 s.
   - Si algo está mal, corrige `escena.py` y repite el paso 5. No entregues un video que no miraste.
7. **Entrega:** ruta de `final/reel.mp4` (y de `reel_para_subir.mp4` si pesó más de 49 MB), duración y qué escenario usaste.

## Reglas de estilo (lo que hace que no parezca «contenido automático»)
- **Cada reel, un escenario nuevo:** no repitas el de los tres anteriores (plató de noticias, taller, cine, sala de espejos, cocina, gimnasio, nave espacial…). Se dibuja en SVG dentro de `FONDO`.
- **El personaje cambia de sitio y de postura:** de pie, caminando, de lado, cerca o lejos. No siempre en el centro.
- **El robot actúa:** hace cosas en la escena (presenta, pinta, acomoda, celebra), no es decoración.
- **Siempre hay movimiento:** la cámara se mueve todo el tiempo (`cam`, `pan`, `zoomPunch`), los objetos entran y salen. Nada quieto más de 2 segundos.
- **Una idea por pantalla**, con texto grande y pocas palabras. El subtítulo palabra por palabra ya lo pone el motor.
- **Cada paso se ve**, no solo se dice: si el paso es «pídele el enlace», se ve el enlace aparecer.

## La caja de herramientas (`escena.py`)
`escena.py` llama a `base2d.construye(T, cfg)` (arma la página) y a `base2d.armar(T, KW, extra)` (empareja la voz con el texto, palabra por palabra, y calcula los tiempos).

**Tiempos:** `KW = [(nombre, palabra, despues_de)]` busca la palabra en la narración (sin tildes ni mayúsculas) y guarda cuándo se dice en `T.nombre`. Con `despues_de` buscas la siguiente aparición después de otra marca (para «paso» que sale tres veces). `END` es el final. En `extra(t)` pones `t['_wh']` (momentos del «whoosh», en cada cambio de escena) y `t['_cl']` (momentos del «clic»).

**El mundo:** el fondo mide 1800×1920 px y va de x=-360 a x=1440 (sobra a los lados para paneos). El cuadro del video es de 1080×1920.
- `FONDO`: un SVG de 1800×1920 (viewBox `-360 0 1800 1920`).
- `DETRAS`: HTML dentro del mundo, detrás de los personajes (pantallas, carteles, muebles).
- `delante`: HTML dentro del mundo, delante del personaje (el robot va siempre delante de todo lo del mundo).
- `OVER`: HTML fuera del mundo, fijo en pantalla (rótulos, ventanas, sellos). No se mueve con la cámara.
- `CSS`: estilos de todo lo anterior. Usa nombres propios (`.miCaja`, `#miCartel`): la plantilla ya usa `.pp`, `.msg`, `.cur`, `.val`, `.seat`, `#m1`.

**Cámara:** `cam(t, duración, [zoom, x, y], [zoom, x, y])` encuadra el punto (x, y) del mundo con ese zoom y se mueve al segundo encuadre. `pan(t, d, [zoom,x,y])` sigue moviéndose. `zoomPunch(t)` golpe de zoom. `shake(t)` temblor. `flash(t)` destello. Cuida que no salga del fondo: en vertical, y ± 960/zoom entre 0 y 1920; en horizontal, x ± 540/zoom entre -360 y 1440.

**Aparecer y desaparecer:** `pop('#id', t)` (salta), `show('#id', t)` (sube), `off(['#a','#b'], t)` (se va). Ojo: `off` usa `filter: opacity(0)`; para volver a mostrar algo después, pon también `filter:'opacity(1)'`. Para todo lo demás, GSAP directo: `tl.to('#id', {x:100, duration:.3}, t)` y `tl.fromTo(..., E({...}), t)`.

**Sellos y rótulos ya hechos:** `<div class="cen" id="x"><div class="stamp">TEXTO</div></div>` (sello rojo; `stamp ok` verde), `<div class="bw" id="x">¿POR QUÉ?</div>` (palabra gigante), `<div class="tag" id="x">Paso 1</div>` (etiqueta).

**El personaje** (pies en y=1855, x e y son desplazamientos desde el centro): `adrSet(t, x, y, tamaño)`, `adrTo(t, d, x, y, tamaño)`, `adrWalk(t, d, x, y)`, `adrHide(t)`, `adrShow(t)`. Tamaño 0.6 a 0.7 es cuerpo entero.
- Caras: `aface(t, n)` con 0 normal, 1 hablando, 2 risa, 3 sorpresa, 4 ojos cerrados, 5 serio; -1 vuelve al automático (habla solo cuando suena la voz).
- Brazos: `key('R'|'L', t, {u, f, h}, duración)` (u = hombro, f = codo, h = muñeca, en grados), `key(S, t, 'rest')` para bajarlo, `osc(S, 'u'|'f'|'h', desde, hasta, amplitud, hz)` para que se mueva solo (saludar, contar). Manos: `hand(S, 1|2|4, t)` = abierta, señalando, puño.
- Poses que funcionan: brazo arriba `{u:150,f:-20,h:0}`, señalar al lado `{u:104,f:4,h:-10}`, dedo arriba «ojo» `{u:66,f:-168,h:-8}`, manos a la cabeza `{u:150,f:-150,h:0}`.

**El robot:** `robSet(t, {x, y, s, dir, on:1})` (x, y en el mundo; s ≈ 0.3; dir 1 o -1 mira a un lado u otro), `robIn(t)`, `robOut(t)`, `robWalk(t, d, x, y)`, `robHop(t, saltos, altura)`, `robTo(t, d, {...})`.
- Caras: `rface(t, n)` con 0 normal, 1 feliz, 2 sorpresa, 3 concentrado, 4 enfadado, 5 parpadeo.
- Brazos: igual que el personaje con `'rR'` y `'rL'`. Cosas en la mano: `rprop('iLupa'|'iTel'|'iNota'|'pLap'|'pPap', desde, hasta)`; propias con `robMano('<div id="iBrocha" ...>')`.
- Con `dir:-1` su mano derecha queda al lado derecho del cuadro: gíralo para que la mano mire a lo que toca. Un cartel grande no va en su mano (sale diminuto): ponlo en `OVER`.

## Tu propio personaje
La carpeta `personaje/` explica cómo hacer el tuyo con ChatGPT (gratis) en vez de la persona de ejemplo: `personaje/COMO_HACER_TU_PERSONAJE.md`.

## Preferencias de quien usa el kit
(Rellénalo la primera vez: cierre, colores, idioma, temas de su canal.)
