# Tarefa 4: Verifique a aprovação
# Defina a nota mínima como 7.0
# Verifique se foi aprovado (média >= nota_minima)
# Verifique se está em recuperação (média entre 5.0 e 6.9)
# Verifique se foi reprovado (média < 5.0)
media = 5.0
nota_minima = 7.0
if media >= nota_minima:
    print (f'O aluno foi aprovado')
elif media >= 5.0 <= 6.9:
    print (f'O aluno está em recuperação')
else:
    print (f'O aluno foi reprovado')