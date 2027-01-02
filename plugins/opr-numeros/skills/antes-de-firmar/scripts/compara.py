#!/usr/bin/env python3
"""Compara la nota del proveedor con tu pedido, renglón por renglón. Hecho por OPR Solutions, licencia MIT."""
import argparse
import difflib
import sys

from opr_datos import CANTIDAD, PRODUCTO, Problema, cargar, correr, leer_total, llano

COLS = {"codigo": ["codigo", "clave", "sku", "codigo de barras"], "producto": PRODUCTO, "cantidad": CANTIDAD,
        "precio": ["precio", "precio unitario", "v unit", "valor unitario", "vr unit", "pu", "precio unit", "p unitario", "p u", "unitario", "costo"],
        "importe": ["importe", "subtotal", "monto"], "unidad": ["unidad", "u m", "medida", "presentacion"]}


def leer(ruta, que):
    filas, _ = cargar(ruta, COLS, ["producto", "cantidad"])
    juntos, dudas = {}, []
    for f in filas:
        n = str(f["producto"] or "").strip()
        if not llano(n):
            continue
        d = {k: leer_total(f.get(k)) for k in ("cantidad", "precio", "importe")}
        if llano(n).startswith(("subtotal", "sub total", "iva", "total", "descuento")) and d["cantidad"] is None and d["precio"] is None:
            continue
        for k in ("cantidad", "precio"):
            if d[k] is None and (k == "cantidad" or k in f):
                dudas.append({"donde": que, "producto": n, "no_se_lee": k, "dice": str(f.get(k) or "")})
        x = juntos.get(llano(n))
        if x and x["precio"] == d["precio"] and None not in (x["cantidad"], d["cantidad"]):
            x["cantidad"] += d["cantidad"]
            x["importe"] = x["importe"] + d["importe"] if None not in (x["importe"], d["importe"]) else None
            x["veces"] += 1
        else:
            clave = llano(n) if not x else f"{llano(n)} {len(juntos)}"
            juntos[clave] = {**d, "producto": n, "codigo": llano(f.get("codigo")), "unidad": llano(f.get("unidad")), "veces": 1}
    return juntos, dudas


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pedido")
    p.add_argument("nota")
    p.add_argument("--recibido", help="archivo con lo que se contó: producto y cantidad")
    p.add_argument("--total-nota", type=float, help="el total que dice la nota, antes de impuestos")
    p.add_argument("--unir", action="append", default=[], help='"Nombre en el pedido=Nombre en la nota"')
    a = p.parse_args()

    def principal():
        ped, d1 = leer(a.pedido, "pedido")
        nota, d2 = leer(a.nota, "nota")
        rec, d3 = leer(a.recibido, "lo que se contó") if a.recibido else ({}, [])
        if not ped or not nota:
            raise Problema("El pedido o la nota no traen productos.")
        if any(v["precio"] is not None for v in ped.values()) and all(w["precio"] is None for w in nota.values()):
            d2.append({"donde": "nota", "producto": "todos", "no_se_lee": "precio", "dice": "no comparé precios"})
        pares = {}
        for u in a.unir:
            if "=" not in u:
                raise Problema('Para juntar nombres escribe "Nombre en el pedido=Nombre en la nota".')
            x, y = map(llano, u.split("=", 1))
            if x not in ped or y not in nota:
                raise Problema(f"No encontré uno de los dos nombres: {u}.")
            pares[x] = y
        for k, v in ped.items():
            if k not in pares:
                y = next((q for q, w in nota.items() if v["codigo"] and v["codigo"] == w["codigo"]), None) or \
                    (k if k in nota else None)
                if y and y not in pares.values():
                    pares[k] = y
        dif, iguales, de_mas = [], 0, 0.0
        for k, y in pares.items():
            v, w, cambios = ped[k], nota[y], {}
            for c in ("cantidad", "precio"):
                if None not in (v[c], w[c]) and abs(v[c] - w[c]) > 0.004:
                    cambios[c] = {"pedido": v[c], "nota": w[c], "diferencia": round(w[c] - v[c], 2)}
            if v["unidad"] and w["unidad"] and v["unidad"] != w["unidad"]:
                cambios["unidad"] = {"pedido": v["unidad"], "nota": w["unidad"]}
            r = rec.get(k) or rec.get(y)
            if r and None not in (r["cantidad"], w["cantidad"]) and abs(r["cantidad"] - w["cantidad"]) > 0.004:
                cambios["contado"] = {"nota": w["cantidad"], "llegaron": r["cantidad"],
                                      "te_cobran_sin_llegar": round((w["cantidad"] - r["cantidad"]) * (w["precio"] or 0), 2)}
            if cambios:
                if "precio" in cambios and w["cantidad"] is not None:
                    e = round(cambios["precio"]["diferencia"] * w["cantidad"], 2)
                    cambios["precio"]["te_cuesta"] = e
                    de_mas += e
                dif.append({"producto": v["producto"], **({"en_la_nota": w["producto"]} if k != y else {}), **cambios})
            else:
                iguales += 1
        falta = [ped[k]["producto"] for k in ped if k not in pares]
        sobra = [nota[y] for y in nota if y not in pares.values()]
        def parecido(a, b):
            """Compara letras y también palabras, porque la nota suele quitar o abreviar algunas."""
            x, y = set(llano(a).split()), set(llano(b).split())
            return max(difflib.SequenceMatcher(None, llano(a), llano(b)).ratio(), len(x & y) / min(len(x), len(y)))
        parecidos = [{"pedido": n, "nota": s["producto"]} for n in falta for s in sorted(
            (s for s in sobra if parecido(n, s["producto"]) >= 0.6), key=lambda s: -parecido(n, s["producto"]))[:2]]
        cuentas = [{"producto": w["producto"], "dice": w["importe"], "debe_decir": round(w["cantidad"] * w["precio"], 2)}
                   for w in nota.values() if None not in (w["cantidad"], w["precio"], w["importe"])
                   and abs(w["cantidad"] * w["precio"] - w["importe"]) > 0.011 * max(w["veces"], 1)]
        partes = [w["importe"] if w["importe"] is not None else
                  w["cantidad"] * w["precio"] if None not in (w["cantidad"], w["precio"]) else None for w in nota.values()]
        suma = round(sum(partes), 2) if None not in partes else None
        r = {"renglones_iguales": iguales, "diferencias": dif, "pediste_y_no_viene_en_la_nota": falta,
             "viene_en_la_nota_y_no_lo_pediste": [
                 {"producto": s["producto"], "cantidad": s["cantidad"],
                  "importe": s["importe"] if s["importe"] is not None else
                  round(s["cantidad"] * s["precio"], 2) if None not in (s["cantidad"], s["precio"]) else None} for s in sobra],
             "pueden_ser_el_mismo": parecidos, "multiplicaciones_mal_en_la_nota": cuentas,
             "por_cambios_de_precio_pagas_de_mas": round(de_mas, 2), "no_se_lee": d1 + d2 + d3, "suma_de_la_nota": suma}
        if a.total_nota is not None and suma is not None:
            r["total_que_dice_la_nota"], r["diferencia_en_el_total"] = a.total_nota, round(a.total_nota - suma, 2)
        r["todo_coincide"] = not (dif or falta or sobra or cuentas or r["no_se_lee"] or abs(r.get("diferencia_en_el_total", 0)) > 0.05)
        return r
    return correr(principal)


if __name__ == "__main__":
    sys.exit(main())
