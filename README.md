# Kit de reels 2D con Claude Code (gratis)

Una carpeta que convierte una frase en un reel animado de 9:16:

> «Haz un reel sobre por qué ChatGPT se inventa datos»

Claude Code escribe el guion, pone la voz, anima cada escena con dos personajes (una persona y un robot), añade subtítulos palabra por palabra, sonidos y música, y te deja el video listo para subir. Se hace con código, no con un generador de video de IA: no gasta créditos y sale nítido.

## Qué necesitas
- Una **Mac**.
- **Claude Code** (va con la suscripción de Claude). Es lo único de pago, y ya lo tienes si usas Claude.
- Unos 2 GB libres (Whisper, el programa que escucha la voz, se descarga la primera vez).

## Empezar (10 minutos)
1. Descarga la carpeta: botón verde **Code → Download ZIP** (y descomprímela), o en la Terminal `git clone https://github.com/anieto9366-creator/kit-reels-2d.git`.
2. Abre la carpeta en la Terminal y ejecuta `zsh instalar.sh`. Instala ffmpeg, uv y Node si faltan (con Homebrew) y descarga GSAP.
3. Escribe `claude` para abrir Claude Code en esta carpeta y dile:
   > Haz el reel de ejemplo para probar que todo funciona.
4. Cuando lo veas en `reels/ejemplo_noticiero/final/reel.mp4`, pide el tuyo:
   > Haz un reel sobre <tu tema>.

## La voz
- **Gratis:** la voz de la Mac (Paulina, en español). Sirve para probar.
- **La tuya (recomendado):** grábate leyendo `edicion/narracion.txt` con el teléfono, pásalo a la Mac y dile a Claude «usa mi grabación <archivo>». Una voz real se nota y retiene más.

## Tu personaje
El kit trae una persona inventada. Para que seas tú, cambia sus 6 caras con ChatGPT (gratis): `personaje/COMO_HACER_TU_PERSONAJE.md`.

## Qué hay dentro
| Carpeta | Qué es |
|---|---|
| `CLAUDE.md` | Las instrucciones que sigue Claude Code: guion, escenas, reglas de estilo, revisión. |
| `hacer.sh` | Hace la voz (`voz` o `grabacion`) y el video (`video`). |
| `motor/` | El motor de animación: plantilla, personajes, sonidos y música libre. |
| `reels/ejemplo_noticiero/` | Un reel completo de ejemplo para copiar. |
| `personaje/` | Cómo hacer tu propio personaje. |

## Licencias y créditos
- Música: Vivaldi, «El invierno», 1.er movimiento, por la USAF Concert Band. Dominio público (Wikimedia Commons).
- Sonidos: hechos con ffmpeg para este kit.
- La persona y el robot: dibujados con IA para este kit. Úsalos en tus videos.
- GSAP (animación) se descarga de cdnjs y se rige por su propia licencia (gsap.com/standard-license). HyperFrames (el grabador) se descarga con `npx` al hacer el primer video.
- Whisper (faster-whisper) escucha la voz en tu Mac; nada sale de tu computadora.
