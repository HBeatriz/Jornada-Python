# Conta quantos quartos estão marcados como vazios em uma lista que representa os andares de um hotel.

def quartos_Vaz(fonte):
    return sum(quarto == 'vazio' for andar in fonte for quarto in andar)
hotel = [
         ['ocupado', 'vazio', 'vazio'],
         ['vazio', 'ocupado', 'vazio'],
         ['ocupado', 'ocupado', 'vazio']
         ]
print("Total de quartos disponiveis:", quartos_Vaz(hotel))