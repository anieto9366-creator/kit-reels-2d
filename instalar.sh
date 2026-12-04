#!/bin/zsh
# Kit de reels 2D · instala lo que hace falta (una sola vez). Solo Mac.
# Instala con Homebrew: ffmpeg, uv (Python) y Node; Python trae numpy, pillow y opencv; descarga GSAP (animación).
set -e
K="$(cd "$(dirname "$0")" && pwd)"
[[ "$(uname)" == Darwin ]] || { echo "Este kit está hecho para Mac (usa la voz de la Mac)."; exit 1; }
FALTA=(); for p in ffmpeg uv npx; do command -v $p >/dev/null || FALTA+=(${p/npx/node}); done
if (( ${#FALTA} )); then
  command -v brew >/dev/null || { echo "Faltan: ${FALTA[*]}. Instala Homebrew (https://brew.sh) y vuelve a ejecutar ./instalar.sh"; exit 1; }
  brew install ${FALTA[@]}
fi
python3 -m pip install --user -q numpy pillow opencv-python-headless 2>/dev/null || pip3 install --user -q numpy pillow opencv-python-headless
G="$K/motor/assets/gsap.min.js"
[[ -f "$G" ]] || curl -fsSL https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js -o "$G"
chmod +x "$K/hacer.sh"
echo "Listo. Prueba el ejemplo:"
echo "  ./hacer.sh reels/ejemplo_noticiero voz"
echo "  ./hacer.sh reels/ejemplo_noticiero video"
