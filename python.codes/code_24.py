# Gera uma sequência em que cada número de zero até o limite aparece uma quantidade de vezes igual ao próprio número mais um.

def geracao_sequencia(S):
    sequencia = []

    for i in range(S + 1):
        sequencia.extend([i] * (i + 1))

    return sequencia


def main():
    while True:
        user_input = input("Digite um número (ou Enter para sair): ").strip()

        if user_input == "":
            break

        if user_input.isdigit():
            S = int(user_input)
            sequencia = geracao_sequencia(S)

            print(len(sequencia))
            print(" ".join(map(str, sequencia)))
        else:
            print("Digite um número inteiro não negativo válido.")


if __name__ == "__main__":
    main()