numero1 = float(input("Digite um número: "))
numero2 = float(input("Digite outro número: "))

operacao = int(input(
    "Digite qual operação você deseja realizar: 1-Soma | 2-Divisão | 3-Subtração | 4-Multiplicação: "))

if operacao == 1:
    resultado = numero1 + numero2
    print(f"Resultado da operação: {resultado}")

elif operacao == 2:
    resultado = numero1 / numero2
    print(f"Resultado da operação: {resultado}")

elif operacao == 3:
    resultado = numero1 - numero2
    print(f"Resultado da operação: {resultado}")

else:
    resultado = numero1 * numero2
    print(f"Resultado da operação: {resultado}")


if resultado % 2 == 0:
    print("Par")
else:
    print("Inpar")

if resultado >= 0:
    print("Positivo")
else:
    print("Negativo")


if resultado == int(resultado):
    print("O resultado é inteiro")
else:
    print("O resultado é decimal")
