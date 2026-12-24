# Lê cinco números e conta quantos são pares, ímpares, positivos e negativos.

par= impar= pos= neg= k= 0
vaalor = []

while k < 5:
   valor = int(input(f"Digite {k+1} ºnumero "))
   vaalor.append(valor)
   k += 1

for valor in vaalor:
    if valor % 2 == 0:
        par += 1
    else:
        
        impar += 1
    if valor > 0:
        pos += 1
    elif valor < 0:
        neg += 1
        
print(f"{par} valor par")
print(f"{impar} valor impar")
print(f"{pos} valor possitivo")
print(f"{neg} valor negativos") 