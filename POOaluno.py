class Aluno:
    def __init__(self, nome, nota1, nota2):
        self.nome = nome
        self.nota1= nota1
        self.nota2= nota2
    def media (self):
        media=(self.nota1 + self.nota2)/2
        return media
    def situacao(self):
        if self.media() < 6:
            situacao = "Reprovado"
        else:
            situacao = "Aprovado"
        return situacao
aluno1 = Aluno("Ana", 8.5, 7.0)
print(f"Média: {aluno1.media()}")
print(f"Situação: {aluno1.situacao()}")

aluno2= Aluno ("Carlos", 4.4, 2.1)
print(f"Média: {aluno2.media()}")
print(f"Situação: {aluno2.situacao()}")
