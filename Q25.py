nota_um = float(input("Digite a primeira nota: "))
nota_dois = float(input("Digite a segunda nota: "))

media = (nota_um + nota_dois) / 2

if media == 10:
    print(f"{media} APROVADO com Destinção")
elif media < 7:
    print(f"{media} REPROVADO")
else:
    media >= 7
    print(f"{media} APROVADO")
