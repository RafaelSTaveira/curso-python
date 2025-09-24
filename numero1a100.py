import random

while True:
    print("A máquina está escolhendo um número entre 1 a 100")
    numero = random.randint(1,101)
    print(numero)
    contador = 1

    while (contador < 6):
        guess= int(input("Faça sua tentativa: "))
        if contador < 5 and guess > numero:
            print("O número é menor")
        elif contador < 5 and guess < numero:
            print("O número é maior")
        elif guess == numero:
            print("Parabéns, você ganhou!!")
            break
        elif contador == 5 and guess > numero:
            print("Você perdeu")
        elif contador == 5 and guess < numero:
            print("Você perdeu")
        contador += 1

    jogar = input("Quer jogar de novo?(s/n) ")
    if jogar == "n":
        print("Obrigado por jogar")
        break
    else:
        contador = 1 