# Entradas: 
# - Nome do tipo da bactéria;
# - Duração total do experimento;
# - Temperatura ambiente;
# - Saturação inicial da placa (sempre > 1);
# - A população inicial.
# - Saídas:
# - Tempo decorrido em minutos;
# - População atual a cada minuto;
#       - Seja aumentando ou diminuindo;
# - Mensagem: População extinta:
#       - População total for < 1;

import math

tipo = str(input())
duracao = float(input())
temperatura = float(input())
w = float(input())
n = int(input())

psicrofilos = (tipo == "Psicrófilos") or (tipo == "psicrófilos") or (tipo == "psicrófilo") or (tipo == "psicrofilos") or (tipo == "psicrofilo") or (tipo == "Psicrofilos") or (tipo == "Psicrofilo") or (tipo == "Psicrófilo")
mesofilos = (tipo == "Mesófilos") or (tipo == "mesófilos") or (tipo == "mesofilos") or (tipo == "mesófilo") or (tipo == "mesofilo") or (tipo == "Mesofilos") or (tipo == "Mesófilo") or (tipo == "Mesofilo")
termofilo = (tipo == "Termófilo") or (tipo == "termófilo") or (tipo == "termófilos") or (tipo == "termofilo") or (tipo == "termofilos") or (tipo == "Termófilos") or (tipo == "Termofilo") or (tipo == "Termofilos")

rmax = 1.03526
topt = 0
t_decorrido = 0
alpha = 0.97
beta = 1.6*(10**(-10))

if not (psicrofilos or mesofilos or termofilo):
    print("O nome da bactéria está errado. ")
else:
    if psicrofilos:
        topt = 10
    elif mesofilos:
        topt = 35
    elif termofilo:
        topt = 75

if w < 1:
    print("Saturação inicial insuficiente")
    duracao = 0
elif n < 1:
    print("População extinta.")
else:
    print(f"Após {t_decorrido} minutos: {n}")

while duracao > 0 and n >=1:
    if w >=1:
        t_decorrido += 1
        duracao -= 1
        
        r = rmax*math.e**(-((temperatura - topt)**2)/(topt**2))
        n_antigo = n

        # Caso n*r arredonde para cima:
        if n*r < int(n*r):
            n = int(n*r) -1
        else:
            n = int(n*r)

        # O novo w deve ser calculado a partir do w antigo e do n antigo!!:
        if alpha*w >= beta*n_antigo:
            w = alpha*w - beta*n_antigo
        else:
            w = 0

        print(f"Após {t_decorrido} minutos: {n}")

    elif w < 1:
        t_decorrido += 1
        duracao -= 1

        r = rmax*math.e**(-((temperatura - topt)**2)/(topt**2))
        n_antigo = n

        if n*w*r < int(n*w*r):
            n = int(n*w*r) -1
        else:
            n = int(n*w*r)

        if alpha*w >= beta*n_antigo:
            w = alpha*w - beta*n_antigo
        else:
            w = 0
    
        if n >= 1:
            print(f"Após {t_decorrido} minutos: {n}")
        else:
            print("População extinta.")
            duracao = 0
