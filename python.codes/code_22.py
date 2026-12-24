# Define um sensor de temperatura que valida valores numéricos finitos e permite consultar e alterar a temperatura.

import math

class SensorTemperatura:
    def __init__(self, temperatura_inicial=0.0):
        self.definir_temperatura(temperatura_inicial)

    def obter_temperatura(self):
        return self.__temperatura

    def definir_temperatura(self, nova_temperatura):
        if (
            isinstance(nova_temperatura, (int, float))
            and not isinstance(nova_temperatura, bool)
            and math.isfinite(nova_temperatura)
        ):
            self.__temperatura = nova_temperatura
        else:
            raise ValueError(
                "A temperatura deve ser um número válido."
            )


sensor = SensorTemperatura(25.0)
print(f"Temperatura inicial: {sensor.obter_temperatura():.1f} °C")

sensor.definir_temperatura(30.5)
print(f"Temperatura modificada: {sensor.obter_temperatura():.1f} °C")

try:
    sensor.definir_temperatura("quente")
except ValueError as e:
    print(e)
