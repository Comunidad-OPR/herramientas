#!/usr/bin/env python3
"""Revisa si un texto se lee sobre su fondo y propone el tono más cercano que sí se lee.

Hecho por OPR Solutions, licencia MIT. Uso: contraste.py "#C9A55C/#FFFFFF" "#121316/#F0EEEC"
"""
import colorsys
import json
import re
import sys


def rgb(h):
    h = h.strip().lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"No es un color: {h}. Escríbelo como #376179.")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luz(c):
    a, b, d = (x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
    return 0.2126 * a + 0.7152 * b + 0.0722 * d


def razon(a, b):
    x, y = sorted((luz(a), luz(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def ajusta(letra, fondo, meta):
    """Mueve solo la claridad, para que siga siendo el mismo color."""
    h, l, s = colorsys.rgb_to_hls(*letra)
    for paso in range(1, 101):
        for signo in (1, -1):
            n = l + signo * paso / 100
            if 0 <= n <= 1:
                hexa = "#" + "".join(f"{round(x * 255):02X}" for x in colorsys.hls_to_rgb(h, n, s))
                if razon(rgb(hexa), fondo) >= meta:
                    return hexa
    return None


def main(pares):
    salida = []
    for p in pares:
        if p.count("/") != 1:
            raise ValueError(f'Faltan dos colores en "{p}". Escríbelos como "#121316/#F0EEEC".')
        letra, fondo = p.split("/")
        a, b = rgb(letra), rgb(fondo)
        r = int(razon(a, b) * 100) / 100
        d = {"letra": letra.strip().upper(), "fondo": fondo.strip().upper(), "contraste": r,
             "sirve_para": "cualquier texto" if r >= 4.5 else "solo títulos grandes" if r >= 3 else "no para texto"}
        if r < 4.5:
            d["letra_que_si_se_lee"] = ajusta(a, b, 4.5)
        salida.append(d)
    return salida


if __name__ == "__main__":
    try:
        if len(sys.argv) < 2:
            raise ValueError('Escribe los colores como "letra/fondo".')
        print(json.dumps(main(sys.argv[1:]), ensure_ascii=False, indent=1))
    except ValueError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)
