from io import StringIO
import sys
import soma_lista_de_compras  # troque pelo nome do seu arquivo

def normalizar(texto):
    return texto.strip()

def rodar_teste(arquivo_entrada, arquivo_saida_esperada):
    with open(arquivo_entrada, encoding="utf-8") as f:
        entrada = f.read()

    with open(arquivo_saida_esperada, encoding="utf-8") as f:
        esperado = f.read()

    stdin_original = sys.stdin
    stdout_original = sys.stdout

    try:
        sys.stdin = StringIO(entrada)
        sys.stdout = StringIO()

        soma_lista_de_compras.main()

        obtido = sys.stdout.getvalue()
    finally:
        sys.stdin = stdin_original
        sys.stdout = stdout_original

    if normalizar(obtido) == normalizar(esperado):
        print(f"{arquivo_entrada}: OK")
    else:
        print(f"{arquivo_entrada}: ERRO")
        print("Esperado:")
        print(repr(esperado))
        print("Obtido:")
        print(repr(obtido))
        print()

def main():
    for i in range(1, 3):
        rodar_teste(
            f"testes/teste{i}.in",
            f"testes/teste{i}.res"
        )

if __name__ == "__main__":
    main()