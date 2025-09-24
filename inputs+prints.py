nome = input("Qual seu nonme?\n")
idade = int(input("Qual sua idade?\n"))
curso = input("Qual seu curso?\n")
nota1 = float(input("Qual sua Nota 1?\n"))
nota2 = float(input("Qual sua Nota 2?\n"))

media = (nota1 + nota2)/2

if media >= 7:
    menssagem = "foi aprovado, parabens!"
else :
    menssagem = "foi reprovado"

print(nome, "de ", idade, "anos, do curso ", curso, menssagem)