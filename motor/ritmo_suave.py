# Voz natural: deja la voz a su velocidad normal y solo acorta las pausas largas.
# A diferencia de ritmo_voz.py: NO cambia la velocidad frase por frase y NO recorta silencios dentro de las frases.
# Solo acorta las pausas largas ENTRE frases (máx. PAUSA s) con fundidos cruzados, y deja respirar el final de cada palabra.
# Uso: WHISPER=whisper_raw.json python3 ritmo_suave.py voz_2d.wav voz_2d_suave.wav   (rutas relativas a edicion/)
import json, subprocess, numpy as np, sys, os
T = os.path.dirname(os.path.abspath(__file__)); E = T.rsplit('/_trabajo', 1)[0]
IN = E + '/' + sys.argv[1]; OUT = E + '/' + sys.argv[2]
SR = 48000; PAUSA = .32; COLA = .14; XF = int(.03 * SR)
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', IN, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
segs = json.load(open(T + '/' + os.environ.get('WHISPER', 'whisper_raw.json')))['segmentos']
# trozos: desde el inicio de cada frase hasta su final + cola
piezas = []
for k, s in enumerate(segs):
    a = max(0, s['p'][0][0] - .06); b = s['p'][-1][1] + COLA
    if k + 1 < len(segs): b = min(b, segs[k + 1]['p'][0][0] - .06)  # nunca se repite audio entre trozos
    piezas.append((a, b, s))
out = np.zeros(int(.12 * SR), np.float32); NEW = []
for k, (a, b, s) in enumerate(piezas):
    y = x[int(a * SR):int(b * SR)].copy()
    hueco = (a - piezas[k - 1][1]) if k else 0
    pausa = min(PAUSA, max(0, hueco))
    if k: out = np.concatenate([out, np.zeros(int(pausa * SR), np.float32)])
    y[:XF] *= np.linspace(0, 1, XF); y[-XF:] *= np.linspace(1, 0, XF)
    off = len(out) / SR - a
    NEW.append({'p': [[round(p0 + off, 3), round(p1 + off, 3), w] for p0, p1, w in s['p']]})
    out = np.concatenate([out, y])
out = np.concatenate([out, np.zeros(int(.45 * SR), np.float32)])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), OUT], input=out.tobytes())
json.dump({'segmentos': NEW}, open(T + '/whisper_suave.json', 'w'), ensure_ascii=False)
print('duración', round(len(out) / SR, 2), '→', os.path.basename(OUT))
