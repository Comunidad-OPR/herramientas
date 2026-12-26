<p align="center">
  <img src="../../arte/opr-numeros.png" width="100%" alt="Números de tu negocio. Qué pedir, qué te deja cada cosa y qué revisar antes de firmar.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/opr-numeros.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Un plugin con 4 skills y 2 agentes.</b><br>Qué pedir, qué te deja cada cosa y qué revisar antes de firmar.</p>

Un plugin es un paquete: lo instalas una vez y te llega todo junto. Este también trae 5 programas que hacen las cuentas, sin conectarse a internet.

## Qué trae

| Skill | Para qué sirve | Descarga |
|---|---|---|
| [**Pide a tiempo**](skills/pide-a-tiempo) | Te dice qué pedir, cuánto y qué día, y qué mercancía ya no se vende | [ZIP](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/pide-a-tiempo.zip) |
| [**Cuánto te deja**](skills/cuanto-te-deja) | Descuentos, clientes, proveedores, anuncios, qué hacer primero y cuánto preparar | [ZIP](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/cuanto-te-deja.zip) |
| [**Antes de firmar**](skills/antes-de-firmar) | Compara la nota con tu pedido y saca de un contrato cómo te sales y cuánto cuesta | [ZIP](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/antes-de-firmar.zip) |
| [**Junta con acuerdos**](skills/junta-con-acuerdos) | Convierte tus notas en qué, quién y para cuándo, y pregunta lo que faltó | [ZIP](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/junta-con-acuerdos.zip) |

| Agente | Qué hace | Cómo se lo pides |
|---|---|---|
| [**comprador**](agents/comprador.md) | Junta tus ventas, tus existencias y los precios de tus proveedores, y te deja el pedido de cada uno con su mensaje | Usa el agente comprador y prepárame las compras de la semana con los archivos de esta carpeta. |
| [**corte-del-lunes**](agents/corte-del-lunes.md) | Lee los archivos de tu semana y te entrega una hoja: cómo cerró, qué cambió y las tres cosas que hay que atender | Usa el agente corte-del-lunes con esta carpeta. |

## Instálalo

1. Descarga [**opr-numeros.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/opr-numeros.zip) y no lo descomprimas.
2. En Claude abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP.
3. Escribe `/` para ver las skills que llegaron.

En Claude Code: `/plugin marketplace add Comunidad-OPR/herramientas` y luego `/plugin install opr-numeros@opr-solutions`.

**Las skills** se usan en el chat de Claude. **Los agentes** solo trabajan en Claude Cowork o Claude Code; Claude Code pide un plan de paga.

[Ver todas las skills de OPR](../../README.md)

---

<p align="center">Creado por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
