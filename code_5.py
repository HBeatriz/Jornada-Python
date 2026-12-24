# Calcula a posição em que o treino termina, considerando a distância desejada e o tamanho da pista.

distancia = float(input("Qual a distância que deseja percorrer? (Em km) "))
pista = float(input("Quantos metros tem a pista? (Em metros) "))

if distancia < 0 or pista <= 0:
    print("Erro: a distância não pode ser negativa e a pista deve ser maior que zero.")
else:
    distancia_metros = distancia * 1000
    ponto_termino = distancia_metros % pista

    print(f"Seu treino termina a {ponto_termino:g} metros do início da volta.")
