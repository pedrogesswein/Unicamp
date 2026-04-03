# Selecionar a melhor dupla para o ataque.
# Melhor dupla:
#   - Meia com muitas assistências;
#   - Atacante com muitos gols.
# gols_esperados = mínimo entre média_assisências_meia e média_gols_atacante.
# Jogador pode ser tanto meia quanto atacante em jogos diferentes. (uma posição por jogo)
# Se duas duplas tiverem o mesmo n de gols esperados, escolha aquela com um meia com mais assistências. 
# Suponha que não haverão mais empates. 
# Entrada:
#   - Linhas respectivas para cada jogador;
#   - Cada linha tem um nome, o n_médio_de_gols e o n_médio_de_assistências;
#   - As informações são separadas por espaços. 
# Saída:
#   - Uma linha com os nomes da melhor dupla e o n_de_gols_esperados. 

jogadores = []
media_gols = []
media_assistencias = []
while True:
    try:
        jogador, media_gols_jogador, media_assistencias_jogador = input().split()
        jogadores.append(jogador)
        media_gols.append(media_gols_jogador)
        media_assistencias.append(media_assistencias_jogador)

    except EOFError:
        break

n = len(jogadores)
if n < 2:
    print("Não há dados suficienntes para estimar a melhor dupla.")

else:
    duplas = []
    desempate = []
    gols_esperados = []
    for i in range(n):
        for j in range(n):
            d = f"{jogadores[i]} e {jogadores[j]}"

            if (i != j) and (d not in duplas): 
                duplas.append(d)
            
                if media_gols[i] >= media_gols[j]:
                    atacante = media_gols[i]
                else:
                    atacante = media_gols[j]
            
                if media_assistencias[i] >= media_assistencias[j]:
                    meia = media_assistencias[i]
                else:
                    meia = media_assistencias[j]
           
                desempate.append(meia)

                if atacante >= meia:
                    gols_esperados.append(meia)
                else:
                    gols_esperados.append(atacante)

    melhor_dupla = []
    mais_gols_esperados = 0
    p = len(duplas)
    for x in range(p):
        for y in range(p):
            if (x != y):
                if gols_esperados[x] > gols_esperados[y]:
                    m = gols_esperados[x]
                elif gols_esperados[x] < gols_esperados[y]:
                    m = gols_esperados[y]
                else:
                    if desempate[x] > desempate [y]:
                        m = gols_esperados[x]
                    elif desempate[x] < desempate [y]:
                        m = gols_esperados[y]
                    else: 
                        print("Impossível estimar segundo os critérios dados.")
                
                if m > mais_gols_esperados:
                    if m == gols_esperados[x]:             
                        mais_gols_esperados = m
                        melhor_dupla.append(duplas[x])

                        w = len(melhor_dupla)
                        if w > 1:
                            melhor_dupla.pop(0)
    
    print(f"Melhor dupla tem {melhor_dupla[0]} com {mais_gols_esperados} gols esperados.")