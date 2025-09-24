class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.__salario = salario
    def __str__(self):
        # Completar
        return (f"Funcionário: {self.nome}, Salário: R${self.__salario:.2f}")
        pass
    def get_salario(self):
        # Completar
        return self.__salario
        pass
    def set_salario(self, valor):
        # Completar com validação
        if valor >= 0:
            self.__salario = valor 
        else: 
            print("Salário não pode ser negativo")
        pass
# Exemplo de uso esperado:

f1 = Funcionario("Ana Silva", 3000)
print(f1) # "Funcionário: Ana Silva, Salário: (f1) R$3000.00"
f1.set_salario(3500)
print(f1.get_salario()) # 3500
f1.set_salario(-100) # Não deve alterar o salário
