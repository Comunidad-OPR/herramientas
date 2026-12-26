#!/usr/bin/env python3
"""Cuánto preparar hoy, según lo que cuesta que falte o que sobre. Hecho por OPR Solutions, licencia MIT."""
import argparse
import sys
from collections import defaultdict

from opr_datos import (AVISO_FECHAS, FECHA, PRODUCTO, Problema, cargar, correr, fechas, leer_total, llano, numero)

DIAS = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]


def cuenta(nombre, pedidas, costo, precio, rescate, se_acabo):
    if precio <= costo:
        raise Problema(f"{nombre}: el precio ({precio:g}) no es mayor que el costo ({costo:g}), así que cada venta pierde.")
    if rescate >= costo:
        raise Problema(f"{nombre}: si lo que sobra lo recuperas en {rescate:g} y te cuesta {costo:g}, no pierdes nada "
                       "por que sobre. Revisa ese dato.")
    if len(pedidas) < 4:
        raise Problema(f"{nombre}: hay {len(pedidas)} días. Hacen falta por lo menos 4, y con 8 sale mejor.")

    def deja(q):
        return sum(precio * min(q, d) + rescate * max(q - d, 0) - costo * q for d in pedidas) / len(pedidas)
    lo, hi = int(min(pedidas)), int(max(pedidas))
    tabla = {q: deja(q) for q in range(lo, hi + 1)}
    mejor = max(tabla, key=lambda q: (round(tabla[q], 6), -q))
    prom = round(sum(pedidas) / len(pedidas))
    casi = [q for q, v in tabla.items() if v >= tabla[mejor] - 0.02 * abs(tabla[mejor])]
    pasos = sorted({lo, hi, mejor, prom, *(round(lo + (hi - lo) * i / 4) for i in range(5))})
    r = {"producto": nombre, "prepara": mejor, "da_casi_igual_entre": [min(casi), max(casi)],
         "promedio_que_te_piden": round(sum(pedidas) / len(pedidas), 1), "te_deja_al_dia": round(tabla[mejor], 2),
         "si_preparas_el_promedio_te_deja": round(deja(prom), 2),
         "ganas_por_cada_una_que_vendes": round(precio - costo, 2),
         "pierdes_por_cada_una_que_sobra": round(costo - rescate, 2),
         "ventas_para_reponer_una_que_sobra": round((costo - rescate) / (precio - costo), 1),
         "dias_que_se_te_acabaria": sum(d > mejor for d in pedidas), "dias_revisados": len(pedidas),
         "tabla": [{"preparas": q, "te_deja_en_promedio": round(deja(q), 2),
                    "te_sobran": round(sum(max(q - d, 0) for d in pedidas) / len(pedidas), 1),
                    "te_faltan": round(sum(max(d - q, 0) for d in pedidas) / len(pedidas), 1)} for q in pasos],
         "avisos": []}
    if se_acabo:
        r["avisos"].append(f"En {se_acabo} días se acabó y no se sabe cuántas más te pidieron. "
                           "El número real puede ser más alto.")
    if len(pedidas) < 8:
        r["avisos"].append(f"Son solo {len(pedidas)} días. Tómalo como punto de partida y vuelve a hacer la cuenta con más.")
    return r


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archivo", nargs="?", help="con producto y pedidas; fecha, no alcanzaron y se acabo son opcionales")
    p.add_argument("--pedidas", help="sin archivo: 50,62,41,...")
    p.add_argument("--nombre", default="Tu producto")
    p.add_argument("--costo")
    p.add_argument("--precio")
    p.add_argument("--rescate", default="0", help="lo que recuperas por cada una que sobra")
    p.add_argument("--costos", help="archivo con producto, costo, precio y rescate")
    p.add_argument("--dia", help="solo ese día de la semana")
    p.add_argument("--orden", choices=["dma", "mda"])
    a = p.parse_args()

    def principal():
        grupos, acabo, avisos = defaultdict(list), defaultdict(int), []
        nombres = {}
        if a.pedidas:
            grupos[llano(a.nombre)] = [numero(x, "las cantidades") for x in a.pedidas.split(",") if x.strip()]
            nombres[llano(a.nombre)] = a.nombre
        elif a.archivo:
            filas, cols = cargar(a.archivo, {
                "fecha": FECHA, "producto": PRODUCTO,
                "pedidas": ["pedidas", "te pidieron", "pidieron", "demanda", "vendidas", "cantidad", "vendi", "piezas"],
                "faltaron": ["no alcanzaron", "faltaron", "no alcance a vender", "perdidas"],
                "acabo": ["se acabo", "agotado"]}, ["pedidas"])
            if a.dia:
                if llano(a.dia) not in DIAS:
                    raise Problema("Escribe el día completo, por ejemplo sábado.")
                if "fecha" not in cols:
                    raise Problema("Para escoger un día hace falta la columna de fecha.")
            if "fecha" in cols:
                filas, malas, duda = fechas(filas, a.orden)
                avisos += [AVISO_FECHAS] if duda else []
                avisos += [f"Renglones fuera de la cuenta porque no se entiende la fecha: {malas}."] if malas else []
                if a.dia:
                    filas = [f for f in filas if f["fecha"].weekday() == DIAS.index(llano(a.dia))]
                # varios renglones del mismo día y producto son un solo día
            juntos, marcados = defaultdict(float), set()
            for f in filas:
                n = leer_total(f["pedidas"])
                if n is None:
                    avisos.append(f"Renglón {f['_renglon']}: no se lee la cantidad.")
                    continue
                k = llano(f.get("producto")) or llano(a.nombre)
                nombres.setdefault(k, str(f.get("producto") or a.nombre).strip())
                dia = (k, f.get("fecha") or f["_renglon"])
                juntos[dia] += n + (leer_total(f.get("faltaron")) or 0)
                if llano(f.get("acabo")) in ("si", "x", "1", "true") and not leer_total(f.get("faltaron")):
                    marcados.add(dia)
            for (k, _), n in juntos.items():
                grupos[k].append(n)
            for k, _ in marcados:
                acabo[k] += 1
        if not grupos:
            raise Problema("No hay cantidades para hacer la cuenta.")
        costos = {}
        if a.costos:
            for f in cargar(a.costos, {"producto": PRODUCTO, "costo": ["costo", "me cuesta", "cuesta"],
                                       "precio": ["precio", "lo vendo", "venta"],
                                       "rescate": ["rescate", "recupero", "remate"]}, ["producto", "costo", "precio"])[0]:
                costos[llano(f["producto"])] = (numero(f["costo"], "el costo"), numero(f["precio"], "el precio"),
                                                leer_total(f.get("rescate")) or 0)
        salida, falta = [], []
        for k, ds in grupos.items():
            if k in costos:
                c = costos[k]
            elif a.costo and a.precio and (len(grupos) == 1):
                c = (numero(a.costo, "el costo"), numero(a.precio, "el precio"), numero(a.rescate, "lo que recuperas"))
            else:
                falta.append(nombres[k])
                continue
            salida.append(cuenta(nombres[k], ds, *c, acabo[k]))
        return {"productos": salida, "falta_costo_o_precio_de": falta, "avisos": avisos}
    return correr(principal)


if __name__ == "__main__":
    sys.exit(main())
