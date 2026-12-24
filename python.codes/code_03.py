# Calcula o salário com base nas horas trabalhadas e no valor por hora, e exibe os dados informados.

funcionarios = int(input("Quantos funcionarios são?"))
Horas = int(input("Quantas horas trabalhadas?"))
Valor = float(input("Qual o valor que e rebido por hora?"))

salario = Horas * Valor 
print(f"{funcionarios}")
print(f"R$:{salario:.2f} cada")