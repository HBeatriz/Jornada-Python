# Permite repetir a operação e mostra as tabuadas de 1 a 5, de 1 a 10.

while True:
    continuar = input("Deseja continuar a operação? (sim/não): ")
    if continuar == 'sim':
        
        tabuada = 1  
        while tabuada <= 5:  
            print(f"Tabuada do {tabuada}:")     
            numero = 1  
            while numero <= 10:  
                produto = tabuada * numero 
                print(f"{tabuada} x {numero} = {produto}")  
                numero += 1     
            print()  
            tabuada += 1
            
    elif continuar == 'não':
        print("Ok a execussao encerrada.")
        break