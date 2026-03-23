import math

tipo = str(input("Tipo da bactéria: "))
temperatura_ambiente = float(input("Temperatura ambiente: "))

psicrofilos = (tipo == "Psicrófilos") or (tipo == "psicrófilos")
mesofilos = (tipo == "Mesófilos") or (tipo == "mesófilos")
termofilo = (tipo == "Termófilo") or (tipo == "termófilo")

tmin = 0
tmax = 0
topt = 0

if not (psicrofilos or mesofilos or termofilo):
    print("O nome da bactéria está errado. ")
elif psicrofilos:
    tmin = 0
    tmax = 20
    topt = 10
elif mesofilos:
    tmin = 20
    tmax = 50
    topt = 35
elif termofilo:
    tmin = 50
    tmax = 100
    topt = 75

rmax = 1.03526
r = rmax*math.e**(-((temperatura_ambiente - topt)**2)/(topt**2))
tempo_de_duplicação = math.log(2, r)

if temperatura_ambiente < tmin:
    print("Temperatura muito baixa, aqueça a incubadora.")
elif temperatura_ambiente > tmax:
    print("temperatura muito alta, esfrie a incubadora.")

if tmin <= temperatura_ambiente <= tmax:
    print(f"Taxa de crescimento por minuto: {r:0.4f}")
    if r <= 1:
        print("Não há crescimento exponencial, ajuste a temperatura.")
    else:
        print(f"Tempo de duplicação: {tempo_de_duplicação:0.1f} minutos.")
