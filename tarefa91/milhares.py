def milhar_decrescente (numero):
    'Recebe um número inteiro.'
    'Devolve um booleano indicando se ele é ou não um milhar decrescente.'

    if numero//1000 < 1:
        status = True

    else:
        milhares = 0
        num = numero
        while num >= 1:
            milhares += 1
            num = num//1000
            
        continuar = True
        for m in range(milhares):
            if continuar == True:
                decrescente = 1000**((milhares - 1) - m)

                m_antes = numero//decrescente

                numero = numero - m_antes*(decrescente)

                ref = numero
                for d in range(milhares):
                    decrescente_d = 1000**((milhares - 1) - d)

                    if decrescente_d < decrescente:
                        m_depois = ref//decrescente_d

                        if m_depois >= m_antes:
                            status = False
                            continuar = False
                            break

                        else:
                            status = True
                            ref = ref - m_depois*(decrescente_d)

            else:
                break

    return status
        
def saida(status, numero):
    'Recebe o numero e seu valor booleano.'
    'Devolve uma frase dizendo se ele é ou não um milhar decrescente.'

    if status == True:
        print(f"{numero} é um milhar-decrescente ")

    else:
        print(f"{numero} não é um milhar decrescente ")

def main ():
    'Recebe um número (n) de números inteiros.'
    'Identifica se um número é um milhar decrescente ou não.'
    'Devolve uma saída com uma linha para cada (n)'

    n =int(input())
    for i in range(n):
        numero = int(input())

        status = milhar_decrescente(numero)

        saida(status, numero)

main()