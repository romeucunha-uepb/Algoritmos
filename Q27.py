preco_produto1 = float(input("Digite O valor do produto:"))
preco_produto2 = float(input("Digite O valor do produto:"))
preco_produto3 = float(input("Digite O valor do produto:"))

if preco_produto1 < preco_produto2 and preco_produto1 < preco_produto3:
    print(f"{preco_produto1} é o mais barato")
elif preco_produto2 < preco_produto1 and preco_produto2 < preco_produto3:
    print(f"{preco_produto2} é o mais barato")
else:
    print(f"{preco_produto3} é o mais barato")
