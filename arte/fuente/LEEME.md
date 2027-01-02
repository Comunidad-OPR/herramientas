# Portadas de las 12 skills (planas: sin sombras ni degradados)
Todo se edita en `portadas.js`: textos, colores y posiciones (rejilla 1100×616 escritorio, 660 de ancho celular).
Generar: `PLAYWRIGHT=/ruta/a/node_modules/playwright node portadas.js` (o `... node portadas.js suena-a-ti` para una sola).
Sale en `salida/<skill>-portada.webp` y `-portada-cel.webp`; no toca las imágenes de los repos.
Letra, logos, Opri y volantes están en `img/`; el script no corre si la memoria de la Mac está apretada.
