filme = {}
num_entradas = int(input("Quantas entradas você gostaria de adicionar ao dicionário de filme? "))

for i in range(num_entradas):
        Título = input(f"Digite o título do filme: ")
        Ano = input(f"Digite o ano do filme '{Título}': ")
        Diretor = input(f"Digite o diretor do filme '{Título}: ")
        Nota = input(f"Digite a nota que você da ao filme '{Título}': ")

        filme[Título] = "Título"
        filme[Ano] = "Ano"
        filme[Diretor] = "Diretor"
        filme[Nota] = "Nota"

for loop, loop2 in filme.items():
    print(f"Título {loop}")
    print(f"Ano:2 {loop2}")
     print("-"*20)
