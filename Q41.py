litros = float(input("Quantos litros? "))
tipo = input("Tipo de combustível (A-álcool / G-gasolina): ").upper()

if tipo == "A":
    preco = 1.90
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05
elif tipo == "G":
    preco = 2.50
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06
else:
    print("Tipo inválido.")
    exit()

total = litros * preco * (1 - desconto)
print(f"Total a pagar: R$ {total:.2f}")