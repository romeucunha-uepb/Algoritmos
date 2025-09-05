#QUESTÃO 01 LISTA 3.

#Escreva um programa que calcula a média de 30 alunos e informa a situação (reprovado, aprovado ou recuperação).

for i in range(1, 31):
    print(f"\nAluno {i}")
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))

    media = (nota1 + nota2) / 2

    if media < 4:
        situacao = "Reprovado"
    elif media < 7:
        situacao = "Recuperação"
    else:
        situacao = "Aprovado"

    print(f"Média: {media:.1f} - Situação: {situacao}")
