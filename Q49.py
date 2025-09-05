#QUESTÃO 05 LISTA 3.

#Faça um programa para calcular a área de N quadriláteros. Fórmula: Área = Lado * Lado.

n = int(input("Digite quantos quadriláteros deseja calcular: "))

for i in range(1, n + 1):
    lado = float(input(f"Digite o tamanho do lado do quadrilátero {i}: "))
    area = lado * lado
    print(f"A área do quadrilátero {i} é: {area}")
