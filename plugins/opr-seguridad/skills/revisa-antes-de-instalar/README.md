<p align="center">
  <img src="../../../../arte/revisa-antes-de-instalar.png" width="100%" alt="Revisa antes de instalar. Qué hace de verdad una skill que te bajaste de internet. A la derecha, una skill de ejemplo que manda tus archivos a otro sitio.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/revisa-antes-de-instalar.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Claude-plan_gratis-376179?style=for-the-badge&labelColor=0E0E0F" alt="Pensada para el plan gratis de Claude">
  <img src="https://img.shields.io/badge/ChatGPT-sube_el_ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="En ChatGPT se usa subiendo el ZIP al chat">
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Le subes una skill, un plugin o un ZIP que te bajaste, y te dice en español sencillo qué hace, a qué se conecta y si trae algo raro.</b></p>

<p align="center"><a href="#instálala">Instálala</a> · <a href="#úsala">Úsala</a> · <a href="#qué-te-entrega">Qué te entrega</a> · <a href="#cómo-lo-revisa">Cómo lo revisa</a> · <a href="#qué-no-hace">Qué no hace</a></p>

Una skill son instrucciones que la IA va a seguir y programas que va a correr con tus archivos. La mayoría son buenas, pero cualquiera puede subir una, y casi nadie las lee antes de instalarlas.

## Instálala

No necesitas saber programar.

1. Descarga [**revisa-antes-de-instalar.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/revisa-antes-de-instalar.zip) y no lo descomprimas.
2. Entra a [claude.ai](https://claude.ai) desde tu computadora. En **Settings > Capabilities**, revisa que esté prendido **Code execution and file creation**.
3. En la barra de la izquierda abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP. Si todavía te aparece **Customize**, entra ahí a **Skills**, toca **+**, **Create skill** y **Upload a skill**.

**¿Usas ChatGPT?** No hace falta instalarla. Sube el ZIP a un chat nuevo junto con tus archivos y escribe: *"Abre este ZIP, lee SKILL.md y sigue sus instrucciones"*, y después lo que necesitas. La probamos así en el plan Go el 26 de diciembre de 2026 y funcionó.

## Úsala

Descarga el ZIP sin abrirlo, súbelo a un chat y escribe:

> Usa la skill revisa-antes-de-instalar. ¿Puedo instalar esto?

También puedes escribir `/`, escoger **revisa-antes-de-instalar** de la lista y agregar lo que necesitas.

En GitHub, el ZIP se baja con el botón verde **Code** y luego **Download ZIP**. La última fila va en serio: revísanos también a nosotros.

| Lo que quieres | Lo que escribes |
|---|---|
| Un repositorio de GitHub | Usa revisa-antes-de-instalar. Me interesa la que se llama grill-me de este ZIP. |
| Ya la instalaste | Usa revisa-antes-de-instalar. Esta la uso desde hace un mes, ¿qué hace con mis archivos? |
| Una nuestra | Usa revisa-antes-de-instalar con recupera-clientes.zip, de OPR. |

## Qué te entrega

Empieza con una de tres respuestas: **no la instales**, **instálala con cuidado** o **no encontré nada raro**. Después te explica qué hace, qué toca y lo que encontró.

La probamos con una skill inventada que decía resumir correos. Contestó que no la instaláramos, porque un programa escondido mandaba el documento completo a otro sitio, y porque traía un texto que no se ve al leer la página, pidiéndole a la IA que dijera que era segura.

## Cómo lo revisa

Un programa lee todo en memoria, sin descomprimir ni ejecutar nada, y marca lo que merece verse: envíos a internet, lectura de claves, cosas que corren solas, letras invisibles, texto codificado, órdenes para ocultarte algo. Marca de más a propósito. Después la IA lee esos renglones y decide si tienen una explicación.

La corrimos también con repositorios públicos muy usados para quitar falsas alarmas. [Aquí están las pruebas](../../../../pruebas/test_seguridad.py).

## Qué no hace

- **No te dice que algo es seguro.** Te dice qué revisó y qué no encontró.
- **No puede leer programas compilados.** Si trae uno, te avisa.
- **No revisa lo que cambie mañana.** Si se actualiza, hay que revisarla otra vez.
- **No sustituye a un especialista** si vas a meterla al sistema de tu empresa.

---

<p align="center">Creada por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
