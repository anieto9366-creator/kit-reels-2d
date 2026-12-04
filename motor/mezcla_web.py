# Voz + whoosh en cada cambio de escena + clic en los momentos de pantalla -> mezcla.wav (la música la pone con_musica.py)
import json,subprocess,os
T=os.path.dirname(os.path.abspath(__file__));P=T.rsplit('/edicion/',1)[0];A=T+'/reel/assets'
t=json.load(open(T+'/subs.json'))['T'];END=json.load(open(T+'/subs.json'))['END']
args=['-i',P+'/edicion/'+os.environ.get('VOZ','voz_2d_suave.wav')];f='';mix='[0:a]';k=1
for tt,src,v in [(x,'whoosh_entrada.wav',.2) for x in t['_wh']]+[(x,'tarjeta.wav',.3) for x in t['_cl']]:
    ms=max(0,int(tt*1000));args+=['-i',f'{A}/{src}'];f+=f'[{k}:a]volume={v},adelay={ms}|{ms}[s{k}];';mix+=f'[s{k}]';k+=1
f+=f'{mix}amix=inputs={k}:normalize=0:duration=longest,apad=whole_dur={END},atrim=0:{END}[m]'
r=subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',f,'-map','[m]','-ar','48000','-ac','2',T+'/mezcla.wav'],capture_output=True,text=True);assert r.returncode==0,r.stderr
print('ok',k-1,'sonidos')
