nome_vendedor = input("Digite o nome do vendedor: ")
salario_fixo = float(input("Digite o salario fixo do vendedor: "))
total_vendas = int(
    input("Digite o total de vendas realizadas no mês (em dinheiro): "))

comissao = (total_vendas * 0.15) + salario_fixo

print(f"Nome: {nome_vendedor}, Salario Fixo: {salario_fixo}, Salario Final Mês: {comissao}")