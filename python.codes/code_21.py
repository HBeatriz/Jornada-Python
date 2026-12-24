# Define uma classe Pessoa que valida e permite consultar ou alterar nome e idade.

class Pessoa:
    def __init__(self, nome, idade):
        self.definir_nome(nome)
        self.definir_idade(idade)

    def obter_nome(self):
        return self.__nome

    def definir_nome(self, nome):
        if isinstance(nome, str) and nome.strip():
            self.__nome = nome
        else:
            raise ValueError("O nome não pode ser vazio.")

    def obter_idade(self):
        return self.__idade

    def definir_idade(self, idade):
        if isinstance(idade, int) and idade >= 0:
            self.__idade = idade
        else:
            raise ValueError("A idade deve ser um inteiro não negativo.")


pessoa = Pessoa("João", 30)

print(pessoa.obter_nome())
print(pessoa.obter_idade())

pessoa.definir_nome("Maria")
pessoa.definir_idade(25)

print(pessoa.obter_nome())
print(pessoa.obter_idade())
