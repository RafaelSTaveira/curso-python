livro = {
    "titulo": "Python para Iniciantes",
    "autor": "Ana Silva",
    "ano": "2023"
}

print(f"Título: {livro['titulo']}")
print(f"Autor {livro['autor']}")
print(f"Ano: {livro['ano']}")

for loop in livro:
    print (loop, ":", livro[loop])

