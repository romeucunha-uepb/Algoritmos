dia_semana = int(input(
    "Digite um número correspondente ao dia da semana:\n"
    "1 - Domingo\n"
    "2 - Segunda-feira\n"
    "3 - Terça-feira\n"
    "4 - Quarta-feira\n"
    "5 - Quinta-feira\n"
    "6 - Sexta-feira\n"
    "7 - Sábado\n"
))

if dia_semana == 1:
    print("Domingo")
elif dia_semana == 2:
    print("Segunda-feira")
elif dia_semana == 3:
    print("Terça-feira")
elif dia_semana == 4:
    print("Quarta-feira")
elif dia_semana == 5:
    print("Quinta-feira")
elif dia_semana == 6:
    print("Sexta-feira")
elif dia_semana == 7:
    print("Sábado")
else:
    print("Número inválido! Digite de 1 a 7.")