#QUESTÃO 9 LISTA 3.

soma = 0.0

for n in range(1, 51):
    numerador = 1003 - 3 * n
    denominador = n
    
    soma += numerador / denominador

print(f"A soma dos 50 primeiros termos da série é: {soma:0.4f}")