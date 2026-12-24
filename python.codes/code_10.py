
# Procura o primeiro número entre 1500 e 2700 divisível por 5 e por 7, enquanto o usuário quiser continuar.

while True:
    continuar = input(
        "Deseja saber qual é o número divisível por 5 e 7 "
        "entre 1500 e 2700? (sim/não) "
    ).strip().lower()

    if continuar in ("sim", "s"):
        numero = 1500

        while numero <= 2700:
            if numero % 5 == 0 and numero % 7 == 0:
                print(
                    f"O primeiro número divisível por 5 e 7 "
                    f"entre 1500 e 2700 é: {numero}"
                )
                break

            numero += 1

    elif continuar in ("não", "nao", "n"):
        print("Ok.")
        break

    else:
        print("Resposta inválida. Digite sim ou não.")
