import math

tipo = str(input("Tipo de bactéria: "))
temperatura_ambiente = float(input("Temperatura ambiente: "))

psicrofilos = (tipo == "Psicrófilos") or (tipo == "psicrófilos") or (tipo == "psicrófilo") or (tipo == "psicrofilos") or (tipo == "psicrofilo") or (tipo == "Psicrofilos") or (tipo == "Psicrofilo") or (tipo == "Psicrófilo")
mesofilos = (tipo == "Mesófilos") or (tipo == "mesófilos") or (tipo == "mesofilos") or (tipo == "mesófilo") or (tipo == "mesofilo") or (tipo == "Mesofilos") or (tipo == "Mesófilo") or (tipo == "Mesofilo")
termofilo = (tipo == "Termófilo") or (tipo == "termófilo") or (tipo == "termófilos") or (tipo == "termofilo") or (tipo == "termofilos") or (tipo == "Termófilos") or (tipo == "Termofilo") or (tipo == "Termofilos")

tmin = 0
tmax = 0
topt = 0

if not (psicrofilos or mesofilos or termofilo):
    print("O nome da bactéria está errado. ")
else:
    if psicrofilos:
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
    
    if temperatura_ambiente < tmin:
        print("Temperatura muito baixa, aqueça a incubadora.")
    elif temperatura_ambiente > tmax:
        print("Temperatura muito alta, resfrie a incubadora.")
    elif tmin <= temperatura_ambiente <= tmax:
        rmax = 1.03526
        r = rmax*math.e**(-((temperatura_ambiente - topt)**2)/(topt**2))
        print(f"Taxa de crescimento por minuto: {r:0.4f}")
        if r <= 1:
            print("Não há crescimento exponencial, ajuste a temperatura.")
        else:
            tempo_de_duplicação = math.log(2, r)
            print(f"Tempo de duplicação: {tempo_de_duplicação:0.1f} minutos.")
