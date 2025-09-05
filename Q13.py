preco_custo = float(input("Digite o preço de custo do produto: R$ "))
percentual = float(input("Digite o percentual de acréscimo (%): "))

preco_venda = preco_custo + (preco_custo * percentual / 100)

print(f"O preço de venda do produto será: R$ {preco_venda:.2f}")
