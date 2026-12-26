import csv, json, subprocess, sys, tempfile, unittest
from pathlib import Path
from openpyxl import Workbook
RAIZ = Path(__file__).parents[1]


class Base(unittest.TestCase):
    prog = None

    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.d = Path(t.name); self.addCleanup(t.cleanup)

    def csv(self, nombre, enc, filas, sep=",", cod="utf-8"):
        p = self.d / nombre
        with open(p, "w", newline="", encoding=cod) as f:
            csv.writer(f, delimiter=sep).writerows([enc, *filas])
        return p

    def xlsx(self, nombre, filas):
        l = Workbook(); [l.active.append(f) for f in filas]; l.save(self.d / nombre); return self.d / nombre

    def corre(self, *a, ok=True):
        s = subprocess.run([sys.executable, next(RAIZ.glob(f"plugins/*/skills/{self.prog}")), *map(str, a)], capture_output=True, text=True, cwd=self.d)
        self.assertEqual(s.returncode, 0 if ok else 1, s.stdout + s.stderr)
        self.assertEqual(s.stderr, "")
        return json.loads(s.stdout)

    def mal(self, texto, *a):
        self.assertIn(texto, self.corre(*a, ok=False)["error"])
