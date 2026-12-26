"""Copia comun/opr_datos.py a cada skill que lo usa, para que cada ZIP funcione solo."""
import pathlib, shutil
raiz = pathlib.Path(__file__).parent
for s in sorted((raiz / "plugins").glob("*/skills/*/scripts")):
    if any("from opr_datos import" in f.read_text(encoding="utf-8") for f in s.glob("*.py")):
        shutil.copy(raiz / "comun/opr_datos.py", s)
        print(s.parent.name)
