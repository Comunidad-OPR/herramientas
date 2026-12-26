import csv, json, subprocess, sys, tempfile, unittest
from pathlib import Path
from openpyxl import Workbook, load_workbook
sys.path.insert(0, str(Path(__file__).parent))
from datos import ventas, SEGUIDOS, ALEJANDO
RAIZ = Path(__file__).parents[1]
PROG = RAIZ / "plugins/opr-clientes/skills/recupera-clientes/scripts/analiza.py"


class Prueba(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.d = Path(self.t.name)
        self.addCleanup(self.t.cleanup)

    def csv(self, filas, enc=("Fecha", "Cliente", "Total", "Producto"), sep=",", cod="utf-8"):
        p = self.d / "v.csv"
        with open(p, "w", newline="", encoding=cod) as f:
            csv.writer(f, delimiter=sep).writerows([enc, *filas])
        return p

    def corre(self, *a, ok=True):
        s = subprocess.run([sys.executable, PROG, *map(str, a)], capture_output=True, text=True, cwd=self.d)
        self.assertEqual(s.returncode, 0 if ok else 1, s.stdout + s.stderr)
        return json.loads(s.stdout)

    def nombres(self, r, g="se_fueron"): return {c["cliente"] for c in r[g]}
    def tipos(self, r): return {a["tipo"] for a in r["avisos"]}

    def test_encuentra_justo_a_los_que_se_fueron(self):
        r = self.corre(self.csv([(f.strftime("%d/%m/%Y"), n, t, p) for f, n, t, p in ventas()]))
        self.assertEqual(self.nombres(r), set(SEGUIDOS))
        self.assertEqual(self.nombres(r, "se_estan_alejando"), set(ALEJANDO))
        self.assertEqual(r["pocas_compras"], 3)

    def test_muchas_semillas(self):
        for s in range(25):
            r = self.corre(self.csv([(f.isoformat(), n, t, p) for f, n, t, p in ventas(s)]))
            self.assertEqual(self.nombres(r), set(SEGUIDOS), s)

    def test_monto_al_mes(self):
        filas = [(f"2026-0{m}-01", "Ana", 1000, "x") for m in range(1, 7)] + [("2026-12-01", "Otro", 5, "x")]
        c = self.corre(self.csv(filas))["se_fueron"][0]
        self.assertAlmostEqual(c["compraba_al_mes"], 1000, delta=40)

    def test_excel_sucio(self):
        l = Workbook(); l.active.title = "Portada"; l.active["A1"] = "Mi tienda"
        h = l.create_sheet("Ventas 2026"); h.append(["Reporte de ventas"]); h.append([])
        h.append(["Folio", "Fecha de venta", "Nombre del cliente", "Teléfono", "Producto", "Importe total", "Estatus"])
        for i, (f, n, t, p) in enumerate(ventas()):
            n = n.upper() if i % 3 == 0 else f"  {n} " if i % 3 == 1 else n.replace("í", "i")
            h.append([i, f, n, "8100000000", p, f"${t:,.2f}", "Pagada"])
        h.append([999, ventas()[-1][0], "Lupita Garza", "", "x", "$100.00", "Cancelada"])
        h.append([None, "pendiente", "Alguien", "", "x", "$5", "Pagada"])
        h.append([None, ventas()[-1][0], "Público en general", "", "x", "$80", "Pagada"])
        h.append([None, "TOTAL", None, None, None, "$99,999.00", None])
        p = self.d / "v.xlsx"; l.save(p); r = self.corre(p)
        self.assertEqual({n.strip().lower() for n in self.nombres(r)}, {n.lower() for n in SEGUIDOS})
        self.assertLessEqual({"canceladas", "renglones_sin_leer", "sin_nombre", "datos_privados"}, self.tipos(r))
        self.assertEqual(next(a for a in r["avisos"] if a["tipo"] == "renglones_sin_leer")["cuantos"], 1)
        self.assertNotIn("8100000000", json.dumps(r))

    def test_csv_punto_y_coma_latin(self):
        r = self.corre(self.csv([(f.strftime("%d-%b-%y").lower().replace("jan", "ene").replace("apr", "abr")
                                  .replace("aug", "ago").replace("dec", "dic"), n, t, p) for f, n, t, p in ventas()],
                                 sep=";", cod="cp1252"))
        self.assertEqual(self.nombres(r), set(SEGUIDOS))

    def test_mes_primero_y_fechas_dudosas(self):
        r = self.corre(self.csv([(f.strftime("%m/%d/%Y"), n, t, p) for f, n, t, p in ventas()]))
        self.assertEqual(self.nombres(r), set(SEGUIDOS))
        r = self.corre(self.csv([(f"0{d}/0{m}/2026", "Ana", 5, "x") for m in range(1, 6) for d in (1, 5)]))
        self.assertIn("fechas_dudosas", self.tipos(r))

    def test_nombres_parecidos_se_preguntan_y_se_unen(self):
        filas = [(f.isoformat(), n, t, p) for f, n, t, p in ventas()] + [("2026-12-18", "Lupita Garsa", 600, "x")]
        p = self.csv(filas); r = self.corre(p)
        self.assertIn("nombres_parecidos", self.tipos(r)); self.assertIn("Lupita Garza", self.nombres(r))
        self.assertNotIn("Lupita Garza", self.nombres(self.corre(p, "--unir", "Lupita Garza=Lupita Garsa")))

    def test_devolucion_no_es_visita(self):
        filas = [(f.isoformat(), n, t, p) for f, n, t, p in ventas()] + [("2026-12-18", "Beto Salinas", "-500", "x")]
        self.assertIn("Beto Salinas", self.nombres(self.corre(self.csv(filas))))

    def test_quien_regreso(self):
        filas = [(f.isoformat(), n, t, p) for f, n, t, p in ventas()]
        self.corre(self.csv(filas), "--excel", "antes.xlsx")
        r = self.corre(self.csv([*filas, ("2027-01-05", "Beto Salinas", 900, "x")]), "--anterior", "antes.xlsx")
        self.assertEqual({c["cliente"] for c in r["seguimiento"] if c["regreso"]}, {"Beto Salinas"})
        self.assertEqual(len(r["seguimiento"]), 4)

    def test_nombre_que_no_se_lee(self):
        r = self.corre(self.csv([("2026-12-01", "??? (no se lee)", 5, ""), ("2026-12-02", "Ana", 5, "")]))
        self.assertIn("sin_nombre", self.tipos(r)); self.assertEqual(r["resumen"]["clientes"], 1)

    def test_nadie_se_fue(self):
        r = self.corre(self.csv([(f.isoformat(), n, t, p) for f, n, t, p in ventas() if n not in SEGUIDOS]))
        self.assertEqual(r["se_fueron"], [])

    def test_errores_que_se_entienden(self):
        self.assertIn("Encabezados que veo", self.corre(self.csv([(1, 2)], ("Folio", "Cosa")), ok=False)["error"])
        self.assertIn("después", self.corre(self.csv([("2026-12-01", "A", 1, "")]), "--hoy", "2026-01-01", ok=False)["error"])

    def test_excel_de_salida(self):
        filas = [(f.isoformat(), n, t, "=1+1" if n == "Lupita Garza" else p) for f, n, t, p in ventas()]
        (self.d / "m.json").write_text(json.dumps({n: f"Hola, {n}. ¿Todo bien?" for n in [*SEGUIDOS, *ALEJANDO]}))
        self.corre(self.csv(filas), "--mensajes", "m.json", "--excel", "s.xlsx")
        l = load_workbook(self.d / "s.xlsx")
        self.assertEqual(l.sheetnames, ["Escríbeles", "Todavía a tiempo", "Todos", "Cómo se calculó"])
        h = l["Escríbeles"]
        self.assertEqual({h.cell(i, 1).value for i in range(5, 8)}, set(SEGUIDOS))
        self.assertTrue(all("¿Todo bien?" in h.cell(i, 7).value for i in range(5, 8)))
        self.assertFalse(any(c.data_type == "f" for hh in l for f in hh for c in f))


if __name__ == "__main__":
    unittest.main()
