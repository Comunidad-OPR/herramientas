# Manual de marca: lo que lleva

Corto y usable. Una persona del negocio, o su impresor, debe poder seguirlo sin preguntarte.

1. **Quiénes son:** qué venden, a quién, en dónde y cómo hablan (tres frases que sí y tres que no). Sácalas de un mensaje suyo real; si no lo tienes, márcalas como propuesta.
2. **Logotipo:** versiones, espacio libre, tamaño mínimo y lo que no se hace (estirar, cambiar color, poner sombra, usarlo sobre una foto sin contraste).
3. **Color:** cada color con nombre, código HEX, RGB y uso, y qué pares se leen (`contraste.py`). Los valores CMYK dependen del impresor: pide que los confirme con una prueba, no los inventes.
4. **Letra:** dos pesos o dos familias, con licencia que permita usarlas, y un ejemplo de título, texto y precio.
5. **Fotos:** qué se fotografía, con qué luz y encuadre, y de dónde salen.
6. **Aplicaciones:** volante, publicación, tarjeta, lona, uniforme o empaque. Solo las que el negocio usa. Si no sabes cuáles, propón tres según a quién le vende (a empresas: tarjeta, uniforme y etiqueta de entrega) y dilo.

## Manual en láminas (el de presentación)

Cuando el negocio tiene fotos propias, este es el que se entrega primero: 8 láminas de 1600 × 1000 (portada, logo y color, área libre y usos incorrectos, letra e iconos, fotografía, aplicación sobre una foto, lona y letrero, tarjetas).

```bash
python3 scripts/libro.py libro.json --salida libro.html
```

Mira las 8 láminas como imagen antes de entregar. No les pases `revisa_pagina.py`: ahí el texto va sobre fotos a propósito y el programa lo marca como encimado. Sin fotos del negocio no se hace: se entrega el manual de una página.

`libro.json` (rutas relativas a su carpeta):

```json
{"negocio": "", "colores": [{"nombre": "principal", "hex": "#AABBCC", "parte": 60}, {"nombre": "oscuro", "hex": "#14181C", "parte": 25},
             {"nombre": "claro", "hex": "#EFEBE4", "parte": 10}, {"nombre": "apoyo", "hex": "#8A8F94", "parte": 5}],
 "letra": {"titulo": {"familia": "", "peso": 800}, "texto": {"familia": "", "peso": 500}},
 "logos": {"sobre_oscuro": "logo.svg", "sobre_principal": "", "simbolo_sobre_oscuro": "", "simbolo_sobre_claro": "",
           "simbolo_oscuro": "", "simbolo_uno": "símbolo con color currentColor, para el patrón"},
 "fotos": {"portada": {"archivo": "", "encuadre": "50% 20%"}, "logo": {}, "principal": {}, "detalle": {}, "fondo": {}, "clara": {},
           "aplicacion": {"archivo": "", "caja": [0, 0, 900, 1000]}, "letra": "opcional; sin ella va el patrón"},
 "espacio": "regla de área libre y tamaño mínimo", "iconos": [["nombre", "trazo SVG en caja de 24"]],
 "foto_regla": {"titulo": "", "texto": ""},
 "aplicacion": {"titulo": "", "notas": [""], "marcas": [{"logo": "simbolo_oscuro", "x": 0, "y": 0, "ancho": 100, "giro": "rotate(-8deg)"}]},
 "pieza": "el volante en PNG, 1080 × 1350", "frase": "", "tarjeta": {"nombre": "", "puesto": "", "telefono": "opcional", "zona": ""}}
```

El `viewBox` de cada logo va ceñido al dibujo, sin aire a los lados: con él se mide el área libre.

`caja` es x, y, ancho y alto de la foto dentro de su hueco, para acercarla. Las `marcas` ponen el logo sobre la foto de la aplicación: ajústalas mirando la imagen hasta que caigan sobre la prenda o el objeto.

## Manual de una página (sin fotos)

No escribas el HTML del manual a mano. Dibuja los SVG (logos, patrón, fotos guía y aplicaciones), llena `marca.json` y corre:

