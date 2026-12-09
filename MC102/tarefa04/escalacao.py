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

# Aqui é um bloco para separar e classificar as informações de uma única linha de entrada.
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
    
    # Como eu dou .pop() nos elementos de gols[], decidi duplicar a lista para usá-la novamente.
    gols_jogadores = []
    for g in gols:
        gols_jogadores.append(g)
    
    # Aqui eu crio uma nova lista que separa as datas em jogos distintos, ao mesmo tempo que contabiliza a pontuação atrelada àquela partida.
    # Esse bloco vai relacionar os jogos e as pontuações independentemente da ordem de entrada.
    contagem_jogos = 0
    jogos_distintos = []
    pontuacao_jogo = []

    while jogos:
        if jogos[0] not in jogos_distintos:
            contagem_jogos += 1
            jogos_distintos.append(jogos[0])
            pontuacao_jogo.append(gols[0])
            gols.pop(0)
            jogos.pop(0)

        else:
            for y in range(contagem_jogos):
                if jogos:
                    if jogos[0] == jogos_distintos[y]:
                        jogos.pop(0)
                        pontuacao_jogo[y] += gols[0]
                        gols.pop(0)

    # Semelhante ao bloco anterioir, aqui eu separo os jogadores distintos e contabilizo quantos gols cada um fez.
    # Essa contabilização se baseia no fato das listas jogadores_distintos[] e pontuacao_jogadores[] serem paralelas.
    # Aqui, o funcionamento também independe da ordem das entradas.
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
                if jogadores:
                    if jogadores[0] == jogadores_distintos[h]:    
                        jogadores.pop(0)
                        participacao_total[h] += 1
                        pontuacao_jogador[h] += gols_jogadores[0]
                        gols_jogadores.pop(0)

    # Nesse bloco eu parto do fato que a lista pontuacao_jogo[] é paralela a lista jogos_distintos[].
    # Isso significa que cada item na primeira lista corresponde a um jogo diferente. Logo, basta filtrar o maior.
    maior_pts = 0
    for pts in pontuacao_jogo:
        if pts > maior_pts:
            maior_pts = pts
    print(f"Melhor placar recente: {maior_pts}")

    # Em seguida eu analiso a entrada dos jogadores escalados para saber se existem dados acerca das suas participações.
    # Com essa informação, eu as listas pontuacao_jogador[] e participacao_total[] para calcular a média de gols desse jogador.
    # Essas duas listas são paralelas entre si e também com a lista jogadores_distintos.
    gols_esperados = 0
    medias = []
    for escalado in escalados:
        if escalado in jogadores_distintos:
            n_player = len(jogadores_distintos)
            for p in range(n_player):
                if escalado == jogadores_distintos[p]:
                  media_de_gols = (pontuacao_jogador[p])/(participacao_total[p])
            medias.append(media_de_gols)
    #gols_esperados = sum(medias)
    '''
    Correção do uso indevido da função sum().
    '''
    for m in medias:
        gols_esperados += m

    print(f"Número de gols esperados: {gols_esperados}")