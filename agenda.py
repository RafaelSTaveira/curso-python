agenda= {
    "João": "(11) 99999-1111",
    "Maria": "(11) 66666-2222",
    "Pedro": "(11) 33333-55555"
}

print("Agenda de Contados:")
print("-"*20)

for loop, loop2 in agenda.items():
    print(f"Nome: {loop}")
    print(f"Telefone: {loop2}")
    print("-"*20)
