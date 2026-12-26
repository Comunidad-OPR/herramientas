"""Arma dist/: un ZIP por skill y uno por plugin, listos para subir a Claude."""
import pathlib, re, zipfile
raiz = pathlib.Path(__file__).parent
dist = raiz / "dist"
dist.mkdir(exist_ok=True)


def cabecera(f):
    t = f.read_text(encoding="utf-8")
    assert "\u2014" not in t, f
    n, d = (re.search(rf"^{c}: (.+)$", t, re.M).group(1).strip() for c in ("name", "description"))
    assert n in (f.stem, f.parent.name) and len(n) <= 64 and len(d) <= 1024 and "<" not in d, (n, len(d))


def zipea(carpeta, destino, prefijo):
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(carpeta.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and f.name != "README.md":
                z.write(f, prefijo + str(f.relative_to(carpeta)))
        if not (carpeta / "LICENSE").exists():
            z.write(raiz / "LICENSE", prefijo + "LICENSE")
    print(destino.name, destino.stat().st_size)


for p in sorted((raiz / "plugins").iterdir()):
    for a in p.glob("agents/*.md"):
        cabecera(a)
    for s in sorted((p / "skills").iterdir()):
        cabecera(s / "SKILL.md")
        zipea(s, dist / f"{s.name}.zip", s.name + "/")
    zipea(p, dist / f"{p.name}.zip", "")
