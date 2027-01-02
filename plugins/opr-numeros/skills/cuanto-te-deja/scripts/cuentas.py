#!/usr/bin/env python3
"""Cinco cuentas de un negocio: descuento, clientes, mezcla, proveedores y anuncio.

Hecho por OPR Solutions, licencia MIT. Las tablas pueden venir en Excel o CSV.
"""
import argparse
import math
import sys

from opr_datos import llano, PRODUCTO, Problema, cargar, correr, leer_total, numero


def r2(n):
    return round(n, 2)


def descuento(a):
    precio, costo = a.precio, a.costo
    if costo >= precio:
        raise Problema("El costo es igual o mayor que el precio, así que ya pierdes sin descuento.")
    antes, filas = precio - costo, []
    for d in a.descuento:
        if not 0 < d < 100:
            raise Problema("El descuento va entre 0 y 100.")
        nuevo = precio * (1 - d / 100)
        queda = nuevo - costo
        f = {"descuento": d, "cobras": r2(nuevo), "te_queda": r2(queda),
             "ganancia_que_pierdes_por_pieza_pct": round((antes - queda) / antes * 100)}
        if queda <= 1e-9:
            f["para_ganar_lo_mismo"] = "imposible: con este descuento no te queda nada" if queda > -1e-9 else \
                "imposible: pierdes en cada venta"
        else:
            f["tienes_que_vender_veces"] = r2(antes / queda)
            if a.vendes:
                f["ganas_si_vendes_lo_mismo"] = r2(a.vendes * queda)
                f["piezas_que_tienes_que_vender"] = math.ceil(a.vendes * antes / queda - 1e-9)
        filas.append(f)
    return {"hoy_te_queda_por_pieza": r2(antes), "hoy_vendes": a.vendes, "hoy_ganas": r2(antes * a.vendes) if a.vendes else None, "con_descuento": filas}


def clientes(a):
    filas, _ = cargar(a.archivo, {
        "cliente": ["cliente", "nombre"], "venta": ["venta", "ventas", "compra", "te compra", "total", "vendido"],
        "mercancia": ["mercancia", "costo", "costo de mercancia", "te cuesta"],
        "margen": ["margen", "por ciento de ganancia", "ganancia"],
        "entregas": ["entregas", "vueltas", "viajes"],
        "por_entrega": ["costo por entrega", "costo de entrega", "costo de envio", "costo de cada entrega", "flete por entrega", "cuesta la entrega", "por entrega", "cada entrega"],
        "otros": ["otros gastos", "otros", "comision"]}, ["cliente", "venta"])
    salida, falta = [], []
    for f in filas:
        n = str(f["cliente"] or "").strip()
        venta, merc, margen = (leer_total(f.get(k)) for k in ("venta", "mercancia", "margen"))
        entregas = leer_total(f.get("entregas"))
        por = leer_total(f.get("por_entrega"))
        por = a.costo_entrega if por is None else por
        if not n or venta is None or (merc is None and margen is None) or entregas is None or por is None:
            falta.append(n or f"renglón {f['_renglon']}")
            continue
        if margen is not None and merc is None:
            margen = margen * 100 if 0 < margen <= 1 else margen
            merc = venta * (1 - margen / 100)
        reparto, otros = entregas * por, leer_total(f.get("otros")) or 0
        deja = venta - merc - reparto - otros
        salida.append({"cliente": n, "te_compra": r2(venta), "quitando_mercancia": r2(venta - merc),
                       "te_cuesta_entregarle": r2(reparto), "te_deja": r2(deja),
                       "te_deja_de_cada_100": round(deja / venta * 100, 1) if venta else None,
                       "entregas": entregas, "te_deja_por_entrega": r2(deja / entregas) if entregas else None})
    if not salida:
        raise Problema("A todos los clientes les falta algún dato: venta, mercancía o margen, entregas y costo por entrega.")
    por_venta = sorted(salida, key=lambda c: -c["te_compra"])
    salida.sort(key=lambda c: -c["te_deja"])
    return {"clientes": salida, "el_que_mas_compra": por_venta[0]["cliente"], "el_que_mas_deja": salida[0]["cliente"],
            "falta_dato_de": falta}


