class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade 
    def calcular_valor_total(self):
        valor = self.quantidade*self.preco
        return valor
    def adicionar_estoque(self, quantidade_adicional):
        self.quantidade += quantidade_adicional
        print(f"Estoque de {self.nome} atualizado. Nova quantidade {self.quantidade}")
    def remover_estoque(self, quantidade_remover):
        if quantidade_remover <= self.quantidade:
            self.quantidade -= quantidade_remover
            print(f"Estoque de {self.nome} atualizado. Nova quantidade {self.quantidade}")
        else:
            print(f"Quantidade para remoção maior que o estoque disponível")

def calcular_valor_total_estoque(produtos):
    total = 0
    for produto in produtos:
        total += produto.calcular_valor_total()
    return total

def criar_produto():
    nome = input("Digite o nome do produto: ")
    preco = float(input(f"Digite o preço de {nome}: "))
    quantidade = int(input(f"Digite a quantidade em estoque de {nome}: "))
    return Produto(nome, preco, quantidade)

def menu():
    produtos = []
    while True:
        print("\nEscolha uma opção:")
        print("1. Criar um novo produto")
        print("2. Adicionar unidades ao estoque")
        print("3. Remover unidades do estoque")
        print("4. Calcular o valor total de todos os produtos")
        print("5. Sair")
        
        opcao = int(input("Digite o número da opção: "))
        
        if opcao == 1:
            produto = criar_produto()
            produtos.append(produto)
            print(f"{produto.nome} foi adicionado ao estoque.")
        
        elif opcao == 2:
            nome_produto = input("Digite o nome do produto para adicionar estoque: ")
            produto_encontrado = False
            for produto in produtos:
                if produto.nome.lower() == nome_produto.lower():
                    quantidade_adicional = int(input(f"Quantas unidades de {produto.nome} deseja adicionar? "))
                    produto.adicionar_estoque(quantidade_adicional)
                    produto_encontrado = True
                    break
            if not produto_encontrado:
                print("Produto não encontrado.")
        
        elif opcao == 3:
            nome_produto = input("Digite o nome do produto para remover estoque: ")
            produto_encontrado = False
            for produto in produtos:
                if produto.nome.lower() == nome_produto.lower():
                    quantidade_remover = int(input(f"Quantas unidades de {produto.nome} deseja remover? "))
                    produto.remover_estoque(quantidade_remover)
                    produto_encontrado = True
                    break
            if not produto_encontrado:
                print("Produto não encontrado.")
        
        elif opcao == 4:
            total = calcular_valor_total_estoque(produtos)
            print(f"\nValor total de todos os produtos em estoque: R${total:.2f}")
        
        elif opcao == 5:
            print("Saindo...")
            break
        
        else:
            print("Opção inválida! Tente novamente.")

menu()

