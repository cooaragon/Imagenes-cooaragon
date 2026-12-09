# Cómo hacer un reel animado de @cooaragon (con voz, subtítulos y música original)

Archivos de ejemplo (reel de la presbicia, 22 dic): `ejemplo_presbicia_anim.html` (animación SVG con JS) y `ejemplo_render.py` (renderizado).

## Formato
- 1080x1920, 25 fps, 5 escenas de 4-6 s (total 22-30 s). Fondo azul #1F4E9E, acentos amarillos #FFD23F, texto blanco, círculos translúcidos.
- Zona segura Reels: evita los últimos ~300 px de abajo y ~150 px a la derecha.
- Audio: la voz ya está generada y subida por Alex en la carpeta del día como `voz.mp3` (no la generes tú). Texto exacto en `guiones_finales.md`. Música de fondo ORIGINAL sintetizada con `ejemplo_audio.py` (volumen 0,16 bajo la voz). Nunca música comercial.

## Guion
- Una frase corta por escena (máx. ~12 palabras), en español, tono cercano. Esa frase es el SUBTÍTULO de la escena: se muestra con la función `caption(...)` del ejemplo, en un recuadro legible y dentro de la zona segura.
- Los subtítulos aparecen en TODOS los reels. Datos de salud verificados con búsqueda web.

## Presentador: avatar de Alex (regla fija)
- Siempre que el reel muestre a una persona explicando, usa EXCLUSIVAMENTE el avatar `herramientas-reel/avatar-presentador.png` (dibujo de un óptico-optometrista con bata blanca, gafas y barba; PNG con fondo transparente). No dibujes ni inventes otro personaje: ya no se usa `person()` ni un muñeco distinto cada día.
- Inclúyelo en el HTML como `<img>` (cópialo junto a `anim.html`) y colócalo en la zona segura, sin tapar los subtítulos. Si una escena no necesita persona (capturas, datos, texto), no hace falta mostrarlo.
- Con voz: simula el habla con un ligero movimiento (rebote vertical/escala suave) guiado por `CFG.mouth` (apertura 0-1 cada 40 ms, calculada por `ejemplo_audio.py` en `cfg.json`); no deformes ni redibujes la cara.

## Pasos
1. Copia el guion del día de `guiones_finales.md` a un `guion.txt` (5 líneas, una por escena; los subtítulos son esas líneas tal cual).
2. `python3 -I ejemplo_audio.py <carpeta_del_dia>/voz.mp3 trabajo guion.txt` -> `trabajo/cfg.json` (duraciones por escena y boca), `trabajo/music.wav` y `trabajo/mezcla.sh`.
3. Copia `ejemplo_presbicia_anim.html` como `anim.html`; reescribe escenas (`sc1..sc5`), subtítulos (`caption`), `D0` y la colocación del avatar (`avatar-presentador.png`).
4. Renderiza con `ejemplo_render.py` usando `window.CFG = cfg.json` (durs + mouth): Playwright Python, `chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])`, viewport 1080x1920, JPEG por fotograma; `ffmpeg -framerate 25 -i frames/f%04d.jpg -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -an reel_mudo.mp4`.
5. Ejecuta `bash trabajo/mezcla.sh` (desde la carpeta de reel_mudo.mp4) para obtener `reel.mp4` con voz + música.
6. Revisa 4-5 fotogramas y que el audio dure lo mismo que el vídeo; sube `reel.mp4` a la carpeta del día y haz push (si lo rechaza: `git fetch --depth=50 origin main`, `git rebase origin/main`, reintenta).

## Música en tendencia
- La música comercial en tendencia no se puede incrustar. Si Alex quiere añadirla, que la ponga él en la app de Instagram al publicar (los reels programados con Metricool salen solo con la música original del vídeo).
