<p align="center">
  <img src="../../../../arte/cuanto-te-deja.png" width="100%" alt="Cuánto te deja. Descuentos, clientes, proveedores, anuncios y qué hacer primero. A la derecha, un producto de 100 que cuesta 60: con 20 por ciento de descuento hay que vender el doble.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/cuanto-te-deja.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Claude-plan_gratis-376179?style=for-the-badge&labelColor=0E0E0F" alt="Pensada para el plan gratis de Claude">
  <img src="https://img.shields.io/badge/ChatGPT-sube_el_ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="En ChatGPT se usa subiendo el ZIP al chat">
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Seis cuentas que casi siempre se hacen a ojo: descuentos, clientes con entregas, qué hacer primero, cuánto preparar, proveedores y anuncios.</b></p>

<p align="center"><a href="#instálala">Instálala</a> · <a href="#úsala">Úsala</a> · <a href="#qué-te-entrega">Qué te entrega</a> · <a href="#las-seis-cuentas">Las seis cuentas</a> · <a href="#qué-no-hace">Qué no hace</a></p>

Vender más y ganar más no son lo mismo. Un descuento, un cliente grande que pide entregas todos los días o un proveedor barato con flete aparte pueden dejarte menos de lo que parece, y eso no se ve hasta que haces la cuenta completa.

## Instálala

No necesitas saber programar.

1. Descarga [**cuanto-te-deja.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/cuanto-te-deja.zip) y no lo descomprimas.
2. Entra a [claude.ai](https://claude.ai) desde tu computadora. En **Settings > Capabilities**, revisa que esté prendido **Code execution and file creation**.
3. En la barra de la izquierda abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP. Si todavía te aparece **Customize**, entra ahí a **Skills**, toca **+**, **Create skill** y **Upload a skill**.

**¿Usas ChatGPT?** No hace falta instalarla. Sube el ZIP a un chat nuevo junto con tus archivos y escribe: *"Abre este ZIP, lee SKILL.md y sigue sus instrucciones"*, y después lo que necesitas. La probamos así en el plan Go el 26 de diciembre de 2026 y dio el mismo resultado que en Claude.

## Úsala

Abre un chat y cuéntale tu caso con números:

> Usa la skill cuanto-te-deja. Vendo a 100 algo que me cuesta 60 y quiero dar 20 por ciento de descuento. Vendo 50 al mes.

También puedes escribir `/`, escoger **cuanto-te-deja** de la lista y agregar lo que necesitas.

Puedes escribir los números o subir tu tabla. ¿Quieres probar la de clientes? Usa [esta lista inventada](../../../../ejemplos/clientes-con-entregas.csv).

| Lo que quieres | Lo que escribes |
|---|---|
| ¿Qué cliente me deja? | Usa cuanto-te-deja con esta lista de clientes, lo que me compran y las entregas que les hago. |
| ¿Qué hago primero? | Usa cuanto-te-deja. Tengo 8 horas de horno. El pastel deja 120 y ocupa una hora, las galletas dejan 70 y ocupan 20 minutos. |
| ¿Cuánto preparo? | Usa cuanto-te-deja. Los últimos ocho sábados me pidieron 52, 47, 61, 40, 55, 44, 58 y 43 comidas. Me cuesta 60 y la doy en 80. |
| ¿Con qué proveedor? | Usa cuanto-te-deja. Necesito 200. Uno me da a 10 con envío, otro a 9 con mínimo de 500 y flete de 700. |
| ¿Sirvió el anuncio? | Usa cuanto-te-deja. Gasté 3,000, llegaron 12 clientes y cada uno me deja 100. |

## Qué te entrega

La respuesta en una frase, la cuenta para que la revises y qué haría con eso. Con la lista de ejemplo:

| Cliente | Te compra al mes | Te cuesta entregarle | Te deja |
|---|---|---|---|
| Fonda Lety | $8,000 | $700 | **$1,700** |
| Cafetería Norte | $11,000 | $1,800 | $1,280 |
| Hotel del Centro | $20,000 | $5,600 | **$400** |

El que más compra es el que menos deja, porque pide 16 entregas.

Y en la de cuánto preparar, a la fonda que le piden 50 en promedio le dice que haga **43**: gana 20 con la que vende y pierde 60 con la que tira, así que haciendo 43 le quedan $830 al día en lugar de $740. También te da el margen en el que casi da lo mismo, para que redondees con tu experiencia. Hay [otros datos inventados](../../../../ejemplos/lo-que-te-pidieron.csv) para probarla.

## Las seis cuentas

- **Descuento:** cuánto te queda por pieza y cuántas veces más tendrías que vender para ganar lo mismo.
- **Clientes:** lo que compran, menos la mercancía y las entregas.
- **Qué hacer primero:** lo que deja cada **hora** de lo que se te llena, no cada pieza.
- **Cuánto preparar:** prueba cada cantidad contra los días que le diste y se queda con la que deja más dinero. No usa el promedio.
- **Proveedores:** lo que pagas completo, con flete y mínimo, entre las piezas que necesitas.
- **Anuncio:** lo que gastaste entre los que sí pagaron, y en cuántas compras lo recuperas.

La cuenta la hace un programa incluido en la skill, así que con los mismos datos sale igual. [Aquí están las pruebas](../../../../pruebas/test_cuentas.py), con archivos inventados de los que ya sabíamos la respuesta.

## Qué no hace

- **No te dice si vas a vender más con el descuento.** Te dice cuánto más tendrías que vender.
- **No descuenta renta, sueldos ni impuestos.** Es lo que te deja cada venta antes de eso.
- **No sabe si va a llover o si hay partido.** Si ese día es distinto, ajusta tú cuánto preparar.
- **No decide por ti con quién quedarte.** Un cliente que deja poco puede dejar más si juntas sus entregas.

---

<p align="center">Creada por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
