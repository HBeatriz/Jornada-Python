# Simula um saque usando notas de 50, 20, 10 e 5 reais e informa a quantidade de cada nota.

def simular_saque(valor):
    if valor <= 0:
        print("Erro: o valor do saque deve ser maior que zero.")
        return

    if valor % 5 != 0:
        print("Erro: o valor deve ser múltiplo de 5 para usar as notas disponíveis.")
        return

    notas = [50, 20, 10, 5]
    quantidade_notas = [0, 0, 0, 0]

    for i in range(len(notas)):
        while valor >= notas[i]:
            quantidade_notas[i] += 1
            valor -= notas[i]

    print("Quantidade de notas:")

    for i in range(len(notas)):
        if quantidade_notas[i] > 0:
            print(f"{quantidade_notas[i]} nota(s) de {notas[i]} reais")


try:
    valor_saque = int(input("Digite o valor que deseja sacar (em reais): "))
    simular_saque(valor_saque)
except ValueError:
    print("Erro: digite um valor inteiro válido.")