```bash
python3 scripts/manual.py marca.json --salida manual.html
python3 scripts/revisa_pagina.py manual.html --foto manual.png
python3 scripts/revisa_pagina.py volante.html --solo --ancho 1080 --alto 1350 --foto volante.png
```

Con una falla no se entrega: corrige y vuelve a correrlo. Luego mira la imagen; el programa no juzga si se ve bien. Si no hay navegador, dilo.

`marca.json` (rutas relativas a su carpeta):

```json
{"negocio": "", "lema": "", "concepto": "una frase con la idea", "quienes": "",
 "apertura": "foto | lona | simbolo | pieza", "apertura_archivo": "si es foto: la foto del negocio (jpg); si es pieza: etiqueta.svg",
 "orden": ["concepto","voz","logo","construccion","usos","color","letra","patron","fotos","aplicaciones","archivos"],
 "ritmo": ["fondo","tinta","fondo","principal"],
 "colores": [{"papel": "fondo", "nombre": "", "hex": "#AABBCC", "uso": "", "parte": 60},
             {"papel": "tinta"}, {"papel": "principal"}],
 "se_lee": ["tinta sobre fondo, 12.9 a 1"],
 "letra": {"titulo": {"familia": "la que le toque al negocio", "peso": 800}, "texto": {"familia": "", "peso": 400}},
 "escala": [{"uso": "Título", "letra": "titulo", "tam": 64, "ejemplo": ""}],
 "logos": {"principal": "logo.svg", "horizontal": "", "reducido": "", "negro": "", "blanco": "", "simbolo": ""},
 "espacio_libre": "", "tamano_min": "",
 "voz": {"si": ["", "", ""], "no": ["", "", ""], "nota": "Propuesta: ajústala a como hablas."},
 "patron": {"nombre": "", "archivo": "patron.svg", "ancho": 240, "uso": "cuándo sí y cuándo no"},
 "fotos": [{"titulo": "", "como": "luz y encuadre", "dibujo": "foto1.svg"}],
 "aplicaciones": [{"nombre": "", "archivo": "lona.svg", "ancho": 2, "nota": "medida y material"}],
 "archivos": [["logo.svg", "para qué es"]]}
```

- Todos los colores llevan `nombre`, `hex`, `uso` y `parte`. Puede haber más de tres (`"papel": "apoyo"`).
- Letra: `Archivo` viene incluida (OFL, anchos de 62 a 125). Otra familia OFL: pon su nombre de Google Fonts, o `"archivo"` con la fuente que la persona te dé y su licencia.
- Los SVG llevan `viewBox`; el logo va en trazos y los textos de las aplicaciones usan las familias de la marca.
- La plantilla asegura que no falte nada. Que no se parezca a otro manual es tu trabajo: `apertura`, `orden`, `ritmo`, colores, letra, patrón y aplicaciones salen del negocio.
- Escoge la letra por el negocio, no por comodidad: `Archivo` es solo el respaldo sin internet.

## Antes de entregar, una por una

- Cada color tiene un nombre de su negocio (nunca "Primario"), y la regla de uso se cumple en todas las piezas: un color "solo para avisos" no adorna portada ni uniforme.
- Volante y aplicaciones usan solo la paleta del manual, y el contacto se dice una vez.
- El reducido es el símbolo solo (no el logo sin la bajada), con aire alrededor: nada a menos de 12 % del borde.
- Las partes de la figura se tocan como en la vida real.
- Los mínimos cuadran entre sí: ninguna versión horizontal se usa más chica que el reducido, y si el cliente es mayor, más grande.
- Tarjeta con frases completas. Sin teléfono, no se imprime su renglón: dilo al entregar.
- Nada cortado a la mitad: ni dibujos, ni listones, ni filas del patrón.
- Acentos y letras de un renglón no tocan el de arriba; cada dato va en su renglón y a 60 px o más del borde en una pieza de 1080.
- Trato: de usted si quien compra es mayor o el negocio no habló de tú; el mismo en todas las piezas.
