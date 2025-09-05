# QUESTÃO 12 LISTA 3

# Cada espectador de um cinema respondeu a um questionário no qual constava
# sua idade e a sua opinião em relação ao filme: ótimo - 3, bom - 2, regular - 1.
# Faça um programa que receba a idade e a opinião de 15 espectadores, calcule e imprima:

# a) A média das idades das pessoas que responderam ótimo;
# b) A quantidade de pessoas que responderam regular;
# c) A porcentagem de pessoas que responderam bom entre todos os espectadores analisados.

otimo = 0
bom = 0
regular = 0

idades_r_otimo = 0

for i in range(1, 16):
    idade = int(input("Digite sua idade: "))

    opiniao = int(input(
        f" (Candidato {i}) Digite sua opinião sobre o filme: (3 = ÓTIMO, 2 = BOM e 1 = REGULAR) "))

    if opiniao == 3:
        idades_r_otimo += idade
        otimo += 1

    elif opiniao == 2:
        bom += 1

    elif opiniao == 1:
        regular += 1

    else:
        print("Opção Invalida")

if otimo > 0:
    media = idades_r_otimo / otimo
else:
    media = 0

porcentagem_bom = (bom / 15) * 100

print(f"A médis da idade das pessoas que responderam ótino foi {media}")
print(f"{regular} Pessoas responderam Regular")
print(f"A porcentagem de pessoas que responderam bom entre todos os espectadores analisados foi {porcentagem_bom:.2f}% ")