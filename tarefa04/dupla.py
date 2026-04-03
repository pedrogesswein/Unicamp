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
#   - O meia deve vir antes do atacante. 

# Nesse bloco eu estabeleço um loop de input(), que só irá parar após um comando direto do usuário. 
# Também separo as informações do input() em suas respectivas categorias.
jogadores = []
media_gols = []
media_assistencias = []
while True:
    try:
        jogador, media_gols_jogador, media_assistencias_jogador = input().split()
        jogadores.append(jogador)
        media_gols.append(float(media_gols_jogador))
        media_assistencias.append(float(media_assistencias_jogador))

    except EOFError:
        break

# Aqui eu começo o processo de formação de duplas.
n = len(jogadores)
if n < 2:
    print("Não há dados suficienntes para estimar a melhor dupla.")

else:
    # Nessa parte, eu analiso a lista jogadores[] e crio uma nova dupla a cada dois jogadores.
    duplas = []
    desempate = []
    gols_esperados = []
    for i in range(n):
        for j in range(n):
            d = f"{jogadores[i]} e {jogadores[j]}"
            
            if (i != j) and (d not in duplas): 
                
                # Aqui eu separo a posição de cada jogador na dupla com base nas estatísticas dadas.
                if media_gols[i] > media_gols[j]:
                    p_atacante = media_gols[i]
                    p_meia = media_assistencias[j]
                
                elif media_gols[i] < media_gols[j]:
                    p_atacante = media_gols[j]
                    p_meia = media_assistencias[i]

                else:
                    if media_assistencias[i] >= media_assistencias[j]:
                        p_meia = media_assistencias[i]
                        p_atacante = media_gols[j]
                    
                    elif media_assistencias[i] < media_assistencias[j]:
                        p_meia = media_assistencias[j]
                        p_atacante = media_gols[i]
            
                # Aqui eu re-organiso a ordem dos jogadores na dupla, de maneira que o meia apareça primeiro na saída. 
                if p_atacante == media_gols[i]:
                    d = f"{jogadores[j]} e {jogadores[i]}"
                else:
                    d = f"{jogadores[i]} e {jogadores[j]}"
                duplas.append(d)

                # Aqui eu defino o critério de desempate que será utilizado posteriormente.
                # Também comparo as estatísticas dos jogadores da dupla para estimar o n° de gols esperados, do jeito requisitado. 
                desempate.append(p_meia)
                if p_atacante >= p_meia:
                    gols_esperados.append(p_meia)
                else:
                    gols_esperados.append(p_atacante)

    # Nesse bloco eu filtro a melhor dupla dentre todas as duplas possíveis, montadas com os jogadores dados na entrada.
    # Para realizar essa filtragem, eu comparo o n° de gols estimados de cada dupla e mantenho guardada somente aquela com o maior valor. 
    melhor_dupla = []
    mais_gols_esperados = 0
    desempate_atual = 0
    p = len(duplas)
    for x in range(p):
        if gols_esperados[x] > mais_gols_esperados:
            mais_gols_esperados = gols_esperados[x]
            desempate_atual = desempate[x]
            melhor_dupla.append(duplas[x])

        elif gols_esperados[x] == mais_gols_esperados:
            if desempate[x] > desempate_atual:
                mais_gols_esperados = gols_esperados[x]
                desempate_atual = desempate[x]
                melhor_dupla.append(duplas[x])

        y = len(melhor_dupla)
        if y > 1:
            melhor_dupla.pop(0)
        
    print(f"Melhor dupla tem {melhor_dupla[0]} com {mais_gols_esperados} gols esperados.")