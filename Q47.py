#QUESTÃO 03 LISTA 3.

#Escreva um programa que calcula o fatorial de um dado número N.

"""from math import factorial
n = int(input("Digite um número para calcular seu fatorial: "))
f = factorial(n)
print(f"O fatorial de {n} é {f}")"""

n = int(input("Digite um número para saber o fatorial:"))

fatorial = 1

for i in range(1, n+1):
    fatorial = fatorial * i
print(fatorial)
