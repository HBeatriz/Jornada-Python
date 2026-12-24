# Lê uma matriz 12x12 e calcula a soma ou a média de uma linha escolhida.

L = int(input("Digite a linha (0 a 11): "))
T = input("Digite S para soma ou M para média: ").strip().upper()

matriz = []
print("Digite 12 números por linha, separados por espaço:")

for i in range(12):
    linha = list(map(float, input(f"Linha {i}: ").split()))
    matriz.append(linha)

# Seleciona a linha desejada
linha_escolhida = matriz[L]

# Realiza a operação
if T == 'S':
    resultado = sum(linha_escolhida)
elif T == 'M':
    resultado = sum(linha_escolhida) / 12
else:
    resultado = None
    print("Operação inválida!")

# Exibe o resultado
if resultado is not None:
    print(f"Resultado: {resultado:.1f}")
