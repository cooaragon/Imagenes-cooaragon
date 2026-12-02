# Cómo hacer un reel animado de @cooaragon (mudo, con subtítulos)

Archivos de ejemplo (reel de la presbicia, 22 dic): `ejemplo_presbicia_anim.html` (animación SVG con JS) y `ejemplo_render.py` (renderizado).

## Formato
- 1080x1920, 25 fps, 5 escenas de 4-6 s (total 22-30 s). Fondo azul #1F4E9E, acentos amarillos #FFD23F, texto blanco, círculos translúcidos.
- Zona segura Reels: evita los últimos ~300 px de abajo y ~150 px a la derecha.
- SIN pista de audio (el vídeo sale mudo). No añadas música ni voz.

## Guion
- Una frase corta por escena (máx. ~12 palabras), en español, tono cercano. Esa frase es el SUBTÍTULO de la escena: se muestra con la función `caption(...)` del ejemplo, en un recuadro legible y dentro de la zona segura.
- Los subtítulos aparecen en TODOS los reels. Datos de salud verificados con búsqueda web.

## Muñeco distinto cada día
- `person(cx,cy,o)` dibuja a la mujer del ejemplo. Cada día crea un personaje DIFERENTE cambiando en `person()` los colores de piel, pelo (color y largo), jersey/ropa, gafas y accesorios (barba, gorra, etc.), manteniendo el estilo plano y realista, sin parecerse a personas reales ni a personajes conocidos, y sin atuendo de optometrista.
- Sin voz: pon la boca cerrada/sonriente (no uses `CFG.mouth`; deja `CFG.mouth` vacío o ceros).

## Pasos
1. Copia `ejemplo_presbicia_anim.html` a una carpeta de trabajo nueva como `anim.html`; reescribe escenas (`sc1..sc5`), textos, `D0` (duraciones) y `person()`.
2. Usa `ejemplo_render.py` con `durs` = duraciones por escena y sin mouth: Playwright Python, `chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])`, viewport 1080x1920; guarda JPEG por fotograma y une con `ffmpeg -framerate 25 -i frames/f%04d.jpg -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -an reel.mp4`.
3. Revisa 4-5 fotogramas (miniaturas) antes de entregar: textos dentro de zona segura, sin solapes, muñeco correcto.
4. Sube `reel.mp4` a la carpeta del día del repositorio y haz push (si lo rechaza: `git fetch --depth=50 origin main`, `git rebase origin/main`, reintenta).

## Música (regla)
- No incrustes música comercial. Busca en la web cuál es la canción/audio número 1 en tendencia en Instagram Reels España ese día (fuente y fecha) y díselo a Alex para que la añada en la app de Instagram al publicar. Si Metricool programa el reel, saldrá sin música.
