#QUESTÃO 15 LISTA 3

#Faça um programa que peça um número inteiro e determine se ele é ou não um número primo. 
#Um número primo é aquele que é divisível somente por ele mesmo e por 1.


numero = int(input("Digite um número inteiro: "))

if numero < 2:
    print(f"{numero} não é primo")
else:
    divisores = 0
    for i in range(2, numero):
        if numero % i == 0:
            divisores += 1

    if divisores == 0:
        print(f"{numero} é primo")
    else:
        print(f"{numero} não é primo")
