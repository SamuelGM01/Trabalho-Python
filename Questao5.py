soma_idades = 0
total_pessoas = 0
maiores_de_idade = 0
maior_idade = 0
menor_idade = 0

idade = 0

while idade != -1:
    idade = int(input("Digite a idade (ou -1 para sair): "))
    
    if idade != -1:
        total_pessoas += 1
        soma_idades += idade

        if idade >= 18:
            maiores_de_idade += 1

        if total_pessoas == 1:
            maior_idade = idade
            menor_idade = idade
        else:
            if idade > maior_idade:
                maior_idade = idade
            if idade < menor_idade:
                menor_idade = idade

if total_pessoas > 0:
    media = soma_idades / total_pessoas
    print(f"Média das idades: {media}") 
    print(f"Maior idade informada: {maior_idade}")
    print(f"Menor idade informada: {menor_idade}")
    print(f"Quantidade de pessoas com 18 anos ou mais: {maiores_de_idade}")
else:
    print("Nenhum dado foi inserido.")