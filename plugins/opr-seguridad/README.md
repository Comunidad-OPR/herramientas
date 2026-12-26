<p align="center">
  <img src="../../arte/opr-seguridad.png" width="100%" alt="Seguridad de tu negocio. Lo que hay que ver antes de compartir, instalar o pagar.">
</p>

<p align="center">
  <a href="https://github.com/Comunidad-OPR/herramientas/releases/latest/download/opr-seguridad.zip"><img src="https://img.shields.io/badge/Descargar-ZIP-376179?style=for-the-badge&labelColor=0E0E0F" alt="Descargar el ZIP"></a>
  <img src="https://img.shields.io/badge/Licencia-MIT-376179?style=for-the-badge&labelColor=0E0E0F" alt="Licencia MIT">
</p>

<p align="center"><b>Un plugin con 3 skills y 2 agentes.</b><br>Lo que hay que ver antes de compartir, instalar o pagar.</p>

Un plugin es un paquete: lo instalas una vez y te llega todo junto. Este también trae 2 programas que buscan y tapan datos, sin conectarse a internet.

## Qué trae

| Skill | Para qué sirve | Descarga |
|---|---|---|
| [**Tapa tus datos**](skills/tapa-tus-datos) | Una copia de tu archivo sin los datos personales de tus clientes | [ZIP](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/tapa-tus-datos.zip) |
| [**Revisa antes de instalar**](skills/revisa-antes-de-instalar) | Qué hace de verdad una skill o un plugin que te bajaste | [ZIP](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/revisa-antes-de-instalar.zip) |
| [**Prueba tu agente**](skills/prueba-tu-agente) | Qué preguntarle a un bot antes de pagarlo, y cómo calificarlo | [ZIP](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/prueba-tu-agente.zip) |

| Agente | Qué hace | Cómo se lo pides |
|---|---|---|
| [**guardian**](agents/guardian.md) | Revisa una carpeta antes de que la compartas: contraseñas, datos personales, hojas ocultas | Usa el agente guardian. Le voy a mandar esta carpeta a una agencia, ¿puedo? |
| [**revisor**](agents/revisor.md) | Revisa con ojos nuevos una cotización o un documento antes de mandarlo, y rehace las cuentas | Usa el agente revisor con esta cotización, y compárala con mi lista de precios. |

## Instálalo

1. Descarga [**opr-seguridad.zip**](https://github.com/Comunidad-OPR/herramientas/releases/latest/download/opr-seguridad.zip) y no lo descomprimas.
2. En Claude abre **Plugins**, luego **Add** y **Upload plugin**, y sube el ZIP.
3. Escribe `/` para ver las skills que llegaron.

En Claude Code: `/plugin marketplace add Comunidad-OPR/herramientas` y luego `/plugin install opr-seguridad@opr-solutions`.

**Las skills** se usan en el chat de Claude. **Los agentes** solo trabajan en Claude Cowork o Claude Code; Claude Code pide un plan de paga.

[Ver todas las skills de OPR](../../README.md)

---

<p align="center">Creado por <a href="https://oprsolutions.mx">OPR Solutions</a> para su comunidad · <a href="https://instagram.com/soyoswaldoopr">@soyoswaldoopr</a><br>Tecnología clara para crecer.</p>
