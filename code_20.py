# Implementa uma conta bancária com consulta de saldo, depósito e saque com validação dos valores.

class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0.0):
        if saldo_inicial < 0:
            raise ValueError("O saldo inicial não pode ser negativo.")

        self.titular = titular
        self._saldo = saldo_inicial

    def obter_saldo(self):
        return self._saldo

    def depositar(self, quantia):
        if isinstance(quantia, (int, float)) and quantia > 0:
            self._saldo += quantia
            return True
        return False

    def sacar(self, quantia):
        if (isinstance(quantia, (int, float))
                and 0 < quantia <= self._saldo):
            self._saldo -= quantia
            return True
        return False


conta = ContaBancaria("João", 100.0)

print(f"Titular: {conta.titular}")
print(f"Saldo inicial: R$ {conta.obter_saldo():.2f}")

if conta.depositar(50):
    print("Depósito realizado com sucesso.")
else:
    print("Depósito inválido.")

if conta.sacar(30):
    print("Saque realizado com sucesso.")
else:
    print("Saque inválido ou saldo insuficiente.")

print(f"Saldo final: R$ {conta.obter_saldo():.2f}")
