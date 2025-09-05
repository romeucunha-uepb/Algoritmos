# .upper → transforma todas as letras de uma string em maiúsculas.

letra = input("Digite F para FEMININO ou M para MASCULINO: ").upper()
if letra == "F":
    print("FEMININO")
elif letra == "M":
    print("MASCULINO")
else:
    print("Letra Invalida")
