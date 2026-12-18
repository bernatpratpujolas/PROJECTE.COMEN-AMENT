import unittest
from models import Paret, PuntAcces, MapaPlanta
from simulador import SimuladorCobertura


class TestWiFi(unittest.TestCase):
    def test_rssi_sense_parets(self):
        ap = PuntAcces("AP1", 1, 1, 20)
        mapa = MapaPlanta(5, 5, [], [ap])
        sim = SimuladorCobertura(mapa)
        self.assertEqual(sim.calcular_rssi(ap, 2, 1), -20.0)

    def test_atenuacio_paret(self):
        ap = PuntAcces("AP1", 1, 2, 20)
        paret = Paret(3, 0, 3, 4, "formigo")
        mapa_sense = MapaPlanta(6, 5, [], [ap])
        mapa_amb = MapaPlanta(6, 5, [paret], [ap])
        rssi1 = SimuladorCobertura(mapa_sense).calcular_rssi(ap, 5, 2)
        rssi2 = SimuladorCobertura(mapa_amb).calcular_rssi(ap, 5, 2)
        self.assertAlmostEqual(rssi1 - rssi2, 12.0, places=2)

    def test_material_incorrecte(self):
        with self.assertRaises(ValueError):
            Paret(0, 0, 0, 3, "vidre")

    def test_recomanar_repetidor(self):
        ap = PuntAcces("AP1", 0, 2, 20)
        paret = Paret(4, 0, 4, 4, "formigo")
        mapa = MapaPlanta(10, 5, [paret], [ap])
        sim = SimuladorCobertura(mapa)
        matriu = sim.simular()
        estats_abans = sim.estadistiques(matriu, -65)
        rec = sim.recomanar_repetidor(matriu, -65)
        self.assertIsNotNone(rec)
        self.assertGreater(rec["estadistiques"]["percentatge"], estats_abans["percentatge"])


if __name__ == "__main__":
    unittest.main()