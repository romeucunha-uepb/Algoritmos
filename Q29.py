salario = float(input("Digite seu salario: "))

if salario <= 280:
    a = salario * 0.20
    print(f"Salario Atual: {salario} ")
    print("Percentual de Aumento: 20%")
    print(f"O valor a ser aumentado é de {a}")
    print(f"Novo salario: {salario + a}")

elif salario > 280 and salario < 700:
    b = salario * 0.15
    print(f"Salario Atual: {salario} ")
    print("Percentual de Aumento: 15%")
    print(f"O valor a ser aumentado é de {b}")
    print(f"Novo salario: {salario + b}")

elif salario > 700 and salario < 1500:
    c = salario * 0.10
    print(f"Salario Atual: {salario} ")
    print("Percentual de Aumento: 10%")
    print(f"O valor a ser aumentado é de {c}")
    print(f"Novo salario: {salario + c}")

else:
    d = salario * 0.05
    print(f"Salario Atual: {salario} ")
    print("Percentual de Aumento: 5%")
    print(f"O valor a ser aumentado é de {d}")
    print(f"Novo salario: {salario + d}")