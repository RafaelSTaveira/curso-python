class Conta:
    def __init__(self, saldo):
        self.__saldo = saldo
# Getter
    def get_saldo(self):
        return self.__saldo
# Setter
    def set_saldo(self, valor):
        if valor >= 0:
            self.__saldo = valor
        else:
            print("Saldo não pode ser negativo")

# Usando o getter e setter
conta = Conta(1000)
print(conta.get_saldo()) # 1000
conta.set_saldo(1500)
print(conta.get_saldo()) # 1500
conta.set_saldo(2000) # "Saldo não pode ser negativo"
print(conta.get_saldo()) # 1500 (não mudou)


