def media(notas):
    return sum(notas) / len(notas)

def cabecalho():
    print("\n------------------Relatório Final------------------")
    print(f"{'Nome':<18}{'N1':<6}{'N2':<6}{'N3':<6}{'Média':<8}{'Situação'}")
    print("-"*55)

relatorio = []

while True:

    nome=input("Digite o nome do aluno (ou 'sair' para encerrar): ")
    if nome == 'sair':
        break
    notas = []
    for i in range(1,4):
        nota = float(input(f"Digite a {i} nota de {nome}: "))
        notas.append(nota)
    m = media(notas)
    situacao = "Aprovado" if m >= 6 else "Reprovado"

    relatorio.append([nome, notas[0], notas[1], notas[2], round(m,2), situacao])

cabecalho()
for aluno in relatorio:
    print(f"{aluno[0]:<18}{aluno[1]:<6}{aluno[2]:<6}{aluno[3]:<6}{aluno[4]:<8}{aluno[5]}")