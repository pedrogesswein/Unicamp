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

jogadores = []
jogos = []
gols = []

n_de_dados = int(input())

for i in range(n_de_dados):
    dados = input()
    atleta, data, pontos = dados.split()

    atleta = str(atleta)
    data = str(data)
    pontos = int(pontos)
    
    jogadores.append(atleta)
    jogos.append(data)
    gols.append(pontos)

if i > 0:
    escalados = input().split()
    contagem = -1
    jogos_distintos = []
    pontuacao_jogo = []

    gols_jogadores = []
    for g in gols:
        gols_jogadores.append(g)
    
    j = len(jogos)
    for x in range(j):
        if jogos[0] not in jogos_distintos:
            contagem += 1
            jogos_distintos.append(jogos[0])
            pontuacao_jogo.append(gols[0])
            gols.pop(0)
            jogos.pop(0)

        else:
            for y in range(contagem):
                if jogos[0] == jogos_distintos[y]:
                    jogos.pop(0)
                    pontuacao_jogo[y] += gols[0]
                    gols.pop(0)

    contagem = -1
    jogadores_distintos = []
    pontuacao_jogador = []
    
    w = len(jogadores)
    for z in range(w):
        if jogadores[0] not in jogadores_distintos:
            contagem += 1
            jogadores_distintos.append(jogadores[0])
            pontuacao_jogador.append(gols_jogadores[0])
            gols_jogadores.pop(0)
            jogadores.pop(0)

        else:
            for h in range(contagem):
                if jogadores == jogadores_distintos[h]:    
                    jogadores.pop(0)
                    pontuacao_jogador[h] += gols_jogadores[0]
                    gols_jogadores.pop(0)

    print(jogos_distintos)
    print(pontuacao_jogo)
    print(jogadores_distintos)
    print(pontuacao_jogador)
