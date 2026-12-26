<p align="center">
  <img src="../../../../arte/pide-a-tiempo.png" width="100%" alt="Pide a tiempo. Qué pedir, cuánto y cuándo. A la derecha, cuatro productos de ejemplo con lo que queda y la raya que marca cuándo hay que pedir.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/pide-a-tiempo.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Claude-plan_gratis-376179?style=for-the-badge&labelColor=0E0E0F" alt="Pensada para el plan gratis de Claude">
  <img src="https://img.shields.io/badge/ChatGPT-sube_el_ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="En ChatGPT se usa subiendo el ZIP al chat">
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Le das tus ventas y lo que tienes, y te dice qué pedir, cuánto y qué día, para que no se te acabe lo que más vendes. Con los mismos archivos encuentra lo que ya no se vende.</b></p>

<p align="center"><a href="#instálala">Instálala</a> · <a href="#úsala">Úsala</a> · <a href="#qué-te-entrega">Qué te entrega</a> · <a href="#cómo-lo-decide">Cómo lo decide</a> · <a href="#qué-no-hace">Qué no hace</a></p>

Normalmente pides cuando ves que queda poquito, y mientras llega el pedido sigues vendiendo. Por eso el momento de pedir no se ve en la repisa: depende de cuánto vendes y de cuánto tarda tu proveedor. Con un producto lo haces de memoria, pero con cien ya no.

## Instálala

No necesitas saber programar.

1. Descarga [**pide-a-tiempo.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/pide-a-tiempo.zip) y no lo descomprimas.
2. Entra a [claude.ai](https://claude.ai) desde tu computadora. En **Settings > Capabilities**, revisa que esté prendido **Code execution and file creation**.
3. En la barra de la izquierda abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP. Si todavía te aparece **Customize**, entra ahí a **Skills**, toca **+**, **Create skill** y **Upload a skill**.

**¿Usas ChatGPT?** No hace falta instalarla. Sube el ZIP a un chat nuevo junto con tus archivos y escribe: *"Abre este ZIP, lee SKILL.md y sigue sus instrucciones"*, y después lo que necesitas. La probamos así en el plan Go el 26 de diciembre de 2026 y dio las mismas cantidades que en Claude.

## Úsala

Abre un chat, sube tus ventas y tus existencias, y escribe:

> Usa la skill pide-a-tiempo y dime qué tengo que pedir esta semana.

También puedes escribir `/`, escoger **pide-a-tiempo** de la lista y agregar lo que necesitas.

Hacen falta dos archivos. En **ventas**, la fecha, el producto y la cantidad, de preferencia de cuatro meses. En **existencias**, el producto, cuánto tienes y cuántos días tarda en llegar. Si agregas costo, piezas por caja o lo que viene en camino, también lo usa.

¿Quieres probarla con datos inventados? Descarga estas [ventas](../../../../ejemplos/ventas-por-producto.csv) y estas [existencias](../../../../ejemplos/existencias.csv).

| Lo que quieres | Lo que escribes |
|---|---|
| La cuenta de un solo producto | Usa pide-a-tiempo. En un buen día vendo 5 y mi proveedor tarda hasta 8 días. ¿Cuándo pido? |
| Una temporada | Usa pide-a-tiempo. El año pasado vendí 300 en Semana Santa, he crecido como 20 por ciento y tengo 60. ¿Cuánto pido? |
| La temporada pasada se te acabó | Usa pide-a-tiempo. Vendí 300, pero se me acabó a los 10 días de 15. |
| Lo que ya no se vende | Usa pide-a-tiempo y dime cuánto dinero tengo en mercancía que no se mueve. |
| Comprar para menos días | Usa pide-a-tiempo con estos archivos, pero nada más para 15 días. |

## Qué te entrega

Con esos archivos de ejemplo, contado al 19 de diciembre:

| Producto | Tienes | Te alcanza para | Pide cuando te queden | Cuánto pedir |
|---|---|---|---|---|
| Croqueta adulto 20 kg | 14 | 5 días y tarda 6 | 25 | **92, ya** |
| Premios de res 200 g | 31 | 6 días y tarda 9 | 54 | **180, ya** |
| Croqueta cachorro 10 kg | 26 | 20 días | 17 | 31, esta semana |

También te dice cuánto dinero necesitas para lo urgente y te deja [un Excel](../../../../ejemplos/que-pedir.xlsx).

**Y si le preguntas qué ya no se vende**, encuentra $7,910 en dos productos:

| Producto | Cuántos hay | Última venta | Días sin venderse | Dinero ahí |
|---|---|---|---|---|
| Transportadora grande | 5 | 11 ago | 130 | $4,400 |
| Cama mediana azul | 9 | 22 jul | 150 | $3,510 |

Te propone una salida para cada uno: cambiarlo con el proveedor, venderlo junto con algo que sí sale, bajarle el precio o ya no pedirlo. También queda en [un Excel](../../../../ejemplos/dinero-parado.xlsx).

## Cómo lo decide

- **Pide cuando te queden:** lo más que has vendido en los días que tarda tu proveedor. Si tarda seis, busca los seis días seguidos en que más vendiste.
- **Cuánto pedir:** lo que falta para llegar a ese punto, más treinta días de venta normal. Lo redondea a cajas completas.
- **Parado:** 90 días o más sin una sola venta. **De más:** sí se vende, pero tienes para más de cuatro meses. Puedes cambiar los dos.
- **Temporada:** lo que vendiste el año pasado, más lo que has crecido, menos lo que ya tienes. Si se te acabó antes, lo ajusta.

La cuenta la hace un programa incluido en la skill, así que con los mismos datos sale igual. [Aquí están las pruebas](../../../../pruebas/test_cuentas.py), con archivos inventados de los que ya sabíamos la respuesta.

## Qué no hace

- **No hace el pedido.** Si quieres, te escribe el mensaje y tú lo mandas.
- **No adivina lo que viene.** Se basa en tu historia. Una promoción o una temporada fuerte hay que decírsela.
- **No sabe lo que no vendiste por falta de producto.** Si se te acabó seguido, tus ventas se ven más bajas de lo que la gente quería.
- **No sabe qué es de temporada.** Lo navideño siempre se ve parado en julio. Díselo antes de rematar.
- **No resta tus ventas sola.** Hay que subir los archivos al día cada vez.

---

<p align="center">Creada por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
