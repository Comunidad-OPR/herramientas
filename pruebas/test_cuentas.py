"""Los programas de cuentas, con datos inventados de los que ya se sabe la respuesta."""
import unittest
from datetime import date, timedelta
from openpyxl import Workbook, load_workbook
from base import Base
D = lambda i, ini=date(2026, 9, 1): ini + timedelta(days=i)


class Pide(Base):
    prog = "pide-a-tiempo/scripts/pedidos.py"

    def ventas(self, dias=112, n=3):  # vende n diarias y 8 los sábados
        return [(D(i).strftime("%d/%m/%Y"), "Café 1 kg", 8 if D(i).weekday() == 5 else n) for i in range(dias)]

    def test_rapida(self):
        self.assertEqual(self.corre("rapida", "--buen-dia", 5, "--tarda", 8)["pide_cuando_te_queden"], 40)

    def test_temporada(self):
        r = self.corre("temporada", "--vendido", 300, "--crecimiento", 20, "--tengo", 60)
        self.assertEqual((r["te_van_a_pedir"], r["pide"]), (360, 300))
        r = self.corre("temporada", "--vendido", 300, "--dias-con-producto", 10, "--dias-temporada", 15)
        self.assertEqual(r["te_van_a_pedir"], 450)
        self.mal("no pueden ser más", "temporada", "--vendido", 3, "--dias-con-producto", 20, "--dias-temporada", 15)

    def test_punto_es_lo_mas_vendido_mientras_llega(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), self.ventas())
        e = self.csv("e.csv", ("Producto", "Existencia", "Días de entrega", "Piezas por caja"), [("CAFE 1 KG", 20, 7, 12)])
        p = self.corre("revisar", v, e)["productos"][0]
        self.assertEqual(p["pide_cuando_te_queden"], 6 * 3 + 8)
        self.assertEqual(p["estado"], "pide ya"); self.assertEqual(p["cuanto_pedir"] % 12, 0)
        self.assertAlmostEqual(p["cuanto_pedir"], 26 + 26 / 7 * 30 - 20, delta=12)
        self.assertEqual(p["se_acaba_antes_de_que_llegue"], p["te_alcanza_para_dias"] < 7)

    def test_lo_perecedero_no_se_pide_para_mas_dias_de_los_que_dura(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), [(D(i).strftime("%d/%m/%Y"), n, 10) for i in range(112) for n in ("Rosa", "Liston")])
        e = self.csv("e.csv", ("Producto", "Existencia", "Días de entrega", "Vida útil"), [("Rosa", 20, 3, 7), ("Liston", 20, 3, "")])
        p = {x["producto"]: x for x in self.corre("revisar", v, e)["productos"]}
        self.assertEqual((p["Rosa"]["cubre_dias"], p["Rosa"]["cuanto_pedir"]), (7, 70))
        self.assertEqual((p["Liston"]["cubre_dias"], p["Liston"]["cuanto_pedir"]), (30, 30 + 300 - 20))

    def test_dice_para_cuantos_dias_calculo(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), self.ventas())
        e = self.csv("e.csv", ("Producto", "Existencia", "Días de entrega"), [("Café 1 kg", 20, 7)])
        self.assertTrue(self.corre("revisar", v, e)["avisos"][0].startswith("Calculado para 30 días"))
        self.assertTrue(self.corre("revisar", v, e, "--cubrir", 7)["avisos"][0].startswith("Calculado para 7 días"))

    def test_vida_util_que_no_se_entiende_no_cambia_el_pedido_y_se_avisa(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), self.ventas())
        base = None
        for valor in ("", "2027-01-15", "6 meses", "5 a 7", "0.5"):
            e = self.csv("e.csv", ("Producto", "Existencia", "Días de entrega", "Vida útil"), [("Café 1 kg", 20, 7, valor)])
            r = self.corre("revisar", v, e)
            base = base or r["productos"][0]["cuanto_pedir"]
            self.assertEqual(r["productos"][0]["cuanto_pedir"], base, valor)
            self.assertEqual(any("no entendí cuánto dura" in a for a in r["avisos"]), bool(valor), valor)
        for enc in ("Vida útil (meses)", "Fecha fin de vida útil", "Días de vida del cliente"):
            e = self.csv("e.csv", ("Producto", "Existencia", "Días de entrega", enc), [("Café 1 kg", 20, 7, 2)])
            self.assertEqual(self.corre("revisar", v, e)["productos"][0]["cuanto_pedir"], base, enc)

    def test_si_la_caja_obliga_a_pedir_de_mas_se_avisa(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), self.ventas())
        e = self.csv("e.csv", ("Producto", "Existencia", "Días de entrega", "Vida útil", "Compra mínima"), [("Café 1 kg", 0, 2, "5 días", 500)])
        r = self.corre("revisar", v, e)
        self.assertEqual(r["productos"][0]["cuanto_pedir"], 500)
        self.assertTrue(any("Puede sobrarte" in a for a in r["avisos"]))

    def test_vida_util_en_casos_raros(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), [(D(i).strftime("%d/%m/%Y"), "Rosa", 10) for i in range(112)])
        def pide(enc, fila, col="producto"):
            return self.corre("revisar", v, self.csv("e.csv", enc, [fila]))
        base = ("Producto", "Existencia", "Días de entrega", "Vida útil")
        for valor in ("1,095", "1.095"):
            r = pide(base, ("Rosa", 20, 3, valor))
            self.assertEqual(r["productos"][0]["cuanto_pedir"], 310); self.assertTrue(any("no entendí" in x for x in r["avisos"]))
        for nombre, dura in (("Nombre del producto", "Vida útil"), ("Producto / flor", "Cuánto dura (días)"), ("Producto", "Caducidad (días)")):
            r = pide((nombre, "Existencia", "Días de entrega", dura), ("Rosa", 20, 3, 7))
            self.assertEqual(r["productos"][0]["cuanto_pedir"], 70, nombre + dura)
        # entrega más lenta que la vida: lo que se va a echar a perder no cuenta
        for tengo in (100, 120):
            p = pide(base, ("Rosa", tengo, 7, 5))["productos"][0]
            self.assertEqual((p["estado"], p["cuanto_pedir"]), ("pide ya", 50), tengo)

    def test_vida_util_con_pedido_en_camino_y_varias_hojas(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), [(D(i).strftime("%d/%m/%Y"), "Rosa", 10) for i in range(112)])
        enc = ["Producto", "Existencia", "Días de entrega", "Vida útil", "En camino"]
        for tengo, entrega, vida, camino, pide in ((0, 7, 5, 100, 0), (0, 7, 5, 30, 20), (20, 3, 7, 300, 0), (0, 3, 7, 50, 20)):
            r = self.corre("revisar", v, self.csv("e.csv", enc, [("Rosa", tengo, entrega, vida, camino)]))
            self.assertEqual(r["productos"][0]["cuanto_pedir"], pide, (tengo, entrega, vida, camino))
            self.assertFalse(any("tienes más" in x for x in r["avisos"]))
        l = Workbook(); l.active.title = "Resumen"; l.active.append(["Producto", "Existencia"]); l.active.append(["Rosa", 20])
        h = l.create_sheet("Inventario"); h.append(enc[:4]); h.append(["Rosa", 20, 3, 7]); l.save(self.d / "e.xlsx")
        self.assertEqual(self.corre("revisar", v, self.d / "e.xlsx")["productos"][0]["cuanto_pedir"], 70)

    def test_el_aviso_de_no_pedir_solo_habla_de_camino_si_viene_algo(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), [(D(i).strftime("%d/%m/%Y"), "Rosa", 1) for i in range(0, 112, 2)])
        enc = ("Producto", "Existencia", "Días de entrega", "Vida útil", "En camino")
        def corre(vida, camino):
            return self.corre("revisar", v, self.csv("e.csv", enc, [("Rosa", 40, 1, vida, camino)]))
        r = corre(7, 5)
        self.assertTrue(any("en camino (5)" in x and "No pidas más" in x for x in r["avisos"]))
        self.assertEqual(r["productos"][0]["cuanto_pedir"], 0)
        r = corre(1, 0)  # sin nada en camino, ningún aviso lo inventa
        self.assertFalse(any("en camino" in x for x in r["avisos"]))

    def test_si_lo_que_viene_ya_cubre_la_vida_util_no_se_mueve_la_fecha(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), [(D(i).strftime("%d/%m/%Y"), "Rosa", 10) for i in range(112)])
        enc = ["Producto", "Existencia", "Días de entrega", "En camino", "Vida útil"]
        for camino, dias in ((70, 4), (100, 7)):
            sin = self.corre("revisar", v, self.csv("e.csv", enc[:4], [("Rosa", 0, 3, camino)]))["productos"][0]
            r = self.corre("revisar", v, self.csv("e.csv", enc, [("Rosa", 0, 3, camino, 7)]))
            p = r["productos"][0]
            self.assertEqual((p["cuanto_pedir"], p["cuesta_el_pedido"]), (0, None), camino)
            self.assertEqual(p["te_toca_pedir_el"], str(D(111) + timedelta(days=dias)), camino)
            self.assertEqual((p["te_toca_pedir_el"], p["estado"]), (sin["te_toca_pedir_el"], "pide esta semana"), camino)
            aviso = next(x for x in r["avisos"] if "No pidas más" in x)
            self.assertIn((D(111) + timedelta(days=dias)).strftime("%d/%m/%Y"), aviso)

    def test_un_solo_dia_se_escribe_en_singular(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), [(D(i).strftime("%d/%m/%Y"), "Rosa", 10) for i in range(112)])
        enc = ("Producto", "Existencia", "Días de entrega", "Vida útil", "Compra mínima", "En camino")
        avisos = []
        for tengo, minimo, camino in ((100, "", 0), (0, 500, 0), (0, "", 10)):
            avisos += self.corre("revisar", v, self.csv("e.csv", enc, [("Rosa", tengo, 3, 1, minimo, camino)]))["avisos"]
        self.assertEqual(sum("el 1 día que dura" in x for x in avisos), 3, avisos)
        self.assertFalse(any("1 días" in x for x in avisos), avisos)
        e = self.csv("e.csv", enc[:3], [("Rosa", 0, 3)])
        self.assertTrue(self.corre("revisar", v, e, "--cubrir", 1)["avisos"][0].startswith("Calculado para 1 día;"))

    def test_en_camino_y_faltantes(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), self.ventas() + [("20/12/2026", "Azúcar", 5), ("x", "Té", 1)])
        e = self.xlsx("e.xlsx", [["Mi inventario"], [], ["Artículo", "Quedan", "Tarda", "En camino"],
                                 ["Café 1 kg", 20, 7, 200], ["Azúcar", 9, None, None], ["Velas", 4, 5, None], ["Total", 33, None, None]])
        r = self.corre("revisar", v, e, "--excel", "s.xlsx")
        self.assertEqual(r["productos"][0]["estado"], "vas bien"); self.assertEqual(r["productos"][0]["cuanto_pedir"], 0)
        self.assertEqual(r["falta_saber_cuanto_tarda_el_proveedor"], ["Azúcar"]); self.assertEqual(r["sin_ventas_en_estos_dias"], [{"producto": "Velas", "ultima_venta": None}])
        self.assertTrue(r["avisos"]); self.assertEqual(load_workbook(self.d / "s.xlsx").sheetnames, ["Qué pedir", "Cómo se calculó"])

    def test_nada_coincide(self):
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), self.ventas())
        self.mal("se llamen igual", "revisar", v, self.csv("e.csv", ("Producto", "Existencia"), [("Otro", 3)]), "--entrega", 5)


