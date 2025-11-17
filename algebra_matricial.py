# algebra_matricial.py

import numpy as np

def menu():
    print("\n--- MENU DE OPERAÇÕES MATRICIAIS ---")
    print("1. Soma de matrizes")
    print("2. Subtração de matrizes")
    print("3. Multiplicação de matrizes")
    print("4. Transposta de matriz")
    print("5. Determinante de matriz")
    print("6. Inversa de matriz")
    print("0. Sair")

def ler_matriz(nome="Matriz"):
    linhas = int(input(f"Número de linhas da {nome}: "))
    colunas = int(input(f"Número de colunas da {nome}: "))
    print(f"Digite os elementos da {nome} (linha por linha, separados por espaço):")
    matriz = []
    for i in range(linhas):
        linha = list(map(float, input(f"Linha {i+1}: ").split()))
        matriz.append(linha)
    return np.array(matriz)

def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            A = ler_matriz("Matriz A")
            B = ler_matriz("Matriz B")
            if A.shape == B.shape:
                print("Resultado da soma:\n", A + B)
            else:
                print("Erro: Matrizes devem ter o mesmo tamanho.")

        elif opcao == "2":
            A = ler_matriz("Matriz A")
            B = ler_matriz("Matriz B")
            if A.shape == B.shape:
                print("Resultado da subtração:\n", A - B)
            else:
                print("Erro: Matrizes devem ter o mesmo tamanho.")

        elif opcao == "3":
            A = ler_matriz("Matriz A")
            B = ler_matriz("Matriz B")
            try:
                print("Resultado da multiplicação:\n", np.dot(A, B))
            except ValueError:
                print("Erro: Dimensões incompatíveis para multiplicação.")

        elif opcao == "4":
            A = ler_matriz("Matriz")
            print("Transposta:\n", A.T)

        elif opcao == "5":
            A = ler_matriz("Matriz")
            if A.shape[0] == A.shape[1]:
                print("Determinante:", round(np.linalg.det(A), 2))
            else:
                print("Erro: A matriz precisa ser quadrada.")

        elif opcao == "6":
            A = ler_matriz("Matriz")
            if A.shape[0] == A.shape[1]:
                try:
                    print("Inversa:\n", np.linalg.inv(A))
                except np.linalg.LinAlgError:
                    print("Erro: Matriz não é inversível.")
            else:
                print("Erro: A matriz precisa ser quadrada.")

        elif opcao == "0":
            print("Encerrando o programa.")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
