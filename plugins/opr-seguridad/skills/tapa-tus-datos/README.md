<p align="center">
  <img src="../../../../arte/tapa-tus-datos.png" width="100%" alt="Tapa tus datos. Una copia de tu archivo sin los datos personales de tus clientes. A la derecha, una lista de ejemplo con nombres y teléfonos cambiados por códigos.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/tapa-tus-datos.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Claude-plan_gratis-376179?style=for-the-badge&labelColor=0E0E0F" alt="Pensada para el plan gratis de Claude">
  <img src="https://img.shields.io/badge/ChatGPT-sube_el_ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="En ChatGPT se usa subiendo el ZIP al chat">
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Te hace una copia de tu archivo con nombres, teléfonos, correos, RFC, cuentas y contraseñas cambiados por códigos, lista para compartirla.</b></p>

<p align="center"><a href="#instálala">Instálala</a> · <a href="#úsala">Úsala</a> · <a href="#qué-te-entrega">Qué te entrega</a> · <a href="#cómo-los-encuentra">Cómo los encuentra</a> · <a href="#qué-no-hace">Qué no hace</a></p>

Para que alguien analice tus ventas o revise un contrato casi nunca hace falta que sepa quién es quién. Esta skill cambia cada dato por un código que siempre es el mismo, así que las cuentas siguen saliendo.

**Lo que tienes que saber primero:** si subes el archivo a Claude, Claude ya lo vio. La copia sirve para lo que sigue: mandarla a una agencia, a un empleado, a otra IA o a un chat nuevo. Si no quieres que ninguna IA vea esos datos, bórralos tú en tu computadora antes de subir nada.

## Instálala

No necesitas saber programar.

1. Descarga [**tapa-tus-datos.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/tapa-tus-datos.zip) y no lo descomprimas.
2. Entra a [claude.ai](https://claude.ai) desde tu computadora. En **Settings > Capabilities**, revisa que esté prendido **Code execution and file creation**.
3. En la barra de la izquierda abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP. Si todavía te aparece **Customize**, entra ahí a **Skills**, toca **+**, **Create skill** y **Upload a skill**.

**¿Usas ChatGPT?** No hace falta instalarla. Sube el ZIP a un chat nuevo junto con tus archivos y escribe: *"Abre este ZIP, lee SKILL.md y sigue sus instrucciones"*, y después lo que necesitas. La probamos así en el plan Go el 26 de diciembre de 2026 y funcionó.

## Úsala

Abre un chat, sube el archivo y escribe:

> Usa la skill tapa-tus-datos. Quiero pasarle esta lista a una agencia sin los datos de mis clientes.

También puedes escribir `/`, escoger **tapa-tus-datos** de la lista y agregar lo que necesitas.

Lee Excel, CSV, Word, texto y PDF con texto. ¿Quieres probarla? Usa [esta lista con datos inventados](../../../../ejemplos/datos-personales-de-ejemplo.csv).

| Lo que quieres | Lo que escribes |
|---|---|
| Un contrato o un texto | Usa tapa-tus-datos con este contrato. Aparecen Lupita Garza y Refaccionaria Nava. |
| Regresar los nombres después | Usa tapa-tus-datos y guárdame aparte la lista de quién es cada código. |
| Dejar tu teléfono a la vista | Usa tapa-tus-datos, pero deja el número del negocio. |

## Qué te entrega

Una copia. Tu original no se toca.

| Cliente | Celular | Total | Nota |
|---|---|---|---|
| [CLIENTE 1] | [TELEFONO 1] | 660 | Entregar en [DIRECCION 1] |
| [CLIENTE 2] | [TELEFONO 2] | 1205 | Lo atiende [CLIENTE 1] |
| [CLIENTE 1] | [TELEFONO 1] | 540 | |

Más un conteo de cuántos datos tapó de cada tipo, y qué revisar tú antes de mandarla. Si encuentra una contraseña, te avisa para que la cambies.

## Cómo los encuentra

Busca la forma de cada dato: correos, teléfonos de México, RFC, CURP, clave de elector, CLABE, tarjetas, seguro social, direcciones y claves de sistemas. En las tablas también se guía por el nombre de la columna. El programa nunca escribe en el chat los datos que encontró.

[Aquí están las pruebas](../../../../pruebas/test_seguridad.py).

## Qué no hace

- **No reconoce nombres sueltos en un texto.** Tienes que decirle qué personas y empresas aparecen.
- **No tapa fotos ni documentos escaneados.** Cúbrelos en tu teléfono con un cuadro sólido.
- **No garantiza que nadie se pueda reconocer.** A veces se sabe quién es por lo que compró. Revisa la copia.
- **No es un dictamen legal.** Para expedientes médicos, legales o de menores, que lo revise una persona.

---

<p align="center">Creada por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
