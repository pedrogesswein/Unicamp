import telemetria

v_max, leituras = telemetria.ler_trajetoria()

status = telemetria.detectar_corrompidas(leituras, v_max)

print(v_max)
print(leituras)
print(status)
