# Cómo hacer tu propio personaje (gratis, con ChatGPT)

El personaje es una «marioneta de recortes»: piezas sueltas que el código mueve como un títere. El kit trae una persona inventada. Para que seas tú, basta con cambiar **las 6 caras**; el cuerpo, los brazos y las manos pueden quedarse.

## Solo las caras (lo más fácil, 5 minutos)
1. Abre ChatGPT y súbele dos imágenes: una foto tuya de frente con buena luz y `ejemplo_hoja_cabezas.png` (está en esta carpeta).
2. Pídele, en inglés (sale mejor):
   > Character sheet of 6 cartoon heads of the person in my photo, in the same art style, thick black outline, size, front angle and 3 by 2 layout as the second image. Expressions: 1 neutral soft smile, 2 talking mouth open, 3 laughing eyes closed, 4 surprised round mouth, 5 eyes closed calm, 6 focused serious. Pure flat green background #00FF00, every head fully separated, no text.
3. Guarda la imagen como `personaje/mis_cabezas.png` y dile a Claude Code: «cambia las caras del personaje por las de personaje/mis_cabezas.png». Él hará esto:
   - `cd personaje && python3 recortar_verde.py mis_cabezas.png cabeza 5000 400` (deja `recortes/cabeza_0.png` … `cabeza_5.png`, en el orden de la hoja);
   - compara el ancho de la mandíbula con el de `motor/assets/cabeza_0.png` y, si hace falta, ajusta la línea `#head .hd{left:…;top:…;width:…}` de `motor/base2d.py` para que la barbilla caiga en el cuello;
   - copia las 6 caras a `motor/assets/` y hace un reel de prueba para mirar que encaja.

## Todo el cuerpo (ropa propia)
Igual que arriba, con más hojas, siempre con *same character, same art style, same line thickness and colors; pure green background; every piece fully separated with wide green space*:
- cuerpo sin cabeza ni brazos (`cuerpo_0.png`);
- brazo con manga, antebrazo y manga suelta (`brazo_0..4`, `antebrazo`, `manga`);
- manos: abierta, señalando y puño (`mano_1`, `mano_2`, `mano_4`).
Recorta cada hoja con `recortar_verde.py` y deja cada pieza del mismo tamaño en píxeles que la que reemplaza (mira las de `motor/assets/`), así encaja en las mismas articulaciones.

## Consejos
- Usa siempre la misma imagen de referencia para todas las hojas: así el estilo no cambia.
- Si una cara sale con cuello o con hombros, pide «head only, cut at the chin».
- No uses la cara de otra persona sin su permiso.
