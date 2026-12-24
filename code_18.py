# Define uma classe de contador que permite incrementar, diminuir e consultar seu valor.

class Contador:
    def __init__(self):
        self.valor = 0

    def incrementar(self):
        self.valor += 1

    def tirar(self):
        self.valor -= 1


    def obter_valor(self):
        return self.valor


contador = Contador()
contador.incrementar()
contador.incrementar()
print(contador.obter_valor())  
contador.tirar()
print(contador.obter_valor()) 
