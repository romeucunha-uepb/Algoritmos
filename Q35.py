ano = int(input("Digite um ano: "))

# Um ano é bissexto se for divisível por 4
# e (não for divisível por 100 ou for divisível por 400)
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"O ano {ano} é bissexto.")
else:
    print(f"O ano {ano} não é bissexto.")