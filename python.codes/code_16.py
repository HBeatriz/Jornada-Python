# Gera e imprime uma matriz numérica em camadas, com valores que aumentam das bordas para o centro.

Numero = int(input("Digite um número: "))

for H in range(Numero):
        linha = [min(H, K, Numero - 1 - H, Numero - 1 - K) + 1 for K in range(Numero)]
        print(*[f"{num:3}" for num in linha])
    