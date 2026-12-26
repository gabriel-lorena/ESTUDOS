# Tarefa 6: Gere um relatório completo
# Calcule os pontos necessários para aprovação (se não aprovado)
# Crie um relatório usando f-strings com:
# Cabeçalho formatado
# Dados do aluno
# Notas e média
# Resultado (aprovado, recuperação, reprovado)
# Pontos necessários
# Calcule estatísticas adicionais:
# Maior nota (use max())
# Menor nota (use min())
# Diferença entre maior e menor nota
nota_minima = 7

nome_completo = 'Gabriel Tavares Lorena'
matricula = 1
notas = (1, 8, 9)

media = sum(notas) / len(notas)
pontos_necessarios = nota_minima - media

print("FORMATAÇÃO DE DADOS")
print("-" * 20)

if media >= nota_minima:
    print (f'O aluno foi aprovado')
elif media >= 5.0 <= 6.9:
    print (f'O aluno está em recuperação e faltou {pontos_necessarios}')
else:
    print (f'O aluno foi reprovado e faltou {pontos_necessarios}')