nota_p1 = float(input("Digite a nota da Prova 1: "))
nota_p2 = float(input("Digite a nota da Prova 2: "))
nota_trab = float(input("Digite a nota do Trabalho: "))

media_final = (nota_p1 * 0.3) + (nota_p2 * 0.5) + (nota_trab * 0.2)

if media_final >= 6.0:
    status = "APROVADO"
else:
    status = "REPROVADO"

print(f"A nota final (média) é: {media_final}")
print(f"O aluno está {status}.")