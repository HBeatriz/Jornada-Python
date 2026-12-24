# Soma os números ímpares que estão estritamente entre dois valores informados.

valor_i = int(input("Digite um numero "))
valor_f = int(input("Digite um numero "))

valor_i, valor_f = min(valor_i, valor_f), max(valor_i, valor_f)
    
impar = 0
for numero in range(valor_i + 1, valor_f):
  if numero %2 !=0:
      impar += numero
      
      
print(f"Somatoria de todos os ímpares entre {valor_i} e {valor_f} é: {impar}")