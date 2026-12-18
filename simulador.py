import math
from models import PuntAcces


class SimuladorCobertura:
    def __init__(self, mapa):
        self.mapa = mapa
        self.pl0 = 40
        self.n = 2.5

    def calcular_rssi(self, ap, x, y):
        distancia = math.sqrt((x - ap.x) ** 2 + (y - ap.y) ** 2)
        if distancia < 1:
            distancia = 1
        perdua = self.mapa.perdua_parets(ap.x, ap.y, x, y)
        rssi = ap.potencia_tx - self.pl0 - 10 * self.n * math.log10(distancia) - perdua
        return round(rssi, 2)

    def simular(self):
        matriu = []
        for y in range(self.mapa.alcada):
            fila = []
            for x in range(self.mapa.amplada):
                millor = -999
                for ap in self.mapa.punts_acces:
                    valor = self.calcular_rssi(ap, x, y)
                    if valor > millor:
                        millor = valor
                fila.append(millor)
            matriu.append(fila)
        return matriu

    def estadistiques(self, matriu, llindar=-70):
        valors = []
        cobertes = 0
        for y in range(self.mapa.alcada):
            for x in range(self.mapa.amplada):
                if not self.mapa.es_paret(x, y):
                    rssi = matriu[y][x]
                    valors.append(rssi)
                    if rssi >= llindar:
                        cobertes += 1

        total = len(valors)
        percentatge = round((cobertes / total) * 100, 2)
        mitja = round(sum(valors) / total, 2)
        minim = round(min(valors), 2)

        return {
            "total": total,
            "cobertes": cobertes,
            "zones_mortes": total - cobertes,
            "percentatge": percentatge,
            "mitja": mitja,
            "minim": minim
        }

    def recomanar_repetidor(self, matriu_actual, llindar=-70):
        estats = self.estadistiques(matriu_actual, llindar)
        if estats["zones_mortes"] == 0:
            return None

        millor_pos = None
        millor_cobertes = estats["cobertes"]
        millor_matriu = None

        for cy in range(self.mapa.alcada):
            for cx in range(self.mapa.amplada):
                if self.mapa.es_paret(cx, cy) or self.mapa.es_punt_acces(cx, cy):
                    continue

                rep = PuntAcces("Repetidor", cx, cy, 20)
                matriu_nova = []
                cobertes = 0

                for y in range(self.mapa.alcada):
                    fila = []
                    for x in range(self.mapa.amplada):
                        nou_rssi = max(matriu_actual[y][x], self.calcular_rssi(rep, x, y))
                        fila.append(nou_rssi)
                        if not self.mapa.es_paret(x, y) and nou_rssi >= llindar:
                            cobertes += 1
                    matriu_nova.append(fila)

                if cobertes > millor_cobertes:
                    millor_cobertes = cobertes
                    millor_pos = (cx, cy)
                    millor_matriu = matriu_nova

        if millor_pos is None:
            return None

        return {
            "posicio": millor_pos,
            "matriu": millor_matriu,
            "estadistiques": self.estadistiques(millor_matriu, llindar)
        }