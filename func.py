def soma (a,b):
    return a + b

def divisão (a,b):
    if (b == 0):
        return print("b nunca pode ser zero")
    else:
        return a/b

def potencia(a,b):
    return a**b
def media(numeros):
     if len(numeros) == 0:
          return 0
     else:
          return sum(numeros)/len(numeros)
def mensagem(nome,curso):
     print (f"Olá {nome}! Bem vindo ao curso de {curso}.")
def area(a,b):
     return a*b
def conversor(a):
     return (a*9/5)+32
def saudacao(nome,hora):
     if hora >= 6 and hora < 12:
          print(f"Bom dia, {nome}!")
     elif hora >= 12 and hora < 18:
          print(f"Boa tarde, {nome}")
     else:
          print(f"Boa noite, {nome}")
def escola(nome, numeros):
     if media(numeros) >= 7:
          print(f"Aluno {nome}, média {media(numeros)} - Situação: Aprovado")
     else:
          print(f"Aluno {nome}, média {media(numeros)} - Situação: Reprovado")
if __name__ == '__main__':
        print("Digite 1 para soma")
        print("Digite 2 para divisão")
        print("Digite 3 para potência")
        print("Digite 4 para média")
        print("Digite 5 para mensaggem personalizada")
        print("Digite 6 para calcular a área do retângulo")
        print("Digite 7 para converter Celsius para Fahrenheit")
        print("Digite 8 para saudação")
        print("Digite 9 para média escolar")

        num = int(input("Digite a opção: "))

        if (num == 1): 
             i=float(input("Digite o primeiro número: "))
             j=float(input("Digite o segundo número: "))
             r=soma(i,j)
             print(f"A soma de {i} com {j} é {r:.2f}")
        if (num == 2): 
             i=float(input("Digite o primeiro número: "))
             j=float(input("Digite o segundo número: "))
             r=divisão(i,j)
             print(f"A divisão de {i} por {j} é {r:.2f}")
        if (num == 3): 
             i=float(input("Digite o primeiro número: "))
             j=float(input("Digite a potência: "))
             r=potencia(i,j)
             print(f"A potência de {i} por {j} é {r:.2f}")
        if (num == 4): 
             entrada = input("Digite os números separados por espaço: ")
             numeros = [float(num) for num in entrada.split()]
             resultado = media(numeros)
             print(f"A média é: {resultado}")
        if (num == 5):
             nome= input("Digite seu nome: ")
             curso = input("Digite seu curso: ")
             mensagem(nome,curso)
        if (num == 6):
             i=float(input("Digite a base: "))
             j=float(input("Digite a altura: "))
             print(f"A área do retanglulo é {area(i,j)} metros quadrados ")
        if (num == 7):
             i=float(input("Digite a temperatura em Celsius: "))
             f=conversor(i)
             print(f"{i} Celsius equivale a {f} Fahrenheit")
        if (num == 8):
             i=float(input("Digite seu horário: "))
             j=input("Digite seu nome: ")
             saudacao(j,i)
        if (num == 9):
             nome=input("Digite seu nome: ")
             entrada = input("Digite os números separados por espaço: ")
             numeros = [float(num) for num in entrada.split()]
             escola(nome, numeros)