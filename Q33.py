lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))


if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
    print("Os lados formam um triângulo!")

    if lado1 == lado2 == lado3:
        print("Triângulo Equilátero (três lados iguais).")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triângulo Isósceles (dois lados iguais).")
    else:
        print("Triângulo Escaleno (três lados diferentes).")
else:
    print("Os valores informados NÃO formam um triângulo.")