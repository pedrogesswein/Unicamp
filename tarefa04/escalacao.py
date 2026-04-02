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

escalados = input().split()

if n_de_dados > 0:
    contagem_jogos = 0
    jogos_distintos = []
    pontuacao_jogo = []

    gols_jogadores = []
    for g in gols:
        gols_jogadores.append(g)
    
    while jogos:
        if jogos[0] not in jogos_distintos:
            contagem_jogos += 1
            jogos_distintos.append(jogos[0])
            pontuacao_jogo.append(gols[0])
            gols.pop(0)
            jogos.pop(0)

        else:
            for y in range(contagem_jogos):
                if jogos[0] == jogos_distintos[y]:
                    jogos.pop(0)
                    pontuacao_jogo[y] += gols[0]
                    gols.pop(0)

    contagem_jogadores = 0
    jogadores_distintos = []
    pontuacao_jogador = []
    participacao_total = []
    
    while jogadores:
        if jogadores[0] not in jogadores_distintos:
            contagem_jogadores += 1
            participacao_total.append(1)
            jogadores_distintos.append(jogadores[0])
            pontuacao_jogador.append(gols_jogadores[0])
            gols_jogadores.pop(0)
            jogadores.pop(0)

        else:
            for h in range(contagem_jogadores):
                if jogadores[0] == jogadores_distintos[h]:    
                    jogadores.pop(0)
                    participacao_total[h] += 1
                    pontuacao_jogador[h] += gols_jogadores[0]
                    gols_jogadores.pop(0)

    maior_pts = 0
    for pts in pontuacao_jogo:
        if pts > maior_pts:
            maior_pts = pts
    print(f"Melhor placar recente: {maior_pts}")

    gols_esperados = 0
    media_de_gols = 0
    medias = []
    for escalado in escalados:
        if escalado in jogadores_distintos:
            n_player = len(jogadores_distintos)
            for p in range(n_player):
                if escalado == jogadores_distintos[p]:
                  media_de_gols = (pontuacao_jogador[p])/(participacao_total[p])
        
            medias.append(media_de_gols)
            gols_esperados = sum(medias)

    print(f"Número de gols esperados: {gols_esperados}")
