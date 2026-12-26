"""Arma los archivos de ejemplo de cada skill. Todos los negocios, nombres y cantidades son inventados."""
import csv, random
from datetime import date, timedelta
from pathlib import Path
AQUI = Path(__file__).parent
azar = random.Random(7)


def guarda(nombre, encabezado, filas):
    with open(AQUI / nombre, "w", newline="", encoding="utf-8-sig") as f:
        csv.writer(f).writerows([encabezado, *filas])


PRODUCTOS = {  # nombre: (al día, existencia, días de entrega, piezas por caja, costo, última venta, última compra)
    "Croqueta adulto 20 kg": (3, 14, 6, 1, 640, None, "02/12/2026"),
    "Croqueta cachorro 10 kg": (1.5, 26, 6, 1, 410, None, "02/12/2026"),
    "Arena para gato 10 kg": (4, 90, 4, 4, 95, None, "10/12/2026"),
    "Premios de res 200 g": (5, 31, 9, 12, 38, None, "20/11/2026"),
    "Shampoo antipulgas": (0.25, 48, 10, 6, 82, None, "15/08/2026"),
    "Cama mediana azul": (0.1, 9, 15, 1, 390, "22/07/2026", "04/05/2026"),
    "Transportadora grande": (0.05, 5, 15, 1, 880, "11/08/2026", "18/03/2026"),
    "Correa retráctil": (0.4, 11, 10, 6, 145, None, "05/12/2026"),
}
ini, fin, ventas = date(2026, 7, 1), date(2026, 12, 19), []
for i in range((fin - ini).days + 1):
    dia = ini + timedelta(i)
    if dia.weekday() == 6:
        continue
    for p, (n, *_, ultima, _c) in PRODUCTOS.items():
        if ultima and dia > date(*map(int, reversed(ultima.split("/")))):
            continue
        q = sum(azar.random() < n * (1.6 if dia.weekday() == 5 else 1) / 10 for _ in range(10))
        if ultima and dia.strftime("%d/%m/%Y") == ultima:
            q = 1
        if q:
            ventas.append((dia.strftime("%d/%m/%Y"), p, q))
guarda("ventas-por-producto.csv", ("Fecha", "Producto", "Cantidad"), ventas)
guarda("existencias.csv", ("Producto", "Existencia", "Tarda en llegar (días)", "Piezas por caja", "Costo", "Última compra"),
       [(p, e, d, c, k, uc) for p, (_, e, d, c, k, _, uc) in PRODUCTOS.items()])
guarda("lo-que-te-pidieron.csv", ("Fecha", "Producto", "Te pidieron"),
       [((date(2026, 12, 7) + timedelta(i)).strftime("%d/%m/%Y"), "Guisado del día", n)
        for i, n in enumerate([42, 55, 47, 61, 38, 52, 49, 58, 44, 53, 46, 57])])
guarda("pedido-al-proveedor.csv", ("Producto", "Cantidad", "Precio"),
       [("Harina de trigo 25 kg", 12, 385), ("Azúcar 25 kg", 6, 610), ("Mantequilla 5 kg", 8, 720), ("Levadura 500 g", 20, 68), ("Sal 1 kg", 10, 14)])
guarda("nota-del-proveedor.csv", ("Descripción", "Cant", "P. Unitario", "Importe"),
       [("HARINA DE TRIGO 25KG", 12, 398, 4776), ("Azucar 25 kg", 5, 610, 3050), ("Mantequilla 5kg", 8, 720, 5760), ("Levadura 500g", 20, 68, 1430)])
guarda("clientes-con-entregas.csv", ("Cliente", "Te compra al mes", "Margen", "Entregas", "Costo por entrega"),
       [("Hotel del Centro", 20000, "30%", 16, 350), ("Fonda Lety", 8000, "30%", 2, 350), ("Cafetería Norte", 11000, "28%", 6, 300)])
guarda("datos-personales-de-ejemplo.csv", ("Cliente", "Celular", "Correo", "RFC", "Total", "Nota"),
       [("Lupita Garza", "81 5550 1234", "lupita@ejemplo.com", "GAPL850712AB1", 660, "Entregar en Calle Roble 120, col. Centro"),
        ("Beto Salinas", "81 5550 9876", "beto@ejemplo.com", "SABR790304QX2", 1205, "Lo atiende Lupita Garza"),
        ("Lupita Garza", "81-5550-1234", "", "", 540, "")])
