#!/usr/bin/env python3
"""Abre un HTML en un navegador sin ventana y revisa letras, textos cortados o encimados y cosas fuera de la página.

Uso: python3 revisa_pagina.py manual.html [--ancho 1100 --alto 900] [--foto manual.png]
Revisa al ancho pedido y angosto como celular (500 px), salvo que el ancho sea fijo con --solo.
Termina con 0 si no halló fallas, 1 si halló, 2 si no hay navegador (entonces dilo y pide revisarlo a ojo).
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MAC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def con_playwright(pagina, ancho, alto, foto):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        try:
            w = b.new_page(viewport={"width": ancho, "height": alto})
            w.goto(pagina.as_uri())
            w.wait_for_function("document.documentElement.dataset.revision !== undefined", timeout=20000)
            if foto:
                w.screenshot(path=str(foto), full_page=True)
            return json.loads(w.evaluate("document.documentElement.dataset.revision"))
        finally:
            b.close()


def con_chrome(pagina, ancho, alto, foto):
    exe = next((x for x in (shutil.which("chromium"), shutil.which("chromium-browser"), shutil.which("google-chrome"),
                            MAC if Path(MAC).exists() else None) if x), None)
    if not exe:
        return None
    base = [exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={ancho},{alto}",
            "--virtual-time-budget=9000", "--allow-file-access-from-files"]
    dom = subprocess.run(base + ["--dump-dom", pagina.as_uri()], capture_output=True, text=True, timeout=60).stdout
    m = re.search(r'<html[^>]*\sdata-revision="([^"]*)"', dom)
    if foto:
        h = re.search(r'<html[^>]*\sdata-alto="(\d+)"', dom)
        largo = [x for x in base if not x.startswith("--window-size")] + [f"--window-size={ancho},{h[1] if h else alto}"]
        subprocess.run(largo + [f"--screenshot={foto}", pagina.as_uri()], capture_output=True, timeout=60)
    return json.loads(html.unescape(m[1])) if m else None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archivo", type=Path)
    p.add_argument("--ancho", type=int, default=1100)
    p.add_argument("--alto", type=int, default=900)
    p.add_argument("--foto", type=Path)
    p.add_argument("--solo", action="store_true", help="la pieza tiene tamaño fijo: no revisar en celular")
    a = p.parse_args()
    t = a.archivo.read_text(encoding="utf-8")
    js = (AQUI / "revisa.js").read_text(encoding="utf-8")
    if js not in t:
        t = t.replace("</body>", f"<script>{js}</script></body>") if "</body>" in t else t + f"<script>{js}</script>"
    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=a.archivo.resolve().parent, encoding="utf-8") as copia:
        copia.write(t)
        copia.flush()
        pagina, total = Path(copia.name), []
        medidas = [("", a.ancho, a.alto, a.foto)] + ([] if a.solo else [("En celular: ", 500, 900, None)])
        for prefijo, ancho, alto, foto in medidas:
            r = None
            for motor in (con_playwright, con_chrome):
                try:
                    r = motor(pagina, ancho, alto, foto.resolve() if foto else None)
                except Exception:
                    r = None
                if r is not None:
                    break
            if r is None:
                print("No hay navegador para revisarlo aquí. Dile a la persona que lo abra y lo revise en su celular.")
                return 2
            total += [prefijo + x for x in r]
    for x in total:
        print("FALLA:", x)
    print("Sin fallas de letra, cortes ni encimados." if not total else f"{len(total)} fallas. Corrige y vuelve a revisar.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
