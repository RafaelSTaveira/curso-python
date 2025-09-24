class Banco:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    def adicionar_saldo(self, adicionar_saldo):
        self.saldo += adicionar_saldo
        print(f"Adicionando saldo do {self.titular}. Saldo total: {self.saldo:.2f}")
    def remover_saldo(self, remover_saldo):
        self.saldo -= remover_saldo
        print(f"Removendo saldo de {self.titular}. Saldo total: {self.saldo:.2f}")
        if self.saldo < 0:
            print(f"O saldo de {self.titular} está negativado. Devendo {-(self.saldo):.2f} para o banco")

contas = []
while True:
    print("Escolha uma opção:")
    print("1. Cadastrar uma conta ao Banco")
    print("2. Adicionar saldo de um titular")
    print("3. Remover saldo de um titular")
    print("4. Sair")

    opcao = int(input("Digite o número da opção: "))

    if opcao == 1:
        titular = input("Digite o nome do titular: ")
        saldo = float(input("Digite o saldo do titular: "))
        conta = Banco(titular, saldo)
        contas.append(conta)
        print(f"Conta do {conta.titular} criado com sucesso!")
    if opcao == 2:
        titular_conta = input("Digite o nome do titular da conta: ")
        tiular_encontrado = False
        for conta in contas:
            if conta.titular == titular_conta:
                mais_saldo = float(input(f"Digite a quantidade de saldo a adicionar da conta do titular {conta.titular}: "))
                conta.adicionar_saldo(mais_saldo)
                titular_encontrando = True
                break
            if not tiular_encontrado:
                print("Titular não encontrando")
    if opcao == 3:
        titular_conta = input("Digite o nome do titular da conta: ")
        tiular_encontrado = False
        for conta in contas:
            if conta.titular == titular_conta:
                menos_saldo = float(input(f"Digite a quantidade de saldo a remover da conta do titular {conta.titular}: "))
                conta.remover_saldo(menos_saldo)
                titular_encontrando = True
                break
            if not tiular_encontrado:
                print("Titular não encontrando")
    if opcao == 4:
        print("Saindo")
        break