class Preparar(Base):
    prog = "cuanto-te-deja/scripts/preparar.py"

    def test_menos_que_el_promedio_si_ganas_poco(self):
        r = self.corre("--pedidas", "40,60,45,55,50,48,52,50", "--costo", 60, "--precio", 80)["productos"][0]
        self.assertLess(r["prepara"], 50); self.assertEqual(r["ventas_para_reponer_una_que_sobra"], 3)

    def test_mas_que_el_promedio_si_ganas_mucho(self):
        r = self.corre("--pedidas", "40,60,45,55,50,48,52,50", "--costo", 10, "--precio", 80)["productos"][0]
        self.assertGreater(r["prepara"], 50)

    def test_es_el_mejor_de_verdad(self):
        ds = [12, 30, 22, 25, 18, 40, 27, 21, 19]
        r = self.corre("--pedidas", ",".join(map(str, ds)), "--costo", 35, "--precio", 90, "--rescate", 10)["productos"][0]
        g = lambda q: sum(90 * min(q, d) + 10 * max(q - d, 0) - 35 * q for d in ds)
        self.assertEqual(g(r["prepara"]), max(map(g, range(0, 60))))

    def test_archivo_sucio(self):
        filas = [(D(i).strftime("%d/%m/%y"), " TAMAL verde" if i % 2 else "Tamal Verde", f"{40 + i} pzas", "si" if i == 3 else "") for i in range(20)]
        a = self.csv("a.csv", ("Día", "Producto", "Vendidas", "Se acabó"), [*filas, ("", "", "", ""), ("21/09/26", "Tamal verde", "muchos", "")], ";", "cp1252")
        c = self.csv("c.csv", ("Producto", "Me cuesta", "Precio"), [("tamal verde", "$12.50", "$25.00")])
        r = self.corre(a, "--costos", c)
        self.assertEqual(len(r["productos"]), 1); p = r["productos"][0]
        self.assertEqual(p["dias_revisados"], 20); self.assertTrue(any("se acabó" in x for x in p["avisos"])); self.assertTrue(r["avisos"])
        self.assertLess(self.corre(a, "--costos", c, "--dia", "sábado", ok=False)["error"].find("Traceback"), 0)

    def test_errores(self):
        self.mal("Hacen falta por lo menos 4", "--pedidas", "5,6", "--costo", 1, "--precio", 2)
        self.mal("cada venta pierde", "--pedidas", "5,6,7,8", "--costo", 3, "--precio", 2)


