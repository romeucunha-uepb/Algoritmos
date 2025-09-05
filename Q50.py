#QUESTÃO 06 LISTA 3.

#Faça um programa para calcular um valor A elevado a um expoente B. Os valores A e B deverão ser lidos. 
# Não usar A** B e sim uma estrutura de repetição.

a = float(input("Digite um valor para A: "))
b = int(input("Digite um valor para B (inteiro): "))

resultado = 1

for i in range(b):
    resultado *= a 
print(f"{a}^{b} = {resultado}")
