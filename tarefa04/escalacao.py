# Estimar quantos gols o time escalado vai fazer na próxima partida.
# O n de gols na proxima partida é igual a média de gols nos jogos recentes.
# n = 0 se o jogador não tiver jogado recentemente.
# Descobrir se a próxima escalação é melhor que as anteriores.
# Comparar o n esperado de gols para a escalação com o n de gols de partidas recentes.
# Entrada:
#   - Número de entradas referentes aos dados dos jogadors;
#   - (Nome do jogador) (data da partida) (n de gols nessa partida);
#   - Lista de nomes dos jogadores escalados (separar com espaço).
# Suposições:
#   - O nome dos jogadores não tem espaços;
#   - As linhas estão ordenadas por data.
# Saída:
#   - Maior número de gols em uma partida recente;
#   - Número de gols esperado.

gols = 0
data = 0
pontuacao = 0

n_de_dados = int(input())
for i in range(n_de_dados):
    mesmo_jogo = True

    gols_antes = gols
    data_antes = data
    pontuacao_antes = pontuacao

    dados = input()
    jogador, data, gols = dados.split()
    




    if data != data_antes:
        mesmo_jogo = False
        pontuacao = gols_antes + gols + pontuacao_antes
    
    if data != data_antes and i > 1:
        




escalados = input().split()


