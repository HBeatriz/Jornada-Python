# Calcula a distância total multiplicando o número de intervalos pelo tamanho da pista.

intervalos = int(input("Qual e o intervalo de tempo? "))
tamanho = int(input("Qual e o tamanho da pista em km? "))

resultado = intervalos * tamanho 
print(f"A distancia a ser percorrida deve ser {resultado} km de distancia")