class Cuentas(Base):
    prog = "cuanto-te-deja/scripts/cuentas.py"

    def test_descuento(self):
        a, b, c = self.corre("descuento", "--precio", 100, "--costo", 60, "--descuento", 20, 40, 50, "--vendes", 30)["con_descuento"]
        self.assertEqual((a["te_queda"], a["tienes_que_vender_veces"], a["piezas_que_tienes_que_vender"]), (20, 2, 60))
        self.assertIn("no te queda nada", b["para_ganar_lo_mismo"]); self.assertIn("pierdes", c["para_ganar_lo_mismo"])

    def test_clientes(self):
        a = self.csv("a.csv", ("Cliente", "Te compra", "Margen", "Entregas", "Costo por entrega"),
                     [("Hotel", "$20,000", "30%", 16, 350), ("Fonda", 8000, .3, 2, 350), ("Sin dato", 50, "", 1, 1)])
        r = self.corre("clientes", a)
        self.assertEqual([c["te_deja"] for c in r["clientes"]], [1700, 400])
        self.assertEqual((r["el_que_mas_compra"], r["el_que_mas_deja"], r["falta_dato_de"]), ("Hotel", "Fonda", ["Sin dato"]))

    def test_mezcla(self):
        a = self.csv("a.csv", ("Producto", "Te deja", "Minutos", "Te piden"), [("Pastel", 120, 60, 5), ("Galletas", 70, 20, 9)])
        r = self.corre("mezcla", a, "--horas", 5)
        self.assertEqual([p["te_deja_por_hora"] for p in r["orden"]], [210, 120])
        self.assertEqual([h["haz"] for h in r["plan"]["haz"]], [9, 2]); self.assertEqual(r["plan"]["te_deja"], 870)
        self.assertGreater(r["plan"]["te_deja"], r["si_empiezas_por_el_que_mas_deja_por_pieza"])

    def test_proveedores(self):
        a = self.csv("a.csv", ("Proveedor", "Precio", "Flete", "Compra mínima", "Días"), [("A", 10, 0, 0, 3), ("B", 9, 700, 500, "")])
        r = self.corre("proveedores", a, "--necesitas", 200); A, B = r["proveedores"]
        self.assertEqual((A["pagas"], B["pagas"], B["cada_una_te_sale_en"], B["te_sobran"]), (2000, 5200, 10.4, 300))
        self.assertEqual(r["preguntar"], ["B: falta los días de entrega"])

    def test_anuncio(self):
        r = self.corre("anuncio", "--gasto", 3000, "--clientes", 12, "--deja", 100)
        self.assertEqual((r["cada_cliente_te_costo"], r["compras_para_recuperarlo"]), (250, 3))
        self.assertTrue(self.corre("anuncio", "--gasto", 3000, "--clientes", 12, "--deja", 400)["lo_recuperas_en_la_primera"])
        self.assertEqual(self.corre("anuncio", "--gasto", 3000, "--clientes", 0)["clientes_que_pagaron"], 0)


