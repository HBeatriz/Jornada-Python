# Exibe, para cada número até o limite informado, sequências de múltiplos e valores relacionados.

Numero = int(input("Digite um número: "))

for J in range(1, Numero + 1):
    print(f"{J} {J*2} {J*3}")
    print(f"{J} {J*2 + 1} {J*3 + 1}")