def mezcla(a):
    filas, _ = cargar(a.archivo, {
        "producto": PRODUCTO, "deja": ["te deja", "deja", "ganancia", "margen"], "precio": ["precio"], "costo": ["costo"],
        "minutos": ["minutos", "tiempo", "ocupa", "min"], "piden": ["te piden", "piden", "pedidos", "demanda", "cantidad"]},
        ["producto", "minutos"])
    ps = []
    for f in filas:
        deja, pr, co = (leer_total(f.get(k)) for k in ("deja", "precio", "costo"))
        if "%" in str(f.get("deja") or "") or (deja is not None and 0 < deja < 1 and pr is None):
            raise Problema(f"{f['producto']}: el margen viene en porcentaje. Dime cuántos pesos te deja cada uno, o agrega precio y costo.")
        deja = pr - co if deja is None and None not in (pr, co) else deja
        m = leer_total(f["minutos"])
        if deja is None or not m or m < 0:
            raise Problema(f"{f['producto']}: falta lo que te deja (o precio y costo) o los minutos que ocupa.")
        ps.append({"producto": str(f["producto"]).strip(), "te_deja_cada_uno": r2(deja), "minutos": m,
                   "te_deja_por_hora": r2(deja / m * 60), "te_piden": leer_total(f.get("piden"))})
    ps.sort(key=lambda p: -p["te_deja_por_hora"])
    r = {"orden": ps}
    if a.horas and all(p["te_piden"] is not None for p in ps):
        def plan(orden):
            queda, hace, gana = a.horas * 60, [], 0
            for p in orden:
                n = int(min(p["te_piden"], (queda + 1e-9) // p["minutos"])) if p["te_deja_cada_uno"] > 0 else 0
                queda -= n * p["minutos"]
                gana += n * p["te_deja_cada_uno"]
                hace.append({"producto": p["producto"], "haz": n, "no_alcanzas": int(p["te_piden"] - n)})
            return {"haz": hace, "te_deja": r2(gana), "minutos_libres": round(queda)}
        por_hora, por_pieza = plan(ps), plan(sorted(ps, key=lambda p: -p["te_deja_cada_uno"]))
        # como no se hacen medias piezas, a veces el segundo orden llena mejor las últimas horas
        r["plan"] = max(por_hora, por_pieza, key=lambda x: x["te_deja"])
        r["si_empiezas_por_el_que_mas_deja_por_pieza"] = por_pieza["te_deja"]
        r["horas_que_necesitas_para_todo"] = r2(sum(p["te_piden"] * p["minutos"] for p in ps) / 60)
    return r


def proveedores(a):
    filas, _ = cargar(a.archivo, {
        "producto": ["producto", "articulo"],
        "proveedor": ["proveedor", "nombre", "empresa"], "precio": ["precio", "precio por pieza", "cada una", "costo"],
        "flete": ["flete", "envio"], "minimo": ["compra minima", "minimo", "minima"],
        "gratis": ["flete gratis desde", "envio gratis desde"], "dias": ["dias de entrega", "entrega", "dias"],
        "otros": ["otros", "otros cobros", "maniobras"]}, ["proveedor", "precio"])
    if a.producto:
        iguales = [f for f in filas if llano(f.get("producto")) == llano(a.producto)]
        filas = iguales or [f for f in filas if llano(a.producto) in llano(f.get("producto"))]
        if not filas:
            raise Problema(f"No encontré '{a.producto}' en la lista de proveedores.")
    distintos = sorted({str(f.get("producto")).strip() for f in filas if llano(f.get("producto"))})
    if len({llano(d) for d in distintos}) > 1:
        raise Problema("La lista trae varios productos (" + ", ".join(distintos[:8]) + "). Dime cuál comparo.")
    ps, dudas = [], []
    for f in filas:
        n = str(f["proveedor"]).strip()
        precio = numero(f["precio"], f"el precio de {n}")
        for k, t in (("flete", "el flete"), ("minimo", "la compra mínima"), ("dias", "los días de entrega")):
            if leer_total(f.get(k)) is None:
                dudas.append(f"{n}: falta {t}")
        minimo = leer_total(f.get("minimo")) or 0
        compras = max(a.necesitas, minimo)
        mercancia = compras * precio
        gratis = leer_total(f.get("gratis"))
        flete = 0 if gratis and mercancia >= gratis else leer_total(f.get("flete")) or 0
        total = mercancia + flete + (leer_total(f.get("otros")) or 0)
        ps.append({"proveedor": n, "precio_de_lista": precio, "compras": compras, "pagas": r2(total),
                   "cada_una_te_sale_en": r2(total / compras), "te_sobran": compras - a.necesitas,
                   "cada_una_que_si_necesitas_te_sale_en": r2(total / a.necesitas), "dias": leer_total(f.get("dias"))})
    ps.sort(key=lambda p: p["pagas"])
    return {"necesitas": a.necesitas, "proveedores": ps, "pagas_menos_con": ps[0]["proveedor"],
            "la_pieza_mas_barata_con": min(ps, key=lambda p: p["cada_una_te_sale_en"])["proveedor"], "preguntar": dudas}


def anuncio(a):
    if a.clientes <= 0:
        return {"gastaste": a.gasto, "clientes_que_pagaron": 0, "resultado": "No llegó ningún cliente que pagara."}
    cada = a.gasto / a.clientes
    r = {"gastaste": a.gasto, "clientes_que_pagaron": a.clientes, "cada_cliente_te_costo": r2(cada)}
    if a.deja is not None:
        if a.deja <= 0:
            raise Problema("Lo que te deja cada cliente tiene que ser mayor que cero.")
        veces = cada / a.deja
        r.update(te_deja_cada_compra=a.deja, compras_para_recuperarlo=math.ceil(veces - 1e-9),
                 ventas_entre_todos_para_recuperarlo=math.ceil(a.gasto / a.deja - 1e-9),
                 lo_recuperas_en_la_primera=veces <= 1, resultado_en_la_primera_compra=r2(a.deja * a.clientes - a.gasto))
    return r


def main():
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="que", required=True)
    d = s.add_parser("descuento")
    d.add_argument("--precio", type=float, required=True)
    d.add_argument("--costo", type=float, required=True)
    d.add_argument("--descuento", type=float, nargs="+", default=[5, 10, 15, 20, 30])
    d.add_argument("--vendes", type=float, help="piezas que vendes hoy en ese periodo")
    c = s.add_parser("clientes")
    c.add_argument("archivo")
    c.add_argument("--costo-entrega", type=float, help="si es el mismo para todos")
    m = s.add_parser("mezcla")
    m.add_argument("archivo")
    m.add_argument("--horas", type=float, help="horas disponibles de lo que se te llena primero")
    v = s.add_parser("proveedores")
    v.add_argument("archivo")
    v.add_argument("--necesitas", type=float, required=True)
    v.add_argument("--producto", help="cuál comparar, si la lista trae varios")
    n = s.add_parser("anuncio")
    n.add_argument("--gasto", type=float, required=True)
    n.add_argument("--clientes", type=float, required=True, help="los que sí pagaron")
    n.add_argument("--deja", type=float, help="lo que te deja cada compra o mensualidad")
    a = p.parse_args()
    return correr(lambda: globals()[a.que](a))


if __name__ == "__main__":
    sys.exit(main())
