num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

# soma
Soma = num1 + num2
print(f"A soma dos números é {Soma}")

if Soma > 0:
    print("A soma é positiva.")
elif Soma < 0:
    print("A soma é negativa.")
else:
    print("A soma é zero.")

# subtração
subtracao = num1 - num2
print(f"A subtração dos números é {subtracao}")
if subtracao > 0:
    print("A subtração é positiva.")
elif subtracao < 0:
    print("A subtração é negativa.")
else:   
      print("A subtração é zero.")

# multiplicação
multiplicacao = num1 * num2
print(f"A multiplicação dos números é {multiplicacao}")
if multiplicacao > 0:
    print("A multiplicação é positiva.")
elif multiplicacao < 0:
    print("A multiplicação é negativa.")
else:  
      print("A multiplicação é zero.")

#divisão
if num2 == 0:
    print("Não é possível dividir por zero.")
else:
    divisao = num1 / num2
    print(f"A divisão dos números é {divisao}")
    if divisao > 0:
        print("A divisão é positiva.")
    elif divisao < 0:
        print("A divisão é negativa.")
    else:  
          print("A divisão é zero.")
