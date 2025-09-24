class Animal:
    def __init__(self, nome, idade, especie):
        self.nome = nome
        self.idade = idade
        self.especie = especie
    def emitir_som(self):
        return "Som genérico de animal"
    def info(self):
        return f"{self.nome}, {self.idade} anos, {self.especie}"
class Mamifero(Animal):
    def __init__(self, nome, idade, especie, pelagem):
        super().__init__(nome, idade, especie)
        self.pelagem = pelagem
    def emitir_som(self):
        return f"{self.nome} solta um rugido"
# Implementar métodos específicos
class Ave(Animal):
    def __init__(self, nome, idade, especie, penas):
        super().__init__(nome, idade, especie)
        self.penas = penas
    def emitir_som(self):
        return f"{self.nome} solta um pio"

class Reptil(Animal):
    def __init__(self, nome, idade, especie, escama):
        super().__init__(nome, idade, especie)
        self.escama = escama
    def emitir_som(self):
        return f"{self.nome} solta um som baixo"
  # Implementar métodos específicos

# Criando os objetos
leao = Mamifero("Leão", 8, "Panthera leo", "densa")
passaro = Ave("Canário", 2, "Serinus canaria", "amarelas")
cobra = Reptil("Cobra", 5, "Serpente", "brilhantes")

# Testando
animais = [leao, passaro, cobra]

for animal in animais:
    print(animal.info())
    print(animal.emitir_som())
