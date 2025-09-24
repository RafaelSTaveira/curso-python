class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    def comprimentar(self):
        print(f"Olá, meu nome é {self.nome}!")

p1= Pessoa("Rafael", 25)
p2= Pessoa("João", 22)
p3= Pessoa("Maria", 19)

print(p1.nome, p1.idade)
print(p2.nome, p2.idade)
print(p3.nome, p3.idade)

p1.comprimentar()
p2.comprimentar()
p3.comprimentar()