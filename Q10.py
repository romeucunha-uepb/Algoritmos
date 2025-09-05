
cotacao = float(input("Digite o valor da cotação do dólar: "))
quantidade_dolar = float(input("Digite a quantidade em dólares: "))

valor_real = quantidade_dolar * cotacao

print(f"{quantidade_dolar} dólares equivalem a R$ {valor_real:.2f}")
