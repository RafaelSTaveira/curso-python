
while (1):
   
   numero = int(input("Digite um número: "))
   
   if numero == 0: 
      print("O numero é zero")
      break  
   if numero > 0:
      print("O numero é positivo")
   if numero < 0:
      print("O numero é negativo")
   if numero % 2 == 0:
      print("O numero é par")
   if numero % 2 != 0:
      print("O numero é impar")      
