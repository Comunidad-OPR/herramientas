<p align="center">
  <img src="../../../../arte/contesta-clientes.png" width="100%" alt="Contesta clientes. Mensajes, quejas y reseñas, sin inventar lo que no sabe. A la derecha, la respuesta a un regateo de ejemplo.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/contesta-clientes.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Claude-plan_gratis-376179?style=for-the-badge&labelColor=0E0E0F" alt="Pensada para el plan gratis de Claude">
  <img src="https://img.shields.io/badge/ChatGPT-sube_el_ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="En ChatGPT se usa subiendo el ZIP al chat">
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Pegas lo que te escribió un cliente y te propone qué contestar, con tu información, y te avisa qué dato falta en lugar de inventarlo.</b></p>

<p align="center"><a href="#instálala">Instálala</a> · <a href="#úsala">Úsala</a> · <a href="#qué-te-entrega">Qué te entrega</a> · <a href="#cómo-contesta">Cómo contesta</a> · <a href="#qué-no-hace">Qué no hace</a></p>

Una respuesta con un precio inventado o una promesa que no puedes cumplir cuesta más que tardarte en contestar. Y una mala reseña, contestada con coraje, se queda ahí para todos los que todavía no te conocen.

## Instálala

No necesitas saber programar.

1. Descarga [**contesta-clientes.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/contesta-clientes.zip) y no lo descomprimas.
2. Entra a [claude.ai](https://claude.ai) desde tu computadora. En **Settings > Capabilities**, revisa que esté prendido **Code execution and file creation**.
3. En la barra de la izquierda abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP. Si todavía te aparece **Customize**, entra ahí a **Skills**, toca **+**, **Create skill** y **Upload a skill**.

**¿Usas ChatGPT?** No hace falta instalarla. Sube el ZIP a un chat nuevo junto con tus archivos y escribe: *"Abre este ZIP, lee SKILL.md y sigue sus instrucciones"*, y después lo que necesitas. La probamos así en el plan Go el 26 de diciembre de 2026 y funcionó.

## Úsala

Abre un chat, pega el mensaje y escribe:

> Usa la skill contesta-clientes. Me escribieron esto, ¿qué contesto?

También puedes escribir `/`, escoger **contesta-clientes** de la lista y agregar lo que necesitas.

Mejora mucho si subes tu ficha de [conoce-tu-negocio](../conoce-tu-negocio) y tu hoja de voz de [suena-a-ti](../suena-a-ti).

| Lo que quieres | Lo que escribes |
|---|---|
| Una mala reseña | Usa contesta-clientes. Me dejaron esta reseña. Lo que pasó fue esto y ya cambiamos esto otro. |
| Un regateo | Usa contesta-clientes. Vale 950 y me ofrecen 800 por dos. No doy descuento. |
| Un audio larguísimo | Usa contesta-clientes. Esta es la transcripción del audio, sácame el pedido y qué le pregunto. |
| Preguntas que se repiten | Usa contesta-clientes. Con estos mensajes hazme las respuestas que más uso. |

## Qué te entrega

La respuesta lista para copiar y, aparte, lo que hay que confirmar antes de mandarla:

> En 800 no te lo puedo dejar, está en 950. Las dos piezas te salen en 1,900. ¿Te interesan?

**Antes de mandarla:** ¿sí haces algún precio por dos?

En una reseña mala le da la razón en lo que la tiene, dice qué cambiaste y sigue en privado. No nombra a tu empleado, no pone datos de la persona y no ofrece nada para que la borre, porque Google no lo permite.

## Cómo contesta

Primero contesta lo que preguntaron y luego propone un solo siguiente paso. Lo que no viene en tu información lo deja marcado: `[confirma: ¿hay lugar el sábado?]`. Si el mensaje habla de una alergia, una lesión, una amenaza o una demanda, te dice que lo atiendas tú y por teléfono.

## Qué no hace

- **No manda nada.** Tú lees, ajustas y mandas.
- **No contesta sola las 24 horas.** Para eso es un agente, y antes de pagar uno conviene [probarlo](../../../opr-seguridad/skills/prueba-tu-agente).
- **No escribe reseñas falsas** ni presiona para que borren una.

---

<p align="center">Creada por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
