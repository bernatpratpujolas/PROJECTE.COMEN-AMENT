import json
import csv
from models import Paret, PuntAcces, MapaPlanta


def carregar_json(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        dades = json.load(f)

    amplada = dades["amplada"]
    alcada = dades["alcada"]
    if amplada <= 0 or alcada <= 0:
        raise ValueError("Les dimensions han de ser positives.")

    parets = []
    for p in dades["parets"]:
        x1, y1, x2, y2 = p["x1"], p["y1"], p["x2"], p["y2"]
        if not (0 <= x1 < amplada and 0 <= y1 < alcada and 0 <= x2 < amplada and 0 <= y2 < alcada):
            raise ValueError("Hi ha una paret fora dels límits del mapa.")
        parets.append(Paret(x1, y1, x2, y2, p["material"]))

    punts_acces = []
    for ap in dades["punts_acces"]:
        x, y = ap["x"], ap["y"]
        if not (0 <= x < amplada and 0 <= y < alcada):
            raise ValueError("Hi ha un punt d'accés fora dels límits.")
        punts_acces.append(PuntAcces(ap["nom"], x, y, ap["potencia_tx"]))

    if len(punts_acces) == 0:
        raise ValueError("Cal almenys un punt d'accés.")

    return MapaPlanta(amplada, alcada, parets, punts_acces)


def guardar_csv(matriu, ruta):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        escriptor = csv.writer(f)
        for fila in matriu:
            escriptor.writerow(fila)


def mostrar_mapa(mapa, matriu, llindar=-70, repetidor=None):
    print("\nMAPA DE COBERTURA WI-FI:")
    for y in range(mapa.alcada):
        linia = ""
        for x in range(mapa.amplada):
            if repetidor == (x, y):
                linia += "R "
            elif mapa.es_punt_acces(x, y):
                linia += "A "
            elif mapa.es_paret(x, y):
                linia += "# "
            else:
                rssi = matriu[y][x]
                if rssi > -55:
                    linia += "@ "
                elif rssi >= llindar:
                    linia += "+ "
                elif rssi >= -85:
                    linia += "- "
                else:
                    linia += ". "
        print(f"{y} | {linia}")
    print("Llegenda: A=AP  R=Repetidor  #=Paret  @=Excel·lent  +=Acceptable  -=Feble  .=Nul·la")