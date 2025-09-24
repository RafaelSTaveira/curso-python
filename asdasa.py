class ContaBancaria:
    def __init__(self, saldo_inicial=0):
        self.__saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
        else:
            print("Não é possível depositar valor menor ou igual a zero.")

    def sacar(self, valor):
        if valor <= 0:
            print("Valor inválido para saque.")
        elif valor > self.__saldo:
            print("Saldo insuficiente.")
        else:
            self.__saldo -= valor

    def consultar_saldo(self):
        return self.__saldo

# Exemplo de uso:
conta = ContaBancaria(1000)
print(f"Saldo: R${conta.consultar_saldo():.2f}")  # 1000
conta.depositar(500)
print(f"Saldo: R${conta.consultar_saldo():.2f}")  # 1500
conta.sacar(300)
print(f"Saldo: R${conta.consultar_saldo():.2f}")  # 1200
conta.sacar(2000)  # "Saldo insuficiente"
