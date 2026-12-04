# Transcribe un audio o video con Whisper local (faster-whisper). Lo llama hacer.sh:
#   uv run -q --python 3.11 --with faster-whisper python transcribir.py <archivo> <modelo> [carpeta de modelos]
# Imprime una línea JSON: {"idioma": "es", "segmentos": [{"i": 0.0, "f": 2.1, "t": "texto"}]}
# Usa el chip gráfico de la Mac (3 veces más rápido: 48 s de video en 6 s en vez de 18 s); si no se puede, el procesador.
# Las frases se cortan donde uno termina una oración o hace una pausa, no a mitad de idea.
import json
import sys

from faster_whisper import WhisperModel

archivo, modelo = sys.argv[1], sys.argv[2]
raiz = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else None


def carga(chip, solo_local):
    return WhisperModel(modelo, device="mps" if chip else "cpu", compute_type="float16" if chip else "int8", download_root=raiz, local_files_only=solo_local)


def abre():
    for chip in (True, False):
        for solo_local in (True, False):
            try:
                return carga(chip, solo_local)
            except Exception:
                pass
    raise SystemExit("No se pudo cargar Whisper")


def frases(segs, pausa=0.6, largo=12.0):
    sal, cur = [], []

    def cierra():
        if cur:
            t = "".join(w.word for w in cur).strip()
            if t:
                sal.append({"i": round(cur[0].start, 2), "f": round(cur[-1].end, 2), "t": t, "p": [[round(w.start, 2), round(w.end, 2), w.word.strip()] for w in cur]})
            cur.clear()

    for s in segs:
        for w in (s.words or []):
            if cur and (w.start - cur[-1].end >= pausa or (cur[-1].end - cur[0].start >= largo and cur[-1].word.strip()[-1:] in ",;:")):
                cierra()
            cur.append(w)
            if w.word.strip()[-1:] in ".?!…":
                cierra()
    cierra()
    return sal


m = abre()
segs, info = m.transcribe(archivo, vad_filter=True, word_timestamps=True)
segs = list(segs)
salida = frases(segs) or [{"i": round(s.start, 2), "f": round(s.end, 2), "t": s.text.strip()} for s in segs]
print(json.dumps({"idioma": info.language, "segmentos": salida}, ensure_ascii=False))
