from io_dades import carregar_json, guardar_csv, mostrar_mapa
from simulador import SimuladorCobertura


def mostrar_resum(estats):
    print(f"Cobertura: {estats['percentatge']}% ({estats['cobertes']}/{estats['total']} cel·les)")
    print(f"Zones mortes: {estats['zones_mortes']}")
    print(f"RSSI mitjà: {estats['mitja']} dBm | RSSI mínim: {estats['minim']} dBm")


def main():
    ruta = input("Fitxer JSON (Enter per planta.json): ")
    if ruta == "":
        ruta = "planta.json"

    try:
        mapa = carregar_json(ruta)
    except Exception as e:
        print("Error en carregar el fitxer:", e)
        return

    llindar_txt = input("Llindar mínim en dBm (Enter per -70): ")
    llindar = float(llindar_txt) if llindar_txt != "" else -70

    sim = SimuladorCobertura(mapa)
    matriu = sim.simular()
    estats = sim.estadistiques(matriu, llindar)

    mostrar_mapa(mapa, matriu, llindar)
    mostrar_resum(estats)

    matriu_final = matriu
    if estats["zones_mortes"] > 0:
        opcio = input("\nVols buscar la ubicació d'un repetidor? (s/n): ").lower()
        if opcio == "s":
            rec = sim.recomanar_repetidor(matriu, llindar)
            if rec is not None:
                print("\nPosició recomanada per al repetidor:", rec["posicio"])
                mostrar_mapa(mapa, rec["matriu"], llindar, rec["posicio"])
                mostrar_resum(rec["estadistiques"])
                matriu_final = rec["matriu"]
            else:
                print("No s'ha pogut millorar la cobertura.")

    exp = input("\nVols exportar el resultat a CSV? (s/n): ").lower()
    if exp == "s":
        guardar_csv(matriu_final, "resultat_rssi.csv")
        print("Resultat guardat a resultat_rssi.csv")


if __name__ == "__main__":
    main()