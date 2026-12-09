# Aviso de la víspera: reglas comunes (post + historia + reel, todo junto)

Cada aviso de la víspera entrega TODO en un solo mensaje para que Alex revise y apruebe de una vez: caption del post, carrusel (o imagen), imagen de historia y reel con voz. La carpeta del día es la que indica el aviso; el reel necesita `voz.mp3` y el guion final en `herramientas-reel/guiones_finales.md`.

## Redacción
Español, tono cercano, directo y con energía, lo más humano posible; pocos emojis; no terminar siempre con una pregunta; máximo 5 hashtags comprobados con búsqueda web (siguen siendo de los más usados del tema); verifica los datos de salud y no incluyas cifras que no puedas contrastar; Aragón como territorio regional amplio, no ciudades. El pie del reel es distinto al del post y coherente con el vídeo.

## Diseño de imágenes
Fondo azul completo (#1F4E9E), texto blanco, acentos amarillos (#FFD23F), icono de gafas redondas amarillo en SVG, círculos translúcidos decorativos, Inter extrabold en titulares, pie "@cooaragon" con numeración "n / N" y "Desliza →" en carruseles; el diseño cambia sutilmente cada día dentro de esa paleta (mira las carpetas previas). Carrusel 1080x1350, historia 1080x1920 dejando libre la zona central-baja para pegatinas y los últimos 270 px. Genera HTML y captúralo con google-chrome --headless=new --no-sandbox --screenshot. Sin logotipo oficial ni fotos de personas.

## Alojamiento (obligatorio)
Solo el repositorio público https://github.com/cooaragon/Imagenes-cooaragon, NUNCA Google Drive. add_repo (owner cooaragon, repo Imagenes-cooaragon, access push); git clone --depth 1 en /home/claude/Imagenes-cooaragon una sola vez (timeout ~10 min; si da 429, espera 5 s y reintenta una vez); register_repo_root. Copia post1.png, post2.png..., story1.png y reel.mp4 a la carpeta del día (commit y git push origin HEAD; si lo rechazan: git fetch --depth=50 origin main, git rebase origin/main y reintenta). URL: https://raw.githubusercontent.com/cooaragon/Imagenes-cooaragon/main/<carpeta>/<archivo>; si curl -I está bloqueado por el proxy, dilo. Si el push falla, entrega con SendUserFile y avisa.

## Hora
No hay hora fija: getBestTimeToPostByNetwork (brandId 8326714, instagram, Europe/Madrid) para el día de publicación. Post/carrusel a la hora con más valor; historia y reel a las mejores horas que no coincidan entre sí ni con el post (si dos horas difieren menos de un 5 %, la más temprana).

## Reel con voz
La voz YA la generó Alex (`<carpeta>/voz.mp3`) y el guion aprobado es la sección del día en `herramientas-reel/guiones_finales.md`: úsalo tal cual como subtítulos (una línea por escena); no lo cambies ni generes audio. Sigue `herramientas-reel/INSTRUCCIONES.md` (ejemplo_audio.py: duraciones, boca y música original; si el reel muestra a una persona explicando, usa SIEMPRE el avatar herramientas-reel/avatar-presentador.png y ningún otro personaje). Revisa fotogramas antes de entregar. Si falta voz.mp3, avisa a Alex y entrega el resto.

## Entrega (todo junto)
SendUserFile con imágenes del post, imagen de historia y reel.mp4; SendUserMessage con: caption del post con hashtags, subtítulos del reel y su pie con hashtags, horas propuestas (post, historia, reel) y URLs raw. Pide a Alex que responda "aprobado" o diga qué cambiar. IMPORTANTE: no programes ni publiques nada en Metricool hasta que Alex confirme expresamente en esta sesión; si confirma, createScheduledPost (Instagram: POST para el post, STORY para la historia, REEL para el reel) con las URL raw. Las pegatinas de historia y la música de Instagram no se pueden programar: dilo.
