class Carro:
    def __init__(self, marca, modelo, ano):
        self.marca=marca
        self.modelo=modelo
        self.ano=ano
    def exibir_dados(self):
        print(f"Seu carro é da marca {self.marca}, do modelo {self.modelo} e do ano {self.ano}")
    

meu_carro= Carro("Toyota", "Corola", "2020")
meu_carro.exibir_dados()