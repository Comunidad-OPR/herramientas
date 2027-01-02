#!/usr/bin/env python3
"""Manual de marca en láminas de presentación (1600 × 1000 cada una), con las fotos del negocio.

Uso: python3 libro.py libro.json --salida libro.html
Los campos están en references/manual-de-marca.md. Las rutas son relativas a la carpeta del JSON.
Las láminas salen apiladas en un solo HTML. Los textos sobre color escogen solos tinta clara u oscura.
"""
import argparse
import html
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual import Falta, Manual, data_uri  # noqa: E402

W, H = 1600, 1000


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def razon(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def box(x, y, w, h, cuerpo="", estilo=""):
    return f'<div class="p" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{estilo}">{cuerpo}</div>'


def t(x, y, texto, tam, color, extra=""):
    return (f'<div class="p c" style="left:{x}px;top:{y}px;font-size:{tam}px;color:{color};{extra}">'
            f'{texto}</div>')


def leer(x, y, texto, tam, color, extra=""):
    return (f'<div class="p" style="left:{x}px;top:{y}px;font-size:{tam}px;font-weight:500;line-height:1.5;'
            f'color:{color};{extra}">{texto}</div>')


def e(s):
    return html.escape(str(s))


def lineas(s):
    return "<br>".join(e(x) for x in str(s).split("\n"))


class Libro(Manual):
    def __init__(self, m, base):
        super().__init__(m, base)
        cols = self.pide("colores")
        if len(cols) != 4:
            raise Falta("libro.json lleva 4 colores en este orden: principal, oscuro, claro y apoyo.")
        self.cols = cols
        self.P, self.O, self.C, self.G = (c["hex"] for c in cols)

    def sobre(self, fondo):
        """Tinta que mejor se lee sobre un color: la clara u oscura de la marca, o blanco o negro."""
        mejor = max((self.C, self.O), key=lambda c: razon(c, fondo))
        if razon(mejor, fondo) >= 4.5:
            return mejor
        return max(("#FFFFFF", "#000000"), key=lambda c: razon(c, fondo))

    def logo(self, clave, ancho, x=0, y=0, extra=""):
        svg = self.dibujo(self.pide(clave, self.pide("logos")), self.m["negocio"])
        return f'<div class="p" style="left:{x}px;top:{y}px;width:{ancho}px;{extra}">{svg}</div>'

    def foto(self, clave, x, y, w, h, filtro="none", requerida=True):
        f = self.pide("fotos").get(clave)
        if not f:
            if requerida:
                raise Falta(f'En "fotos" falta "{clave}".')
            return self.patron(x, y, w, h, self.O, self.P, 0.22)
        uri = data_uri(self.ruta(self.pide("archivo", f)))
        cx, cy, cw, ch = f.get("caja", [0, 0, w, h])
        img = (f'<img class="p" src="{uri}" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px;'
               f'object-position:{f.get("encuadre", "50% 50%")};filter:{filtro}">')
        return box(x, y, w, h, img, "overflow:hidden")

    def patron(self, x, y, w, h, fondo, trazo, opacidad, ancho=180):
        """El símbolo repetido, en una tinta."""
        svg = self.ruta(self.pide("simbolo_uno", self.pide("logos"))).read_text(encoding="utf-8")
        svg = svg[svg.index("<svg"):].replace("currentColor", trazo)
        cab = svg[:svg.index(">") + 1]
        vb = cab.split('viewBox="')[1].split('"')[0].split()
        dentro = svg[svg.index(">") + 1:svg.rindex("</svg>")]
        bw, bh = float(vb[2]), float(vb[3])
        tile = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{ancho * bh / bw}" '
                f'viewBox="{float(vb[0]) - bw * .12} {float(vb[1]) - bh * .12} {bw * 1.24} {bh * 1.24}" '
                f'opacity="{opacidad}" fill="none" color="{trazo}">{dentro}</svg>')
        return box(x, y, w, h, "", f"background:{fondo} url('data:image/svg+xml,{urllib.parse.quote(tile)}')")

    def sombra(self, x, y, w, h, grados):
        return box(x, y, w, h, "", f"background:linear-gradient({grados})")

    def etiqueta(self, texto, color, x=70, y=56):
        return t(x, y, e(texto), 28, color, "letter-spacing:4px")

    # Láminas
    def portada(self):
        return (self.foto("portada", 0, 0, W, H)
                + self.sombra(0, 0, W, H, f"90deg,{self.O}f2,{self.O}b0 38%,{self.O}00 66%")
                + self.logo("sobre_oscuro", 520, 80, 80)
                + t(80, 560, f'Manual<br><span style="color:{self.P}">de marca</span>', 150, "#fff")
                + box(0, 940, 700, 60, "", f"background:{self.P};clip-path:polygon(0 0,100% 0,96% 100%,0 100%)"))

    def color(self):
        marcos = [(960, 0, 640, 520, 200, 64), (960, 520, 400, 480, 120, 48), (1360, 520, 240, 290, 70, 38),
                  (1360, 810, 240, 190, 46, 30)]
        h = (self.foto("logo", 0, 0, 960, H)
             + self.sombra(0, 0, 960, H, f"180deg,{self.O}e6,{self.O}40 45%,{self.O}f2")
             + self.etiqueta("Logotipo y color", "#fff") + self.logo("sobre_oscuro", 640, 70, 760))
        for c, (x, y, w, alto, grande, chico) in zip(self.cols, marcos):
            tinta = self.sobre(c["hex"])
            cuerpo = (t(30, 24, e(c["nombre"]), chico, tinta)
                      + t(30, 30 + chico, e(c["hex"].upper()), 24, tinta)
                      + t(30, alto - grande - 24, f'{c["parte"]}%', grande, tinta))
            h += box(x, y, w, alto, cuerpo, f"background:{c['hex']}")
        return h

    def reglas(self):
        guia = ('<svg class="p" style="left:0;top:0" width="760" height="520" fill="none" stroke="#ffffff66" '
                'stroke-dasharray="6 8" stroke-width="2"><rect x="60" y="110" width="640" height="300"/>'
                f'<rect x="140" y="190" width="480" height="140" stroke="{self.P}"/></svg>')
        guia += self.logo("sobre_oscuro", 460, 150, 0, "top:260px;transform:translateY(-50%)")
        guia += "".join(t(x, y, "X", 40, self.P) for x, y in ((366, 128), (366, 350), (90, 238), (652, 238)))
        h = (self.patron(0, 0, W, H, self.O, "#ffffff", 0.045, 150) + self.etiqueta("Construcción y área libre", "#fff")
             + box(60, 190, 760, 520, guia)
             + leer(120, 740, lineas(self.pide("espacio")), 28, "#fff")
             + self.etiqueta("Usos incorrectos", "#fff", 880, 56))
        malos = [("No estirar", "transform:scale(1,.6)", self.O), ("No girar", "transform:rotate(-14deg)", self.O),
                 ("No cambiar colores", "filter:hue-rotate(160deg) saturate(2)", self.O),
                 ("No sobre foto clara", "", None)]
        for i, (nombre, estilo, fondo) in enumerate(malos):
            cuerpo = "" if fondo else self.foto("clara", 0, 0, 300, 300, requerida=False)
            cuerpo += box(18, 90, 264, 120, self.logo("sobre_oscuro", 264), f"display:flex;align-items:center;{estilo}")
            cuerpo += ('<svg class="p" style="left:0;top:0" width="300" height="300"><path d="M20 20L280 280" '
                       'stroke="#ff3b30" stroke-width="5"/></svg>')
            cuerpo += t(12, 250, nombre, 26, "#fff", f"background:{self.O};padding:6px 10px")
            h += box(880 + (i % 2) * 330, 190 + (i // 2) * 330, 300, 300, cuerpo,
                     f"background:{fondo or self.C};box-shadow:0 20px 40px #0008;overflow:hidden")
        return h

    def letra(self):
        tit, tex = self.m["letra"]["titulo"], self.m["letra"]["texto"]
        h = (self.foto("letra", 0, 0, 800, H, requerida=False)
             + self.sombra(0, 0, 800, H, f"180deg,{self.O}00 45%,{self.O}f2")
             + self.etiqueta("Tipografía e iconos", "#fff", 880, 56)
             + t(880, 122, e(tit["familia"]), 76, "#fff", "white-space:nowrap")
             + t(880, 220, "Títulos", 34, self.P)
             + leer(880, 300, f'{e(tex["familia"])} para leer: ABCDEFGHIJKLMNÑOPQRSTUVWXYZ<br>'
                              'abcdefghijklmnñopqrstuvwxyz 0123456789', 22, "#fff", "width:660px")
             + t(60, 750, "Aa", 220, self.P if not self.m["fotos"].get("letra") else "#fff", "text-transform:none"))
        for i, (nombre, trazo) in enumerate(self.pide("iconos")[:6]):
            cuerpo = (f'<svg class="p" style="left:55px;top:34px" width="80" height="80" viewBox="0 0 24 24" '
                      f'fill="none" stroke="{self.P}" stroke-width="1.8" stroke-linejoin="round" '
                      f'stroke-linecap="round"><path d="{e(trazo)}"/></svg>'
                      + t(0, 134, e(nombre), 28, "#fff", "width:190px;text-align:center"))
            h += box(880 + (i % 3) * 220, 520 + (i // 3) * 220, 190, 190, cuerpo,
                     f"background:#ffffff10;border-top:4px solid {self.P}")
        return h

    def fotografia(self):
        regla, tinta = self.pide("foto_regla"), self.sobre(self.P)
        return (self.foto("principal", 0, 0, 900, H) + self.foto("detalle", 900, 0, 700, 500)
                + box(900, 500, 700, 500, t(80, 70, lineas(regla["titulo"]), 88, tinta)
                      + leer(80, 300, lineas(regla["texto"]), 27, tinta, "width:560px"), f"background:{self.P}")
                + t(38, 34, "FOTOGRAFÍA", 28, "#fff", f"letter-spacing:4px;background:{self.O};padding:8px 14px"))

    def aplicacion(self):
        a = self.pide("aplicacion")
        marcas = ""
        for mk in a.get("marcas", []):
            marcas += self.logo(mk["logo"], mk["ancho"], mk["x"], mk["y"],
                                f'mix-blend-mode:multiply;opacity:.84;transform:{mk.get("giro", "none")}')
        izq = self.foto("aplicacion", 0, 0, 900, H)
        izq = izq[:-len("</div>")] + marcas + "</div>"
        der = (t(80, 80, "APLICACIONES", 28, "#fff", "letter-spacing:4px")
               + self.logo("simbolo_sobre_oscuro", 190, 80, 220)
               + t(80, 380, lineas(a["titulo"]), 124, "#fff")
               + leer(80, 670, "<br>".join(e(x) for x in a["notas"]), 30, "#fff"))
        return izq + box(900, 0, 700, H, der, f"background:{self.O}") + box(894, 0, 12, H, "", f"background:{self.P}")

    def lona(self):
        pieza = data_uri(self.ruta(self.pide("pieza")))
        ojales = "".join(box(x, y, 22, 22, "", "border-radius:50%;background:#14181c;border:5px solid #b9bcc0")
                         for x, y in ((16, 16), (522, 16), (16, 690), (522, 690)))
        lona = box(140, 130, 560, 728, f'<img src="{pieza}" style="width:560px;height:700px;margin:14px 0">' + ojales,
                   f"background:{self.C};box-shadow:0 50px 70px #000c")
        tinta = self.sobre(self.P)
        clave = "sobre_principal"
        letrero = box(780, 250, 760, 400, self.logo(clave, 520, 50, 50)
                      + t(50, 210, lineas(self.pide("frase")), 80, tinta),
                      f"background:{self.P};box-shadow:0 40px 60px #000b;transform:rotate(-1deg)")
        return (self.foto("fondo", 0, 0, W, H, "blur(6px) brightness(.45) saturate(.8)")
                + lona + letrero + self.etiqueta("Lona y letrero", "#fff", 780, 150))

    def tarjetas(self):
        d = self.pide("tarjeta")

        def tarjeta(x, y, giro, cuerpo, fondo):
            return box(x, y, 660, 380, cuerpo, f"background:{fondo};transform:rotate({giro}deg);"
                                               "box-shadow:0 60px 70px #000b,0 14px 22px #0009")
        frente = self.logo("sobre_oscuro", 500, 54, 110) + leer(54, 290, e(d.get("zona", "")), 26, "#fff")
        tinta = self.O if razon(self.O, self.C) >= 4.5 else "#000000"
        reverso = t(54, 60, e(d["nombre"]), 60, tinta) + t(54, 135, e(d.get("puesto", "")), 28, tinta)
        if d.get("telefono"):  # sin teléfono no se imprime renglón
            col = self.P if razon(self.P, self.C) >= 3 else tinta
            reverso += t(54, 270, e(d["telefono"]), 56, col)
        reverso += self.logo("simbolo_sobre_claro", 100, 506, 260)
        return (self.patron(0, 0, W, H, self.P, self.O, 0.12, 200) + tarjeta(190, 150, -7, frente, self.O)
                + tarjeta(700, 440, 5, reverso, self.C) + self.etiqueta("Tarjetas", self.sobre(self.P)))

    def armar(self):
        self.pide("negocio")
        faces, cargas, _ = self.letras()
        laminas = [self.portada(), self.color(), self.reglas(), self.letra(), self.fotografia(),
                   self.aplicacion(), self.lona(), self.tarjetas()]
        cuerpo = "".join(box(0, i * H, W, H, s, "overflow:hidden") for i, s in enumerate(laminas))
        tit = self.m["letra"]["titulo"]["familia"]
        tex = self.m["letra"]["texto"]["familia"]
        return (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Manual de marca de '
                f'{e(self.m["negocio"])}</title>{cargas}<style>{faces}*{{margin:0;padding:0;box-sizing:border-box}}'
                f'body{{width:{W}px;height:{H * len(laminas)}px;overflow:hidden;background:{self.O};'
                f'font-family:"{tex}",sans-serif}}.p{{position:absolute}}.c{{font-family:"{tit}",sans-serif;'
                'text-transform:uppercase;font-weight:800;line-height:.95}img{display:block;object-fit:cover}'
                'svg[role=img]{display:block;width:100%;height:auto}</style><body>' + cuerpo + "</body></html>")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("json")
    ap.add_argument("--salida", default="libro.html")
    a = ap.parse_args()
    ruta = Path(a.json).resolve()
    try:
        libro = Libro(json.loads(ruta.read_text(encoding="utf-8")), ruta.parent)
        Path(a.salida).write_text(libro.armar(), encoding="utf-8")
    except (Falta, json.JSONDecodeError, KeyError) as err:
        sys.exit(f"No se armó: {err}")
    print(f"Listo: {a.salida} (8 láminas de {W} x {H})")


if __name__ == "__main__":
    main()
