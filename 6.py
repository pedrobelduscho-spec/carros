maior = 0
for i in range(10):
    numero = int(input("Digite um número inteiro positivo: "))
    if numero > maior:
        maior = numero
print("Maior valor digitado:", maior)