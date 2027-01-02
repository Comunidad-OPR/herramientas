#!/usr/bin/env python3
"""Arma el manual de marca (un solo HTML, con letras y dibujos adentro) desde un marca.json.

Uso: python3 manual.py marca.json --salida manual.html
Los campos están en references/manual-de-marca.md. Las rutas son relativas a la carpeta del JSON.
La estructura es fija para que no falte nada; color, letra, orden, ritmo y dibujos salen de cada marca.
"""
import argparse
import base64
import html
import json
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
TIPOS = {".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".otf": "font/otf",
         ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}
SECCIONES = ["concepto", "voz", "logo", "construccion", "usos", "color", "letra", "patron",
             "fotos", "aplicaciones", "archivos"]


class Falta(Exception):
    pass


def e(s):
    return html.escape(str(s))


def data_uri(ruta):
    return f"data:{TIPOS[ruta.suffix.lower()]};base64,{base64.b64encode(ruta.read_bytes()).decode()}"


class Manual:
    def __init__(self, m, base):
        self.m, self.base, self.n = m, base, 0

    def pide(self, clave, donde=None):
        v = (self.m if donde is None else donde).get(clave)
        if v in (None, "", [], {}):
            raise Falta(f'En marca.json falta "{clave}".')
        return v

    def ruta(self, nombre):
        r = (self.base / nombre).resolve()
        if not r.is_file():
            raise Falta(f"No encontré el archivo {nombre}.")
        return r

    def dibujo(self, nombre, alt=""):
        """SVG metido en la página (así sus letras usan las fuentes); PNG o JPG como imagen."""
        r = self.ruta(nombre)
        if r.suffix.lower() != ".svg":
            return f'<img src="{data_uri(r)}" alt="{e(alt)}">'
        s = r.read_text(encoding="utf-8")
        s = s[s.index("<svg"):]
        if re.search(r"<script|\son\w+\s*=|javascript:", s, re.I):
            raise Falta(f"{nombre} trae código; un logo no lo necesita.")
        self.n += 1
        p = f"s{self.n}-"
        s = re.sub(r'\bid="([^"]+)"', lambda x: f'id="{p}{x[1]}"', s)
        s = re.sub(r"url\(#([^)]+)\)", lambda x: f"url(#{p}{x[1]})", s)
        s = re.sub(r'href="#([^"]+)"', lambda x: f'href="#{p}{x[1]}"', s)
        cab = s[:s.index(">") + 1]
        nueva = re.sub(r'\s(width|height)="[^"]*"', "", cab)
        if "viewBox" not in nueva:
            raise Falta(f"{nombre} necesita viewBox para poder ajustarse.")
        return s.replace(cab, nueva[:-1] + f' role="img" aria-label="{e(alt)}">', 1)

    # Letras
    def letras(self):
        css, cargas, familias = "", "", []
        for papel in ("titulo", "texto"):
            f = self.pide(papel, self.pide("letra"))
            fam = self.pide("familia", f)
            familias.append(fam)
            if f.get("archivo"):
                uri = data_uri(self.ruta(f["archivo"]))
                css += f'@font-face{{font-family:"{fam}";src:url({uri});font-weight:100 900}}'
            elif fam == "Archivo":
                uri = data_uri(ASSETS / "archivo-wdth.woff2")
                css += f'@font-face{{font-family:"Archivo";src:url({uri}) format("woff2");font-weight:100 900;font-stretch:62% 125%}}'
            else:
                q = fam.replace(" ", "+")
                pesos = sorted({int(f.get("peso", 400)), 400, 700})
                cargas += (f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={e(q)}'
                           f':wght@{";".join(map(str, pesos))}&display=block">')
        return css, cargas, familias

    def estilo_letra(self, papel):
        f = self.m["letra"][papel]
        return (f'font-family:&quot;{e(f["familia"])}&quot;;font-weight:{int(f.get("peso", 400))};'
                f'font-stretch:{int(f.get("ancho", 100))}%')

    # Secciones
    def concepto(self):
        return (f'<h2>La idea</h2><p class="grande">{e(self.pide("concepto"))}</p>'
                f'<p>{e(self.pide("quienes"))}</p>')

    def voz(self):
        v = self.pide("voz")
        col = lambda t, k: f"<div><h3>{t}</h3><ul>" + "".join(f"<li>{e(x)}</li>" for x in self.pide(k, v)) + "</ul></div>"
        nota = f'<p class="nota">{e(v["nota"])}</p>' if v.get("nota") else ""
        return f'<h2>Cómo hablamos</h2><div class="fila">{col("Así sí", "si")}{col("Así no", "no")}</div>{nota}'

    def logo(self):
        logos = self.pide("logos")
        nombres = {"principal": "Principal", "horizontal": "Horizontal", "reducido": "Reducido",
                   "negro": "Una tinta", "blanco": "Sobre fondo oscuro", "simbolo": "Foto de perfil"}
        for k in ("principal", "reducido", "negro", "blanco", "simbolo"):
            self.pide(k, logos)
        claro, oscuro = self.color("fondo"), self.color("tinta")
        celdas = ""
        for k, t in nombres.items():
            if k not in logos:
                continue
            fondo = oscuro if k == "blanco" else claro
            celdas += f'<figure class="celda"><div class="caja" style="background:{fondo}">{self.dibujo(logos[k], t)}</div><figcaption>{t}</figcaption></figure>'
        return f'<h2>El logotipo</h2><div class="rejilla">{celdas}</div>'

    def construccion(self):
        logo = self.dibujo(self.m["logos"]["principal"], "Logotipo con su espacio libre")
        return (f'<h2>Espacio y tamaño</h2><div class="libre"><span class="x arriba">X</span><span class="x izq">X</span>'
                f'<div class="marco">{logo}</div></div>'
                f'<p><b>Espacio libre (X):</b> {e(self.pide("espacio_libre"))}</p>'
                f'<p><b>Tamaño mínimo:</b> {e(self.pide("tamano_min"))}</p>')

    def usos(self):
        logo = self.m["logos"]["principal"]
        casos = [("No lo estires", "transform:scaleX(1.5) scaleY(.7)", ""),
                 ("No le cambies el color", "filter:hue-rotate(140deg) saturate(2)", ""),
                 ("No le pongas sombra", "filter:drop-shadow(8px 8px 4px rgba(0,0,0,.6))", ""),
                 ("No lo pongas donde no se lea", "opacity:.55", "ruido")]
        celdas = "".join(
            f'<figure class="celda"><div class="caja mal {c}" style="background-color:{self.color("fondo")}">'
            f'<div style="{s}">{self.dibujo(logo, t)}</div></div><figcaption>{t}</figcaption></figure>'
            for t, s, c in casos)
        return f'<h2>Lo que no se hace</h2><div class="rejilla dos">{celdas}</div>'

    def color(self, papel):
        for c in self.pide("colores"):
            if c.get("papel") == papel:
                return self.hex(c)
        raise Falta(f'Falta un color con "papel": "{papel}".')

    def hex(self, c):
        h = self.pide("hex", c)
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", h):
            raise Falta(f"Color mal escrito: {h} (va como #AABBCC).")
        return h.upper()

    def sobre(self, h):
        """Tinta o fondo, la que se lea mejor sobre ese color."""
        def lum(x):
            c = [int(x[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
        razon = lambda a, b: (max(lum(a), lum(b)) + 0.05) / (min(lum(a), lum(b)) + 0.05)
        return max((self.color("tinta"), self.color("fondo"), "#FFFFFF", "#000000"),
                   key=lambda t: (razon(t, h) >= 4.5, razon(t, h) if razon(t, h) < 4.5 else 0))

    def color_seccion(self):
        muestras, barra = "", ""
        for c in self.pide("colores"):
            h = self.hex(c)
            rgb = ", ".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))
            muestras += (f'<div class="muestra" style="background:{h};color:{self.sobre(h)}"><b>{e(self.pide("nombre", c))}</b>'
                         f'<span>{h}</span><span>RGB {rgb}</span><span>{e(self.pide("uso", c))}</span></div>')
            barra += f'<i style="background:{h};flex:{float(self.pide("parte", c))}"></i>'
        lee = "".join(f"<li>{e(x)}</li>" for x in self.pide("se_lee"))
        return (f'<h2>Color</h2><div class="muestras">{muestras}</div><p>Cuánto de cada uno:</p><div class="barra">{barra}</div>'
                f'<h3>Qué se lee</h3><ul>{lee}</ul><p class="nota">Para imprenta, pide una prueba y confirma el CMYK con tu impresor.</p>')

    def letra(self):
        filas = ""
        for n in self.pide("escala"):
            papel = "titulo" if n.get("letra", "texto") == "titulo" else "texto"
            filas += (f'<div class="escala"><small>{e(self.pide("uso", n))} · {int(self.pide("tam", n))} px</small>'
                      f'<div style="{self.estilo_letra(papel)};font-size:{int(n["tam"])}px">{e(self.pide("ejemplo", n))}</div></div>')
        l = self.m["letra"]
        return (f'<h2>Letra</h2>{filas}<p><b>{e(l["titulo"]["familia"])}</b> para títulos y <b>{e(l["texto"]["familia"])}</b> '
                f'para texto. Licencia abierta (OFL), gratis en fonts.google.com.</p>')

    def patron(self):
        p = self.pide("patron")
        svg = self.ruta(self.pide("archivo", p)).read_text(encoding="utf-8")
        if "preserveAspectRatio" not in svg:
            svg = svg.replace("<svg", '<svg preserveAspectRatio="none"', 1)
        uri = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
        return (f'<h2>{e(self.pide("nombre", p))}</h2><div class="patron" style="background-image:url({uri});'
                f'background-size:{int(p.get("ancho", 240))}px;background-repeat:round"></div><p>{e(self.pide("uso", p))}</p>')

    def fotos(self):
        celdas = "".join(
            f'<figure class="celda"><div class="caja">{self.dibujo(self.pide("dibujo", f), self.pide("titulo", f))}</div>'
            f'<figcaption><b>{e(f["titulo"])}.</b> {e(self.pide("como", f))}'
            f'{" Dibujo guía: falta la foto real." if f["dibujo"].lower().endswith(".svg") else ""}</figcaption></figure>'
            for f in self.pide("fotos"))
        return f'<h2>Fotos</h2><div class="rejilla dos">{celdas}</div>'

    def aplicaciones(self):
        piezas = "".join(
            f'<figure class="pieza" style="flex:{float(a.get("ancho", 1))} 1 {int(320 * float(a.get("ancho", 1)))}px">'
            f'<div class="hoja">{self.dibujo(self.pide("archivo", a), self.pide("nombre", a))}</div>'
            f'<figcaption><b>{e(a["nombre"])}.</b> {e(a.get("nota", ""))}</figcaption></figure>'
            for a in self.pide("aplicaciones"))
        return f'<h2>En tus cosas</h2><div class="piezas">{piezas}</div>'

    def archivos(self):
        filas = "".join(f"<tr><th>{e(a)}</th><td>{e(p)}</td></tr>" for a, p in self.pide("archivos"))
        return f'<h2>Tus archivos</h2><table>{filas}</table>'

    def portada(self):
        tipo = self.m.get("apertura", "simbolo")
        logos = self.m["logos"]
        if tipo == "foto":
            foto = data_uri(self.ruta(self.pide("apertura_archivo")))
            logo = self.dibujo(logos["blanco"], self.pide("negocio"))
            return (f'<header class="foto" style="background-image:linear-gradient(90deg,rgba(10,11,13,.92),rgba(10,11,13,.55) 45%,rgba(10,11,13,0) 75%),url({foto})">'
                    f'<div class="marca">{logo}</div><div><h1>Manual<br>de marca</h1><p class="grande">{e(self.pide("lema"))}</p></div></header>')
        pieza = self.dibujo(self.pide("apertura_archivo") if tipo == "pieza" else
                            logos["blanco" if self.oscuro(self.color("principal")) else "negro"] if tipo == "lona" else
                            logos["simbolo"], self.pide("negocio"))
        return (f'<header class="{e(tipo)}"><div class="pieza-portada">{pieza}</div><div><h1>{e(self.m["negocio"])}</h1>'
                f'<p class="grande">{e(self.pide("lema"))}</p><p>Manual de marca</p></div></header>')

    def oscuro(self, h):
        return self.sobre(h) in ("#FFFFFF",) or self.sobre(h) == self.color("fondo")

    def pagina(self):
        self.pide("logos")
        css, cargas, familias = self.letras()
        orden = self.m.get("orden") or SECCIONES
        faltan = [s for s in SECCIONES if s not in orden]
        if faltan or set(orden) - set(SECCIONES):
            raise Falta(f'"orden" debe traer estas secciones, una vez cada una: {", ".join(SECCIONES)}.')
        ritmo = self.m.get("ritmo") or ["fondo", "tinta", "fondo", "principal"]
        cuerpo = self.portada()
        for i, s in enumerate(orden):
            papel = ritmo[i % len(ritmo)]
            fondo = self.color(papel)
            if s in ("logo", "construccion", "usos", "patron", "aplicaciones"):  # el logo no cambia de fondo
                fondo = self.color("fondo")
            fn = self.color_seccion if s == "color" else getattr(self, s)
            cuerpo += f'<section class="s-{s}" style="background:{fondo};color:{self.sobre(fondo)}">{fn()}</section>'
        raiz = (f':root{{--fondo:{self.color("fondo")};--tinta:{self.color("tinta")};'
                f'--principal:{self.color("principal")};--sobre-principal:{self.sobre(self.color("principal"))}}}')
        meta = html.escape(json.dumps(familias), quote=True)
        revisar = (Path(__file__).parent / "revisa.js").read_text(encoding="utf-8")
        t = f'font-family:"{familias[0]}";font-weight:{int(self.m["letra"]["titulo"].get("peso", 800))};font-stretch:{int(self.m["letra"]["titulo"].get("ancho", 100))}%'
        x = f'font-family:"{familias[1]}"'
        return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(self.m["negocio"])}: manual de marca</title>{cargas}
