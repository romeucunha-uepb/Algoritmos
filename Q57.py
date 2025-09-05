#QUESTÃO 13 LISTA 3

#Faça um programa que receba dois números inteiros e 
# gere os números inteiros que estão no intervalo compreendido por eles.

numero1 = int(input("Digite um número inteiro: "))
numero2 = int(input("Digite um número inteiro: "))

if numero1 > numero2:
    for i in range(numero2, numero1 +1):
        print(i)
else:
    for i in range(numero1, numero2 +1):
        print(i)


"""numero1 = int(input("Digite um número inteiro: "))
numero2 = int(input("Digite um número inteiro: "))

inicio = min(numero1, numero2)
fim = max(numero1, numero2)

for i in range(inicio, fim + 1):
    print(i)"""
