"""Ventas inventadas con respuesta conocida. Nadie de aquí existe."""
import random
from datetime import date, timedelta

FIN = date(2026, 12, 19)
# nombre: (cada cuántos días, días sin venir al final, ticket, producto)
SEGUIDOS = {
    "Lupita Garza": (7, 47, 640, "Café de olla 1 kg"), "Beto Salinas": (14, 71, 1180, "Croquetas 20 kg"),
    "Refaccionaria Nava": (15, 66, 2350, "Cajas de cartón"),
}
ALEJANDO = {"Karla Montes": (14, 24, 820, "Alimento para gato")}
NORMALES = {
    "Ana Ríos": (7, 3, 310, "Café molido"), "Jorge Treviño": (10, 6, 450, "Té de manzanilla"),
    "Marisol Peña": (30, 21, 1500, "Croquetas 20 kg"), "Hugo Cantú": (21, 12, 760, "Café de olla 1 kg"),
    "Diana Leal": (7, 5, 280, "Pan de elote"), "Taller Ocho": (15, 9, 1900, "Cajas de cartón"),
    "Paco Luna": (45, 40, 990, "Croquetas 20 kg"), "Sofía Mata": (12, 0, 520, "Café molido"),
}
OCASIONALES = {"Iván Rey": [120], "Nora Díaz": [150, 90], "Memo Solís": [100, 60, 8]}


def ventas(semilla=7, dias=200):
    r, filas = random.Random(semilla), []
    for grupo in (SEGUIDOS, ALEJANDO, NORMALES):
        for n, (cada, sin, ticket, prod) in grupo.items():
            atras = sin
            while atras < dias:
                filas.append((FIN - timedelta(days=atras), n, round(ticket * r.uniform(.8, 1.2)), prod))
                atras += max(1, cada + r.choice([-1, 0, 0, 1]))
    for n, ds in OCASIONALES.items():
        filas += [(FIN - timedelta(days=d), n, r.randint(150, 900), "Café molido") for d in ds]
    return sorted(filas)
