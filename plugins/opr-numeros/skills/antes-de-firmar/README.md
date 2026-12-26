<p align="center">
  <img src="../../../../arte/antes-de-firmar.png" width="100%" alt="Antes de firmar. Cómo te sales de un contrato, cuánto cuesta y en qué página dice. A la derecha, una cláusula de ejemplo que se renueva sola.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/antes-de-firmar.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Claude-plan_gratis-376179?style=for-the-badge&labelColor=0E0E0F" alt="Pensada para el plan gratis de Claude">
  <img src="https://img.shields.io/badge/ChatGPT-sube_el_ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="En ChatGPT se usa subiendo el ZIP al chat">
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Subes un contrato y te dice cómo te sales, cuánto cuesta y en qué página viene. Subes la nota de un proveedor y te dice qué no cuadra con tu pedido.</b></p>

<p align="center"><a href="#instálala">Instálala</a> · <a href="#úsala">Úsala</a> · <a href="#qué-te-entrega">Qué te entrega</a> · <a href="#qué-busca">Qué busca</a> · <a href="#qué-no-hace">Qué no hace</a></p>

Firmar es facilísimo y lo difícil es salirte. Ves cuánto vas a pagar, la fecha, y firmas ahí parado. Lo que cuesta salirte viene repartido en cláusulas que dan flojera leer, y una de ellas casi siempre es la renovación automática.

Con la nota del proveedor pasa igual: llega a la hora de más gente, cuentas por encimita y firmas. Lo que firmaste es lo que vas a pagar, y a veces no falta una caja, nada más subió unos pesos el precio.

## Instálala

No necesitas saber programar.

1. Descarga [**antes-de-firmar.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/antes-de-firmar.zip) y no lo descomprimas.
2. Entra a [claude.ai](https://claude.ai) desde tu computadora. En **Settings > Capabilities**, revisa que esté prendido **Code execution and file creation**.
3. En la barra de la izquierda abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP. Si todavía te aparece **Customize**, entra ahí a **Skills**, toca **+**, **Create skill** y **Upload a skill**.

**¿Usas ChatGPT?** No hace falta instalarla. Sube el ZIP a un chat nuevo junto con tus archivos y escribe: *"Abre este ZIP, lee SKILL.md y sigue sus instrucciones"*, y después lo que necesitas. La probamos así en el plan Go el 26 de diciembre de 2026 con una nota de proveedor y encontró todas las diferencias; con un contrato todavía no la probamos ahí.

## Úsala

Abre un chat, sube el contrato y escribe:

> Usa la skill antes-de-firmar. Yo soy el que renta. ¿Qué tengo que saber?

También puedes escribir `/`, escoger **antes-de-firmar** de la lista y agregar lo que necesitas.

Sirve PDF, Word o fotos. Antes de subirlo tapa nombres, domicilios y cuentas; con **Parte A** y **Parte B** se entiende igual. Te puede ayudar [tapa-tus-datos](../../../opr-seguridad/skills/tapa-tus-datos).

La foto de una nota tiene que verse completa y sin sombras. ¿Quieres probarla? Usa este [pedido](../../../../ejemplos/pedido-al-proveedor.csv) y esta [nota](../../../../ejemplos/nota-del-proveedor.csv) inventados.

| Lo que quieres | Lo que escribes |
|---|---|
| Una nota o factura | Usa antes-de-firmar. Aquí está la foto de la nota y mi pedido, ¿está bien antes de que la firme? |
| Ya contaste lo que llegó | Usa antes-de-firmar con esta nota y mi pedido. Llegaron 11 de harina y todo lo demás completo. |
| Ya lo firmaste | Usa antes-de-firmar. Este ya lo firmé y me quiero salir, ¿qué fechas tengo? |
| Preparar la plática con tu abogado | Usa antes-de-firmar y dame solo las preguntas para mi abogado. |
| Pedir cambios | Usa antes-de-firmar y escríbeme el mensaje con lo que quiero que cambien. |
| Comparar dos versiones | Usa antes-de-firmar. Esta es la versión nueva, ¿qué cambió contra la anterior? |

## Qué te entrega

Lo que tienes que saber en unas cuantas frases, y una tabla con la frase exacta, su cláusula y su página. Con un contrato de renta inventado encontró, entre otras cosas:

| Qué es | Qué significa para ti | Dónde |
|---|---|---|
| Renovación automática | Si no avisas por escrito antes del 30 de enero, te quedas otro año | Tercera, p. 2 |
| Salida anticipada | Pagas todas las rentas que falten, y la otra parte se sale con 15 días de aviso | Décima, p. 4 |
| Obligado solidario y pagaré | Respondes con tus cosas, no solo con las del negocio | Octava, p. 3 |

También notó que faltaban los cuatro anexos y dos cláusulas, y dejó escrito lo que hay que pedir antes de firmar.

**Con la nota de ejemplo** contesta "No firmes todavía":

- **Harina:** la pediste en 385 y viene en 398. Son $156 de más.
- **Levadura:** 20 por 68 son 1,360 y la nota dice 1,430.
- **Azúcar:** pediste 6 y vienen 5.
- **Sal:** la pediste y no aparece.

Y te deja el mensaje para mandárselo al proveedor ahí mismo.

## Qué busca

Primero comprueba que el contrato esté completo: páginas, cláusulas y anexos. Luego busca siempre lo mismo: cómo te sales, qué pasa si no haces nada, cuánto te puede costar, si es parejo, qué pueden cambiar sin preguntarte y qué no dice. Copia la frase tal cual y hace la cuenta de las fechas. Si algo no viene, escribe que no lo encontró.

Con una nota, la IA lee la foto y un programa compara cantidades, precios, multiplicaciones y total. Si un número no se lee, no lo adivina. Y si la nota trae una cuenta de depósito nueva, te sugiere confirmarla por teléfono. [Aquí están las pruebas](../../../../pruebas/test_cuentas.py).

## Qué no hace

- **No sustituye a tu abogado.** Te sirve para llegar sabiendo qué preguntarle.
- **No te dice si firmes ni si una cláusula es legal.** 
- **No cuenta las cajas.** Solo lee el papel. Esas las cuentas tú.
- **No lee lo que no le subes.** Muchas veces lo caro viene en los anexos.
- **No se vale nada más leer el resumen.** Lee tú las páginas que te marque.

---

<p align="center">Creada por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
