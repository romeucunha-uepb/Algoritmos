#QUESTÃO 04 LISTA 3.

#Faça um programa para somar os números pares positivos < 1000 e ao final escrever o resultado.

pares = 0

for i in range(1, 1001):
    if i % 2 == 0:
        pares += 1
print(f"{pares} pares")