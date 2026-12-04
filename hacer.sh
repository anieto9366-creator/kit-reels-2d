#!/bin/zsh
# Kit de reels 2D · hace la voz y el video de un reel.
# Uso (desde la carpeta del kit):
#   ./hacer.sh reels/<nombre> voz               voz gratis de la Mac (lee edicion/narracion.txt) y tiempos de cada palabra
#   ./hacer.sh reels/<nombre> grabacion <audio>  usa TU voz grabada (m4a, mp3, wav…) en vez de la de la Mac
#   ./hacer.sh reels/<nombre> video             escena.py, render, sonidos y música -> reels/<nombre>/final/reel.mp4
# Opciones: VOZ_MAC="Paulina" (otra voz de la Mac: say -v '?'), RAPIDEZ=175 (palabras por minuto),
#           MUSICA=<ruta mp3> (otra música; sin música: MUSICA=no)
set -e
K="$(cd "$(dirname "$0")" && pwd)"; MO="$K/motor"
[[ -n "$1" && -n "$2" ]] || { sed -n 2,8p "$0"; exit 1; }
R="$(cd "$1" && pwd)"; E="$R/edicion"; T="$E/_trabajo_2d"
mkdir -p "$T" "$R/final"
[[ -f "$MO/assets/gsap.min.js" ]] || { echo "Falta instalar: ejecuta ./instalar.sh"; exit 1; }

tiempos() {  # $1 = wav de la voz (en edicion/): Whisper palabra a palabra y voz con pausas cortas -> voz_suave.wav
  echo "· Escuchando la voz con Whisper (la primera vez descarga el modelo, unos minutos)…"
  (cd "$MO" && uv run -q --python 3.11 --with faster-whisper python transcribir.py "$E/$1" large-v3-turbo "" > "$T/whisper_raw.json" 2>/dev/null)
  [[ -f "$T/ritmo_suave.py" ]] || cp "$MO/ritmo_suave.py" "$T/"
  (cd "$T" && WHISPER=whisper_raw.json python3 ritmo_suave.py "$1" voz_suave.wav && cp whisper_suave.json whisper_check.json)
  echo "· Voz lista: $E/voz_suave.wav"
}

case "$2" in
  voz)
    [[ -f "$E/narracion.txt" ]] || { echo "Falta $E/narracion.txt"; exit 1; }
    (cd "$E" && say -v "${VOZ_MAC:-Paulina}" -r "${RAPIDEZ:-175}" -o voz.aiff -f narracion.txt && ffmpeg -nostdin -v error -y -i voz.aiff -ar 48000 -ac 1 voz.wav && rm voz.aiff)
    tiempos voz.wav ;;
  grabacion)
    [[ -f "$3" ]] || { echo "Uso: ./hacer.sh reels/<nombre> grabacion <tu_audio>"; exit 1; }
    ffmpeg -nostdin -v error -y -i "$3" -ar 48000 -ac 1 "$E/voz.wav"
    tiempos voz.wav ;;
  video)
    [[ -f "$T/whisper_check.json" ]] || { echo "Primero la voz: ./hacer.sh $1 voz"; exit 1; }
    echo "· Armando las escenas…"
    (cd "$T" && python3 escena.py)
    echo "· Grabando el video (1 o 2 minutos)…"
    (cd "$T/reel2d" && rm -rf snaps && npx -y hyperframes@0.7.109 render . -o ../pieza.mp4 -f 30 -q high --quiet >/dev/null 2>&1)
    echo "· Mezclando voz y sonidos…"
    (cd "$T" && VOZ=voz_suave.wav python3 mezcla_web.py)
    S="$T/_puente"; rm -rf "$S"; mkdir -p "$S/edicion/_trabajo"
    cp "$T/pieza.mp4" "$S/edicion/_trabajo/video_sin_audio.mp4"; cp "$T/mezcla.wav" "$S/edicion/_trabajo/mezcla.wav"
    F="$R/final/reel.mp4"; MU="${MUSICA:-$MO/musica/fondo_libre_vivaldi_invierno.mp3}"
    if [[ "$MU" == no ]]; then
      ffmpeg -nostdin -v error -y -i "$T/pieza.mp4" -i "$T/mezcla.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=11 -shortest -movflags +faststart "$F"
    else
      python3 "$MO/con_musica.py" "$S" "$MU" "$F" -27 >/dev/null
    fi
    rm -rf "$S"
    echo "· Comprobando…"
    ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration,size -of compact "$F"
    ffmpeg -nostdin -nostats -i "$F" -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep "I:" || true
    if (( $(stat -f%z "$F") > 49000000 )); then  # Instagram y TikTok en la web: mejor menos de 50 MB
      echo "· Haciendo copia liviana para subir…"
      ffmpeg -nostdin -v error -y -i "$F" -c:v libx264 -preset slow -b:v 7000k -maxrate 10000k -bufsize 14000k -pix_fmt yuv420p -c:a copy -movflags +faststart "$R/final/reel_para_subir.mp4"
    fi
    echo "· Listo: $F" ;;
  *) sed -n 2,8p "$0"; exit 1 ;;
esac
