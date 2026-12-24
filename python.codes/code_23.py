# Define um termômetro com métodos para informar e converter temperaturas entre Celsius e Fahrenheit.

class Termometro:
    def __init__(self, temperatura_celsius=0.0):
        self.temperatura_celsius = temperatura_celsius

    def definir_celsius(self, temperatura_celsius):
        self.temperatura_celsius = temperatura_celsius

    def definir_fahrenheit(self, temperatura_fahrenheit):
        self.temperatura_celsius = (temperatura_fahrenheit - 32) * 5 / 9

    def obter_celsius(self):
        return self.temperatura_celsius

    def obter_fahrenheit(self):
        return (self.temperatura_celsius * 9 / 5) + 32


termometro = Termometro()
termometro.definir_celsius(25)

print(f"Temperatura em Celsius: {termometro.obter_celsius()}")
print(f"Temperatura em Fahrenheit: {termometro.obter_fahrenheit()}")

termometro.definir_fahrenheit(98.6)

print(f"Temperatura em Celsius: {termometro.obter_celsius()}")
print(f"Temperatura em Fahrenheit: {termometro.obter_fahrenheit()}")


