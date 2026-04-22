total = 0
positivos = 0
negativos = 0

while numero != 0:
    numero = int(input("Digite um número (ou 0 para sair): "))

if numero != 0:
        total = total + 1 # Aumenta o total de números
        
        if numero > 0:
            positivos = positivos + 1
        elif numero < 0:
            negativos = negativos + 1

print(f"Quantidade de números digitados: {total}")
print(f"Quantidade de números positivos: {positivos}")
print(f"Quantidade de números negativos: {negativos}")