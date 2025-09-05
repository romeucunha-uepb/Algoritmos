nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if 9.0 <= media <= 10.0:
    conceito = "A"
    situacao = "Aprovado"
elif 7.5 <= media < 9.0:
    conceito = "B"
    situacao = "Aprovado"
elif 6.0 <= media < 7.5:
    conceito = "C"
    situacao = "Aprovado"
elif 4.0 <= media < 6.0:
    conceito = "D"
    situacao = "Reprovado"
else:
    conceito = "E"
    situacao = "Reprovado"

print(f"Notas: {nota1}, {nota2} | Média: {media:.1f} | Conceito: {conceito} | Situação: {situacao}")
