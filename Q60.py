#QUESTÃO 16 LISTA 3

#Faça um programa que peça para n pessoas a sua idade, 
#ao final o programa devera verificar se a média de idade da turma varia entre 0 e 25, 26 e 60 
#e maior que 60; e então, dizer se a turma é jovem, adulta ou idosa, conforme a média calculada.



numero_pessoas = int(input("Digite a quantidade de pessoas: "))

soma_idades = 0

for i in range(1, numero_pessoas + 1):
    idade = int(input(f"Digite a idade da pessoa {i}: "))
    soma_idades += idade

media = soma_idades / numero_pessoas
print(f"A média de idade da turma é: {media:.2f} anos")

if media <= 25:
    print("A turma é jovem.")
elif media <= 60:
    print("A turma é adulta.")
else:
    print("A turma é idosa.")

