turno = input(
    "Em qual turno você estuda: M - MATUTINO, V- VESPERTINO, N - NOTURNO ").upper()

if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa Noite!")
else:
    print("valor Inválido")
