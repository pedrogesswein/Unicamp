# Consegui de primeira!!!

import telemetria

def distancia_total(reconstruidas):
    intervalos = []
    for n in range(1, len(reconstruidas)):
        i1 = reconstruidas[n - 1]
        i2 = reconstruidas[n]

        dt = telemetria.distancia(i1[1], i1[2], i2[1], i2[2])
        intervalos.append(dt)

    distancia_total = sum(intervalos)
    return distancia_total

def distancia_partida(reconstruidas):
    l = len(reconstruidas)
    p1 = reconstruidas[0]
    p2 = reconstruidas[l - 1]
    dp = telemetria.distancia(p1[1], p1[2], p2[1], p2[2])
    return dp

def velocidade_maxima_consecutivas(reconstruidas):
    velocidades = []
    for m in range (1, len(reconstruidas)):
        m1 = reconstruidas[m - 1]
        m2 = reconstruidas[m]

        dv = telemetria.distancia(m1[1], m1[2], m2[1], m2[2])
        v = dv / (m2[0] - m1[0])

        velocidades.append(v)

    v_max_consecutivas = 0
    for speed in velocidades:
        if speed > v_max_consecutivas:
            v_max_consecutivas = speed

    return v_max_consecutivas, velocidades

def distancia_destino(reconstruidas, xf, yf):
    u = len(reconstruidas)
    d1 = reconstruidas[u - 1]
    d2 = (xf, yf)

    dd = telemetria.distancia(d1[1], d1[2], d2[0], d2[1])
    return dd

def proxima_posicao(reconstruidas):
    e = len(reconstruidas)
    e1 = reconstruidas[e - 2]
    e2 = reconstruidas[e - 1]

    epx = (e2[1] + (e2[1] - e1[1]))
    epy = (e2[2] + (e2[2] - e1[2]))

    return epx, epy

def main():
    v_max, leituras = telemetria.ler_trajetoria()
    destino_x, destino_y = input().split()
    dx = float(destino_x)
    dy = float(destino_y)

    status = telemetria.detectar_corrompidas(leituras, v_max)
    reconstruidas = telemetria.reconstruir(leituras, status)

    distancia_total_percorrida = distancia_total(reconstruidas)

    distancia_ao_ponto_de_partida = distancia_partida(reconstruidas)

    velocidade_maxima, velocidades = velocidade_maxima_consecutivas(reconstruidas)

    variacao_maxima = telemetria.max_variacao(velocidades)

    distancia_ao_destino = distancia_destino(reconstruidas, dx, dy)
    
    epx, epy = proxima_posicao(reconstruidas)
    
    
    print(f"Distância total percorrida: {distancia_total_percorrida:.2f}")
    print(f"Distância ao ponto de partida: {distancia_ao_ponto_de_partida:.2f}")
    print(f"Velocidade máxima: {velocidade_maxima:.2f}")
    print(f"Variação máxima de velocidade: {variacao_maxima:.2f}")
    print(f"Distância ao destino: {distancia_ao_destino:.2f}")
    print(f"Próxima posição estimada: {epx:.2f} {epy:.2f}")
 
main()