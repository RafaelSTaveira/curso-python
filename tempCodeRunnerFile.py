class Produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = nome
        self.__preco = preco
        self.__estoque = estoque
    def __str__(self):
        # Completar
        return (f"Produto: {self.__nome}, Preço: R${self.__preco}, Estoque: {self.__estoque}")
    def get_nome(self):
        return self.__nome
    def get_preco(self):
        return self.__preco
    def get_estoque(self):
        return self.__estoque
    def aplicar_desconto(self, percentual):
        if percentual < 0 or percentual > 100:
            print ("Não deve aplicar (inválido)")
        else:
            mult = (100 - percentual)/100
            self.__preco = self.__preco*mult
    
# Exemplo de uso:
p1 = Produto("Notebook", 3500.00, 10)
print(p1) # "Produto: Notebook, Preço: R$3500.00, Estoque: 10"
p1.aplicar_desconto(10) # 10% de desconto
print(p1.get_preco()) # 3150.00
p1.aplicar_desconto(-5) # Não deve aplicar (inválido)
p1.aplicar_desconto(110) # Não deve aplicar (inválido)