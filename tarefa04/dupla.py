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

