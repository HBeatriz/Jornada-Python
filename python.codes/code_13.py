# Calcula e apresenta os valores da sequência de Fibonacci para várias entradas.

def sequencia(J):
    a, b = 0, 1
    for _ in range(J):
        a, b = b, a + b
    return a


Teste = int(input("Digite um numero de teste "))

for _ in range(Teste):
    J = int(input("Digite um numero "))
    print(f"Fib({J}) = {sequencia(J)}")
