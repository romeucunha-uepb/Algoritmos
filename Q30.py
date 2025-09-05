hora_trabalho = int(input("Digite a quantidade de horas que você trabalha: "))
valor_hora_t = float(input("Digite o valor da hora trabalhada: "))

salario_bruno = hora_trabalho * valor_hora_t

if salario_bruno <= 900:
    ir = 0
    inss = salario_bruno * 0.10
    fgts = salario_bruno * 0.11
    print(f"Salario Bruto:{salario_bruno}")
    print(f"IR: {ir}")
    print(f"INSS: {inss}")
    print(f"FGTS: {fgts}")
    print(f"Total de descontos: {ir + inss}")
    print(f"Salario liquido: {salario_bruno - ir - inss}")

elif salario_bruno <= 1500:
    ir = salario_bruno * 0.05
    inss = salario_bruno * 0.10
    fgts = salario_bruno * 0.11
    print(f"Salario Bruto:{salario_bruno}")
    print(f"IR: {ir}")
    print(f"INSS: {inss}")
    print(f"FGTS: {fgts}")
    print(f"Total de descontos: {ir + inss}")
    print(f"Salario liquido: {salario_bruno - ir - inss}")

elif salario_bruno <= 2500:
    ir = salario_bruno * 0.10
    inss = salario_bruno * 0.10
    fgts = salario_bruno * 0.11
    print(f"Salario Bruto:{salario_bruno}")
    print(f"IR: {ir}")
    print(f"INSS: {inss}")
    print(f"FGTS: {fgts}")
    print(f"Total de descontos: {ir + inss}")
    print(f"Salario liquido: {salario_bruno - ir - inss}")

else:
    ir = salario_bruno * 0.20
    inss = salario_bruno * 0.10
    fgts = salario_bruno * 0.11
    print(f"Salario Bruto:{salario_bruno}")
    print(f"IR: {ir}")
    print(f"INSS: {inss}")
    print(f"FGTS: {fgts}")
    print(f"Total de descontos: {ir + inss}")
    print(f"Salario liquido: {salario_bruno - ir - inss}")