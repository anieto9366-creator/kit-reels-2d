# Pone una música de fondo bajo la mezcla de voz (mezcla.wav), con ducking: baja sola cuando hablas.
# Uso: python3 con_musica.py <carpeta pieza> <musica.mp3> <salida.mp4>
import json,subprocess,sys
P,M,OUT=sys.argv[1:4];NIVEL=sys.argv[4] if len(sys.argv)>4 else "-30";R=P+'/edicion/_trabajo'
run=lambda c:subprocess.run(c,capture_output=True,text=True)
dur=float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',R+'/video_sin_audio.mp4']).stdout)
f=(f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{dur},loudnorm=I={NIVEL}:TP=-6:LRA=11,afade=t=in:d=0.6,afade=t=out:st={dur-1.5}:d=1.5[mu];"
   f"[0:a]asplit=2[v][sc];[mu][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];"
   f"[v][md]amix=inputs=2:normalize=0:duration=first[m]")
tmp=R+'/mezcla_musica.wav'
r=run(['ffmpeg','-v','error','-y','-i',R+'/mezcla.wav','-i',M,'-filter_complex',f,'-map','[m]','-ar','48000','-ac','2',tmp]);assert r.returncode==0,r.stderr
r=run(['ffmpeg','-hide_banner','-i',tmp,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'])
d=json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}')+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true"
r=run(['ffmpeg','-v','error','-y','-i',R+'/video_sin_audio.mp4','-i',tmp,'-filter_complex',f'[1:a]{ln},aresample=48000[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT]);assert r.returncode==0,r.stderr
print(OUT)