<style>{css}{raiz}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{{x};font-size:17px;line-height:1.5;max-width:1100px;margin:0 auto;background:var(--fondo);color:var(--tinta);overflow-wrap:break-word}}
h1,h2{{{t};line-height:1.05}} h1{{font-size:clamp(40px,8vw,84px)}} h2{{font-size:clamp(28px,5vw,46px);margin-bottom:24px}}
h3{{font-size:19px;margin:18px 0 6px}} p{{margin:10px 0;max-width:62ch}} ul{{padding-left:20px}} .grande{{font-size:clamp(20px,3vw,30px);line-height:1.25}}
.nota{{font-size:16px}} section,header{{padding:clamp(24px,5vw,64px)}}
header{{display:flex;flex-wrap:wrap;gap:32px;align-items:center;background:var(--principal);color:var(--sobre-principal)}}
header>div{{flex:1 1 300px;min-width:0}} header:not(.lona) .pieza-portada{{background:var(--fondo);padding:32px}}
header.lona{{flex-direction:column;align-items:stretch;text-align:center}} header.lona>div{{flex:none}} header.lona p{{margin-inline:auto}} header.lona .pieza-portada svg,header.lona .pieza-portada img{{width:min(100%,640px);height:auto;max-height:none;margin:0 auto;flex:none}}
header.foto{{flex-direction:column;align-items:flex-start;justify-content:space-between;min-height:clamp(440px,62vw,680px);background-size:cover;background-position:center 20%;color:#fff}} header.foto>div{{flex:none}} header.foto .marca{{width:min(280px,60%)}} header.foto h1{{font-size:clamp(52px,10vw,120px);line-height:.92}}
svg,img{{max-width:100%;height:auto;display:block}} .pieza-portada svg,.pieza-portada img{{width:100%;max-height:420px}}
.fila{{display:flex;flex-wrap:wrap;gap:32px}} .fila>div{{flex:1 1 300px}}
figure{{min-width:0}} figcaption{{font-size:16px;margin-top:8px}}
.rejilla{{display:flex;flex-wrap:wrap;gap:16px}} .celda{{flex:1 1 280px;display:flex;flex-direction:column}} .rejilla.dos .celda{{flex-basis:40%;min-width:240px}}
.caja{{flex:1;min-height:190px;display:flex;align-items:center;justify-content:center;padding:28px;border:1px solid color-mix(in srgb,currentColor 25%,transparent);overflow:hidden}}
.caja>svg,.caja>img,.caja>div>svg,.caja>div>img{{width:100%;max-height:170px}} .caja>div{{width:60%}}
.mal{{position:relative;color:var(--tinta)}} .mal::after{{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - 2px),#C0261B 50%,transparent calc(50% + 2px))}}
.mal.ruido{{background-image:repeating-linear-gradient(45deg,var(--principal) 0 14px,var(--tinta) 14px 28px)}}
.libre{{position:relative;padding:56px;border:2px dashed color-mix(in srgb,currentColor 45%,transparent);max-width:640px}}
.marco{{border:1px dashed color-mix(in srgb,currentColor 45%,transparent)}} .marco>svg,.marco>img{{width:100%;max-height:300px}}
.x{{position:absolute;font-weight:700;font-size:15px}} .x.arriba{{top:16px;left:50%}} .x.izq{{left:22px;top:50%}}
.muestras{{display:flex;flex-wrap:wrap;gap:12px}} .muestra{{flex:1 1 150px;display:flex;flex-direction:column;justify-content:flex-end;min-height:320px;padding:16px;font-size:14px;border:1px solid color-mix(in srgb,currentColor 25%,transparent)}}
.muestra b{{font-size:18px}} .barra{{display:flex;height:36px;border:1px solid color-mix(in srgb,currentColor 35%,transparent)}}
.escala{{margin-bottom:22px;border-bottom:1px solid color-mix(in srgb,currentColor 25%,transparent);padding-bottom:12px}} .escala div{{line-height:1.15}}
.patron{{height:180px;border:1px solid color-mix(in srgb,currentColor 25%,transparent)}}
.piezas{{display:flex;flex-wrap:wrap;gap:24px;align-items:flex-end}} .pieza{{max-width:100%}} .hoja{{border:1px solid color-mix(in srgb,currentColor 25%,transparent)}} .hoja>svg,.hoja>img{{width:100%}}
table{{border-collapse:collapse;width:100%}} th,td{{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-bottom:1px solid color-mix(in srgb,currentColor 25%,transparent)}}
</style></head><body data-letras="{meta}">{cuerpo}<script>{revisar}</script></body></html>"""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("marca", type=Path)
    p.add_argument("--salida", type=Path, required=True)
    a = p.parse_args()
    try:
        m = json.loads(a.marca.read_text(encoding="utf-8"))
        a.salida.write_text(Manual(m, a.marca.resolve().parent).pagina(), encoding="utf-8")
    except (Falta, OSError, ValueError, KeyError, TypeError) as x:
        print(f"No se armó el manual: {x}")
        return 1
    print(f"Manual armado en {a.salida}. Falta revisarlo: python3 revisa_pagina.py {a.salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
