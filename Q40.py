contador = 0

pergunta1 = input("Telefonou para a vítima? ").strip().upper()
if pergunta1 == "SIM":
    contador += 1

pergunta2 = input("Esteve no local do crime? ").strip().upper()
if pergunta2 == "SIM":
    contador += 1

pergunta3 = input("Mora perto da vítima? ").strip().upper()
if pergunta3 == "SIM":
    contador += 1

pergunta4 = input("Devia para a vítima? ").strip().upper()
if pergunta4 == "SIM":
    contador += 1

pergunta5 = input("Já trabalhou com a vítima? ").strip().upper()
if pergunta5 == "SIM":
    contador += 1

if contador == 5:
    classificacao = "Assassino"
elif 3 <= contador <= 4:
    classificacao = "Cúmplice"
elif contador == 2:
    classificacao = "Suspeita"
else:
    classificacao = "Inocente"

print(f"Classificação: {classificacao}")
