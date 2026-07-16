def primeira_busca(tempo):
    T_max = tempo[-1]
    divisao_minima = T_max//3
    indices = []
    passado = 0
    if len(tempo) > 3:
        for i, t in enumerate(tempo):
            if len(indices) < 2:
                if t - passado == divisao_minima:
                    indices.append(i)
                    passado += t
                elif t - passado > divisao_minima:
                    if i == 0:
                        indices.append(i)
                    else:    
                        indices.append(i-1)
                        passado += tempo[i-1]
                        if t - passado == divisao_minima:
                            indices.append(i)
                            passado += t

            else:
                indices.append(len(tempo)-1)
                break
    else:
        indices = [0, 1, 2]

    #breakpoint()
    return indices 


def achar_divisoes(tempo):
    indices = primeira_busca(tempo)
    
    n1 = tempo[indices[0]]
    n2 = tempo[indices[1]] - n1
    n3 = tempo[indices[2]] - n2 - n1
    
    maior = max(n1, n2, n3)
    menor = min(n1, n2, n3)
    dif = maior - menor

    # Testando casos com diferentes divisões:
    divisoes = []
    divisoes.append(indices)
    
    #breakpoint()
    if len(tempo) > 3:
        # Aumentando um item no Palco 1
        n1 = tempo[indices[0]+1]
        n2 = tempo[indices[1]] - n1
        maior = max(n1, n2, n3)
        menor = min(n1, n2, n3)
        if dif > maior - menor:
            dif = maior - menor
            indices[0] += 1
            divisoes = []
            divisoes.append(indices)
        elif dif == maior - menor:
            indices[0] += 1
            divisoes.append(indices)
        
        #breakpoint()
        # Aumentando um item no Palco 2 (tirando do Palco 3)
        n1 = tempo[indices[0]]
        n2 = tempo[indices[1]+1] - n1
        n3 = tempo[indices[2]] - n2 - n1
        maior = max(n1, n2, n3)
        menor = min(n1, n2, n3)
        if dif > maior - menor:
            dif = maior - menor
            indices[1] += 1
            divisoes = []
            divisoes.append(indices)
        elif dif == maior - menor:
            indices[1] += 1
            divisoes.append(indices)

        #breakpoint()
        if len(tempo) > 4:
            # Aumentando um item no Palco 1 e no Palco 2
            n1 = tempo[indices[0]+1]
            n2 = tempo[indices[1]+1] - n1
            n3 = tempo[indices[2]] - n2 - n1
            maior = max(n1, n2, n3)
            menor = min(n1, n2, n3)
            if dif > maior - menor:
                dif = maior - menor
                indices[0] += 1
                indices[1] += 1
                divisoes = []
                divisoes.append(indices)
            elif dif == maior - menor:
                indices[0] += 1
                indices[1] += 1
                divisoes.append(indices)

    #breakpoint()
    return divisoes


def saida(bandas, tempo, divisoes):
    maior = 0
    if len(divisoes) > 1:
        i_Palco01 = 0
        i_Palco02 = 0
        maior = 0
        for ordem, quantidade in enumerate(divisoes):
            if quantidade[0] > i_Palco01:
                i_Palco01 = quantidade[0]
                i_Palco02 = quantidade[1]
                maior = ordem
            elif quantidade[0] == i_Palco01:
                if quantidade[1] > i_Palco02:
                    i_Palco02 = quantidade[1]
                    maior = ordem

    palco01 = ''
    for nome in range(0, divisoes[maior][0]+1):
        if nome ==  divisoes[maior][0]:
            palco01 += bandas[nome]
        else:
            palco01 += bandas[nome] + ', ' 
    palco02 = ''
    for nome in range(divisoes[maior][0]+1, divisoes[maior][1]+1):
        if nome ==  divisoes[maior][1]:
            palco02 += bandas[nome]
        else:
            palco02 += bandas[nome] + ', '
    palco03 = ''
    for nome in range(divisoes[maior][1]+1, divisoes[maior][2]+1):
        if nome ==  divisoes[maior][2]:
            palco03 += bandas[nome]
        else:
            palco03 += bandas[nome] + ', '
    
    n1 = tempo[divisoes[maior][0]]
    n2 = tempo[divisoes[maior][1]] - n1
    n3 = tempo[divisoes[maior][2]] - n2 - n1
    maior = max(n1, n2, n3)
    
    print(f"Palco 1: {palco01} ({n1} minutos)")
    print(f"Palco 2: {palco02} ({n2} minutos)")
    print(f"Palco 3: {palco03} ({n3} minutos)")
    print(f"Duração do festival: {maior} minutos")


def main():
    n = int(input())
    bandas = []
    tempo = []
    for item in range(n):
        b, t = input().split()
        bandas.append(b)
        if item == 0:
            tempo.append(int(t))
        else:
            tempo.append(int(t) + tempo[item-1])

    divisoes = achar_divisoes(tempo)

    saida(bandas, tempo, divisoes)

main()