# QUESTÃO 10 LISTA 3.

# Faça um programa que recebe o número real x como entrada e devolva uma
# aproximação do arco tangente de x (em radianos) através da série:

x = float(input("Digite um valor para X: "))
expoente = 1
sinal = 1
arcotangente = 0

for i in range(50):
    arcotangente += sinal * ((x**expoente)/expoente)
    expoente += 2
    sinal *= -1
print(arcotangente)
