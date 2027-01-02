"""Claves escritas en texto corrido y nombres sueltos en notas. Datos inventados."""
import json, unittest
from base import Base

CLAVES = [("La del wifi es Huellitas2024, no la pases.", "Huellitas2024"),
          ("wifi del consultorio: gatito.feliz88", "gatito.feliz88"),
          ("La clave del wifi de la recepción es Rx-9087-sol", "Rx-9087-sol"),
          ("Para el internet usen Michi#2020 en la tablet", "Michi#2020"),
          ("Red OPTICA_5G pass Lentes.321", "Lentes.321"),
          ("entren al sistema con admin / Perro#2020", "Perro#2020"),
          ("la caja fuerte abre con 48-21-07", "48-21-07"),
          ("WIFI: lacasita2019", "lacasita2019"),
          ("el password nuevo de la compu quedó Verano*55", "Verano*55")]
DUDOSOS = ["Le presté 500 a Chuy el martes", "hoy Yadira se quedó a cerrar", "maria fernanda quedó de pagar",
           "doña Chelo pidió factura", "Yareli llamó dos veces", "la señora Treviño quiere cambio", "el wifi sigue igual que siempre"]


class Fugas(Base):
    prog = "tapa-tus-datos/scripts/tapa.py"

    def sale(self, texto, nombre="notas.txt"):
        a = self.d / nombre; a.write_text(texto, encoding="utf-8")
        r = self.corre(a, "--salida", self.d / "sale")
        return r, open(r["copia"], encoding="utf-8-sig").read()

    def test_claves_en_texto_corrido(self):
        r, t = self.sale("\n".join(x for x, _ in CLAVES))
        for linea, (frase, clave) in zip(t.split("\n"), CLAVES):
            self.assertNotIn(clave, linea, frase)
        self.assertTrue(r["encontro_claves"])

    def test_claves_en_una_columna_de_notas(self):
        r, t = self.sale('Producto,Notas\nModem,"La del wifi es Huellitas2024"\n', "inv.csv")
        self.assertNotIn("Huellitas2024", t)

    def test_lo_dudoso_sale_en_por_revisar(self):
        for i, frase in enumerate(DUDOSOS):
            r, t = self.sale(frase, f"n{i}.txt")
            donde = [x for d in r["por_revisar"] for x in d["donde"]]
            self.assertTrue("renglón 1" in donde or "[" in t, frase)

    def test_ningun_renglon_dudoso_se_esconde(self):
        r, _ = self.sale("\n".join(["hoy Yadira se quedó a cerrar"] * 40))
        self.assertEqual(max(len(d["donde"]) for d in r["por_revisar"]), 40)

    def test_no_inventa_claves(self):
        texto = "El wifi falla en la tarde.\nContratar internet de 200 megas.\nLa red 5G llega en 2027.\nCaja 2 abre 9:30."
        r, t = self.sale(texto)
        self.assertEqual(t, texto)

    def test_no_dana_modelos_folios_ni_cantidades(self):
        texto = ("Router TP-Link AX3000\nAlarma Viper3100 con sirena\nCandado Master 1408\nPago de internet folio INT20260315\n"
                 "Clave interna A10234 tornillo\nCaja fuerte de 4500 pesos\nLa cuenta se abre con 1500 de depósito\nAlarma instalada en 2024\nCompra de alarma 12-05-26")
        r, t = self.sale(texto)
        self.assertEqual(t, texto)
        self.assertFalse(r["encontro_claves"])

    def test_tapar_una_clave_no_calla_las_demas(self):
        for i, frase in enumerate(["Clave wifi Tigre99x, nip de la terminal 4490", "wifi Tigre99x; el otro wifi es lunallena"]):
            r, t = self.sale(frase, f"m{i}.txt")
            self.assertIn("posible contraseña", [d["que"] for d in r["por_revisar"]], frase)

    def test_mas_dudosos(self):
        for i, frase in enumerate(["user: caja1 / Pozole2022", "pw: Abeja77x", "El portón abre con 5512#", "Karely no ha pagado", "Pagó Nacho",
                                   "Le debo a (Kike) 200 pesos", "Yareli: pasar a las 5", "pedido de J. Zambrano"]):
            r, t = self.sale(frase, f"d{i}.txt")
            self.assertTrue(r["por_revisar"] or "[" in t, frase)

    def test_lista_de_concepto_y_valor(self):
        texto = "Concepto,Valor\nClave del wifi,Cacahuate77\nHorario,9 a 6\nRenta,Local centro\nNIP terminal,4490\n"
        r, t = self.sale(texto, "l.csv")
        for x in ("Horario,9 a 6", "Renta,Local centro", "NIP terminal,4490"):
            self.assertIn(x, t)


if __name__ == "__main__":
    unittest.main()
