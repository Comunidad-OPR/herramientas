<p align="center">
  <img src="../../../../arte/recupera-clientes.png" width="100%" alt="Recupera clientes. Encuentra quién te compraba seguido y dejó de venir, y qué escribirle. A la derecha, las compras de cuatro clientes de ejemplo de julio a diciembre: tres dejaron de venir y una sigue a su ritmo.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/recupera-clientes.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Claude-plan_gratis-376179?style=for-the-badge&labelColor=0E0E0F" alt="Funciona en el plan gratis de Claude">
  <img src="https://img.shields.io/badge/ChatGPT-sube_el_ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="En ChatGPT se usa subiendo el ZIP al chat">
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Le das tus ventas y te dice qué clientes de siempre dejaron de venir, cuánto te compraban al mes y qué escribirle a cada uno.</b></p>

<p align="center"><a href="#instálala">Instálala</a> · <a href="#úsala">Úsala</a> · <a href="#qué-te-entrega">Qué te entrega</a> · <a href="#cómo-lo-decide">Cómo lo decide</a> · <a href="#qué-no-hace">Qué no hace</a></p>

Un cliente que deja de venir casi nunca te avisa, y tú sigues atendiendo, cobrando y resolviendo lo de hoy, así que te das cuenta meses después. Esta skill revisa tus ventas y compara a cada cliente contra su propia costumbre: quien venía cada semana y lleva un mes sin aparecer ya se fue, mientras que quien viene cada dos meses va bien.

## Instálala

No necesitas saber programar.

1. Descarga [**recupera-clientes.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/recupera-clientes.zip) y no lo descomprimas.
2. Entra a [claude.ai](https://claude.ai) desde tu computadora. En **Settings > Capabilities**, revisa que esté prendido **Code execution and file creation**.
3. En la barra de la izquierda abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP. Si todavía te aparece **Customize**, entra ahí a **Skills**, toca **+**, **Create skill** y **Upload a skill**.

**¿Usas ChatGPT?** No hace falta instalarla. Sube el ZIP a un chat nuevo junto con tus ventas y escribe: *"Abre este ZIP, lee SKILL.md y sigue sus instrucciones"*, y después lo que necesitas. Así probamos [cuanto-te-deja](../../../opr-numeros/skills/cuanto-te-deja) en el plan Go y funcionó; esta todavía no la probamos ahí.

## Úsala

Abre un chat, sube tus ventas y escribe:

> Usa la skill recupera-clientes y dime quién dejó de comprarme.

Si al escribir `/` te aparece en la lista, también puedes escogerla de ahí.

Hacen falta tres datos por venta: **fecha, cliente y total**. Si también traes el producto, los mensajes salen mejor. Puede ser el Excel de tu punto de venta, una lista pegada en el chat o fotos de tu libreta. Quita teléfonos y correos antes de subirlo, porque no se necesitan.

Otras formas de pedirlo:

| Lo que quieres | Lo que escribes |
|---|---|
| Que los mensajes suenen a ti | Usa recupera-clientes con este archivo. Yo les escribo así a mis clientes: "holaa como estas, ya te toca tu café". |
| Entender una baja | Este mes vendí menos. Usa recupera-clientes y dime si fue porque alguien dejó de venir. |
| Empezar desde la libreta | Estas son las fotos de mi libreta de ventas. Usa recupera-clientes y pregúntame lo que no se lea. |
| Ver quién regresó | Usa recupera-clientes. Aquí están mis ventas nuevas y el Excel del mes pasado. |

¿Quieres probarla antes con datos inventados? Descarga [estas ventas de ejemplo](../../../../ejemplos/ventas-de-ejemplo.csv).

## Qué te entrega

Con esas ventas de ejemplo encuentra a tres clientes que entre todos compraban como $9,700 al mes, y a una más que apenas se está alejando:

| Cliente | Venía cada | Última compra | Días sin venir | Compraba al mes (aprox.) |
|---|---|---|---|---|
| Refaccionaria Nava | 15 días | 14 oct | 66 | $4,650 |
| Lupita Garza | 7 días | 2 nov | 47 | $2,640 |
| Beto Salinas | 14 días | 9 oct | 71 | $2,410 |

Y para cada uno, un mensaje que pregunta por lo que esa persona compraba:

> Qué tal, Beto. ¿Cómo vas de croquetas? ¿Todavía ocupas tu bulto de 20 kg o cambió algo?

También te deja [un Excel](../../../../ejemplos/clientes-por-recuperar.xlsx) con la lista, los mensajes y dos columnas para apuntar si ya le escribiste y si regresó. El mes que entra subes ese Excel con tus ventas nuevas y te dice quién volvió.

## Cómo lo decide

- **Cliente seguido:** vino por lo menos cuatro días distintos.
- **Dejó de venir:** ya pasó más del doble de su costumbre, y también más que su ausencia más larga.
- **Se está alejando:** ya pasó una vez y media su costumbre. A esa persona todavía le escribes a tiempo.

La cuenta la hace un programa incluido en la skill, así que con el mismo archivo la lista sale igual. Lo probamos con ventas inventadas de las que ya sabíamos la respuesta, y también con archivos desordenados: fechas escritas de varias formas, totales con signo de pesos, nombres repetidos con y sin acento, devoluciones y ventas canceladas. [Aquí están las pruebas](../../../../pruebas/test_recupera_clientes.py).

## Qué no hace

- **No manda mensajes.** Los lees, los ajustas y los mandas tú.
- **No sabe por qué se fue alguien.** Tus ventas dicen que dejó de venir, y la razón te la tiene que contar esa persona.
- **No promete que regresen.** Lo que compraban al mes es venta, no ganancia.
- **No sirve si no apuntas quién compró.** Con puras ventas de mostrador no hay a quién seguir. Empieza a apuntar el nombre desde hoy y úsala en tres meses.
- **No junta nombres parecidos por su cuenta.** Si ve "Ana Ruiz" y "Anita Ruiz", te pregunta.

---

<p align="center">Creada por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