class Parado(Base):
    prog = "pide-a-tiempo/scripts/parado.py"

    def test_estados(self):
        v = [(D(i), "Rápido", 2) for i in range(110)] + [(D(3), "Viejo", 1), (D(100), "Lento", 1), (D(50), "Viejo ", -1)]
        v = self.csv("v.csv", ("Fecha", "Producto", "Cantidad"), v)
        e = self.xlsx("e.xlsx", [["Producto", "Existencia", "Costo", "Última compra"], ["Rápido", 30, 10, None], ["VIEJO", 40, "$125.50", None],
                                 ["lento", 50, 20, None], ["Nuevo", 5, 80, D(105)], ["Nunca", 3, None, None], ["Cero", 0, 5, None]])
        r = self.corre(v, e, "--excel", "s.xlsx"); p = {x["producto"]: x for x in r["productos"]}
        self.assertEqual({k: x["estado"] for k, x in p.items()},
                         {"Rápido": "se mueve", "VIEJO": "parado", "lento": "de más", "Nuevo": "recién comprado", "Nunca": "parado"})
        self.assertEqual(r["dinero_parado"], 5020); self.assertEqual(r["productos"][0]["producto"], "VIEJO")
        self.assertTrue(any("Nunca" in a for a in r["avisos"]))
        self.assertEqual(load_workbook(self.d / "s.xlsx")["Dinero parado"]["A5"].value, "VIEJO")

    def test_pocos_meses_avisa(self):
        v = self.csv("v.csv", ("Fecha", "Producto"), [("2026-12-01", "A"), ("2026-12-20", "A")])
        self.assertTrue(any("cubren" in a for a in self.corre(v, self.csv("e.csv", ("Producto", "Existencia"), [("A", 1)]))["avisos"]))


