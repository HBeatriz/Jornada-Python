# Solicita duas notas válidas entre 0 e 10 e calcula a média delas.

def notas():
    while True:
        nota = float(input("Digite a nota "))
        if 0 <=nota<= 10:
           return nota 
        print("Esta nota não e valida")           

nota_1 = notas()
nota_2 = notas()
print(f"media = {(nota_1 + nota_2) / 2:.2f}")