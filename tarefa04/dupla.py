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
    combinacoes = 1
    fatorial = 1
    if n % 2 == 0:
        if n != 2:
            for f in range(2, (n-1), 2):
                fatorial *= (f - 1)*f
            for i in range(2, (n + 1), 2):
                combinacoes *= ((i - 1)*i)
    
    elif n == 3:
        for i in range(3, (n + 1), 2):
            combinacoes *= ((i - 1)*i)
    
    else:
        for f in range(3, (n-1), 2):
            fatorial *= (f - 1)*f
        for i in range(3, (n + 1), 2):
            combinacoes = combinacoes*((i - 1)*i)

    combinacoes_totais = combinacoes/(2*fatorial)
        
duplas = []
desempate = []
gols_esperados = []
n = len(jogadores)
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

            if atacante > meia:
                gols_esperados.append(meia)
            else:
                gols_esperados.append(atacante)
                
            mg = media_gols[i] + media_gols[j]
            ma = media_assistencias[i] + media_assistencias[j]
            mfinal_gols.append(mg)
            mfinal_assistencias.append(ma)

maior_ma = 0
maior_mg = 0
melhor_dupla = []
p = len(duplas)
for h in range(p):
    if (mfinal_gols[h] > maior_mg) or (mfinal_assistencias[h] > maior_ma):
        maior_mg = mfinal_gols[h]
        maior_ma = mfinal_assistencias[h]
        melhor_dupla.append(duplas[h])

    elif 

        x = len(melhor_dupla)
        if x > 1:
            melhor_dupla.pop(0)

print(f"Melhor dupla tem {melhor_dupla[0]} com ")



            




