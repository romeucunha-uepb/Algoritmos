numero_um = float(input("Digite um número:"))
numero_dois = float(input("Digite um número:"))
numero_tres = float(input("Digite um número:"))

if numero_um > numero_dois and numero_um > numero_tres:
    print(f"O maior número é {numero_um}")
elif numero_dois > numero_um and numero_dois > numero_tres:
    print(f"O maior número é {numero_dois}")
else:
    print(f"O maior numero é {numero_tres}")
