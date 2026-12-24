# Define uma classe para controlar o estado de uma lâmpada e permite ao usuário ligá-la ou desligá-la.

class ClasseLampada:
    def __init__(self, ligado=True, desligado=False):
        self.ligado = ligado
        self.desligado = desligado

    def set_ligado(self, ligado):
        self.ligado = ligado
        self.desligado = not ligado

    def set_desligado(self, desligado):
        self.desligado = desligado
        self.ligado = not desligado

    def self_ligado(self):
        return self.ligado

    def self_desligado(self):
        return not self.ligado

def lig_desl(lampada):
    if lampada.self_ligado():
        print("A lâmpada está ligada.")
    else:
        print("A lâmpada está desligada.")


lampada = ClasseLampada(ligado=True)

while True:
    lig_desl(lampada)
    luz = input("Você quer ligar a lâmpada? 'sim' ou 'não'):")

    if luz == 'sim':
        lampada.set_ligado(True)
        lig_desl(lampada)  
    elif luz == 'não':
        lampada.set_desligado(True)
        lig_desl(lampada)  
        break
    