#QUESTÃO 11 LISTA 3.

#Faça um programa que mostre os n termos da Série a seguir: 
# S = 1/1 + 2/3 + 3/5 + 4/7 + 5/9 + ... + n/m. 
# Imprima no final a soma da série.

# Programa para calcular a soma da série
# S = 1/1 + 2/3 + 3/5 + ... + n/m

n = int(input("Digite a quantidade de termos: "))

soma = 0

for i in range(1, n + 1):
    numerador = i
    denominador = 2 * i - 1
    termo = numerador / denominador
    
    print(f"{numerador}/{denominador}", end="  ")
    
    soma += termo

print("\n\nA soma da série é:", soma)

