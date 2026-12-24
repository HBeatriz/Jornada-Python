# Transpõe uma matriz de temperaturas, transformando suas colunas em linhas, e exibe o resultado.

temperaturas = [
    [22, 25, 28, 32],
    [20, 23, 26, 30],
    [18, 22, 25, 29]
]

matriz_transposta = []

for coluna in range(len(temperaturas[0])):
    nova_linha = []

    for linha in range(len(temperaturas)):
        valor = temperaturas[linha][coluna]
        nova_linha.append(valor)

    matriz_transposta.append(nova_linha)

print("Matriz transposta:")

for linha in matriz_transposta:
    print(linha)
