# Verifica se há folhas suficientes para entregar a quantidade necessária a todos os competidores.

numero_Compet = int(input("Quantos competidores são? "))
fol_p_Compet = int(input("Quantas folhas cada competidor devera receber? "))
fol_Compradas = int(input("Quantad folhas tem? "))

fol_nessce = numero_Compet * fol_p_Compet

if fol_Compradas >=fol_nessce: 
  print("S")
else:
  print("N")