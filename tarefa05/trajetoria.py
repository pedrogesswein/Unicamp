import telemetria

def main():
    v_max, leituras = telemetria.ler_trajetoria()

    status = telemetria.detectar_corrompidas(leituras, v_max)

    reconstruidas = telemetria.reconstruir(leituras, status)

    for r in range(len(reconstruidas)):
        saída = reconstruidas[r]

        print(f"{saída[0]:.0f} {saída[1]:.2f} {saída[2]:.2f}")

main()
