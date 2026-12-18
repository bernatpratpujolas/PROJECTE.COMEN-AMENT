ATENUACIO = {
    "pladur": 3,
    "mao": 6,
    "formigo": 12
}


class Paret:
    def __init__(self, x1, y1, x2, y2, material):
        material = material.lower()
        if material not in ATENUACIO:
            raise ValueError("Material desconegut: " + material)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.material = material
        self.atenuacio = ATENUACIO[material]

    def conte_punt(self, x, y):
        if self.x1 == self.x2:
            return x == self.x1 and min(self.y1, self.y2) <= y <= max(self.y1, self.y2)
        if self.y1 == self.y2:
            return y == self.y1 and min(self.x1, self.x2) <= x <= max(self.x1, self.x2)
        return False

    def interseca(self, ax, ay, bx, by):
        # Paret vertical
        if self.x1 == self.x2:
            if (ax < self.x1 < bx) or (bx < self.x1 < ax):
                t = (self.x1 - ax) / (bx - ax)
                y_creuament = ay + t * (by - ay)
                return min(self.y1, self.y2) <= y_creuament <= max(self.y1, self.y2)
        # Paret horitzontal
        elif self.y1 == self.y2:
            if (ay < self.y1 < by) or (by < self.y1 < ay):
                t = (self.y1 - ay) / (by - ay)
                x_creuament = ax + t * (bx - ax)
                return min(self.x1, self.x2) <= x_creuament <= max(self.x1, self.x2)
        return False


class PuntAcces:
    def __init__(self, nom, x, y, potencia_tx=20):
        self.nom = nom
        self.x = x
        self.y = y
        self.potencia_tx = potencia_tx


class MapaPlanta:
    def __init__(self, amplada, alcada, parets, punts_acces):
        self.amplada = amplada
        self.alcada = alcada
        self.parets = parets
        self.punts_acces = punts_acces

    def dins_limits(self, x, y):
        return 0 <= x < self.amplada and 0 <= y < self.alcada

    def es_paret(self, x, y):
        for p in self.parets:
            if p.conte_punt(x, y):
                return True
        return False

    def es_punt_acces(self, x, y):
        for ap in self.punts_acces:
            if ap.x == x and ap.y == y:
                return True
        return False

    def perdua_parets(self, x1, y1, x2, y2):
        total = 0
        for p in self.parets:
            if p.interseca(x1, y1, x2, y2):
                total += p.atenuacio
        return total