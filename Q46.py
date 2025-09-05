#QUESTÃO 02 LISTA 3.

#Escreva um programa que leia 10 números e informe o maior e o menor número.

num = int(input("Dogite um número: "))

maior = num
menor = num

for i in range(2, 11):
    num = int(input("Dogite um número: "))

    if num > maior:
        maior = num
    else:
        num < menor
        menor = num
        
print(f"o maior número é {maior}")
print(f"O menor número é {menor}")
