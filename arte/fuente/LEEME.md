# Portadas de las 12 skills
Textos, colores y posiciones se editan en `portadas.js` (rejilla 1100×616 escritorio, 660 de ancho celular). El teléfono, el chat, el papel, la libreta, las hojas de cálculo y las ventanas se dibujan en `objetos.js`.
Generar: `PLAYWRIGHT=/ruta/a/node_modules/playwright node portadas.js` (o `... node portadas.js suena-a-ti` para una sola).
Sale en `salida/<skill>-portada.webp` y `-portada-cel.webp`; no toca las imágenes de los repos.
Letra, logos, fotos de banco (Pexels) y piezas de ejemplo están en `img/`; el script no corre si la memoria de la Mac está apretada.

`botones.js` genera los botones de los README (Instalar en Claude, Usar en ChatGPT): `node botones.js <carpeta que contiene los repositorios>`.