class Nota(Base):
    prog = "antes-de-firmar/scripts/compara.py"

    def test_diferencias(self):
        p = self.csv("p.csv", ("Producto", "Cantidad", "Precio"), [("Harina 1 kg", 20, 18), ("Azúcar", 10, 25), ("Aceite 900 ml", 6, 40), ("Sal", 5, 9)])
        n = self.csv("n.csv", ("Descripción", "Cant", "P. Unitario", "Importe"),
                     [("HARINA 1KG", 20, "$19.50", "$390.00"), ("Azucar", 8, 25, 200), ("Aceite vegetal 900ml", 6, 40, 240), ("Vainilla", 2, 60, 130)])
        r = self.corre(p, n, "--total-nota", 980)
        d = {x["producto"]: x for x in r["diferencias"]}
        self.assertEqual(d["Harina 1 kg"]["precio"]["te_cuesta"], 30); self.assertEqual(d["Azúcar"]["cantidad"]["diferencia"], -2)
        self.assertEqual(r["pediste_y_no_viene_en_la_nota"], ["Aceite 900 ml", "Sal"])
        self.assertIn({"pedido": "Aceite 900 ml", "nota": "Aceite vegetal 900ml"}, r["pueden_ser_el_mismo"])
        self.assertEqual(r["multiplicaciones_mal_en_la_nota"][0]["debe_decir"], 120)
        self.assertEqual(r["diferencia_en_el_total"], 20); self.assertFalse(r["todo_coincide"])
        b = self.csv("b.csv", ("Producto", "Cantidad", "Precio"), [("HARINA TRIGO 25KG", 1, 1), ("AZUCAR EST. 25 KG", 1, 1)])
        a = self.csv("a.csv", ("Producto", "Cantidad", "Precio"), [("Harina de trigo 25 kg", 1, 1), ("Azúcar 25 kg", 1, 1)])
        self.assertEqual([x["nota"] for x in self.corre(a, b)["pueden_ser_el_mismo"] if x["pedido"].startswith("Harina")][0], "HARINA TRIGO 25KG")
        self.assertEqual(self.corre(p, n, "--unir", "Aceite 900 ml=Aceite vegetal 900ml")["pediste_y_no_viene_en_la_nota"], ["Sal"])

    def test_contado(self):
        p = self.csv("p.csv", ("Producto", "Cantidad", "Precio"), [("A", 10, 5), ("B", 4, 5)])
        c = self.csv("c.csv", ("Producto", "Cantidad"), [("a", 9), ("B", 4)])
        self.assertEqual(self.corre(p, p, "--recibido", c)["diferencias"][0]["contado"]["te_cobran_sin_llegar"], 5)
        self.assertTrue(self.corre(p, p)["todo_coincide"])

    def test_no_se_lee(self):
        p = self.csv("p.csv", ("Producto", "Cantidad", "Precio"), [("A", 10, 5)])
        r = self.corre(p, self.csv("n.csv", ("Producto", "Cantidad", "Precio"), [("A", "?", 5)]))
        self.assertFalse(r["todo_coincide"]); self.assertEqual(r["no_se_lee"][0]["no_se_lee"], "cantidad")


if __name__ == "__main__":
    unittest.main()
