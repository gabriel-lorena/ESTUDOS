# lista = [16, 14, 63, 65, 17, 99, 70, 11, 20, 48, 79, 32, 17, 89, 12, 25, 66]
# tamanho_lista = len(lista)
# maior_numero = max(lista)
# menor_numero = min(lista)
# calculo = sum(lista)
# print(f'A lista possui {tamanho_lista} números em que o maior número é {maior_numero} e o menor número é {menor_numero}. A soma dos valores presentes nela é igual a {calculo}')
# dado = int(input('Digite um número inteiro de 1 a 10: '))
# def tabuada(numero):
#         for count in range(10):
#             print("%d x %d = %d" % (numero, count+1, numero*(count+1)) )
# print(tabuada(dado))

# lista  = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print (list(map(lambda x: x ** 2, lista )))

# nota_1 = float(input(f'Digite a primeira nota: '))
# nota_2 = float(input(f'Digite a segunda nota: '))
# nota_3 = float(input(f'Digite a terceira nota: '))
# nota_4 = float(input(f'Digite a quarta nota: '))
# nota_5 = float(input(f'Digite a quinta nota: '))

# lista = [nota_1, nota_2, nota_3, nota_4, nota_5]
# def calculo_media(valores):
#     return sum(valores[1:4]) / len(lista)
# print (calculo_media(lista))

# notas = []
# media = []
# for i in range (1,5):
#     nota = float(input(f'Digite a {i}ª nota: '))
#     notas.append(nota)
# def resultado(lista):
#     media = (sum(lista) / len(lista))
#     if media >= 6:
#         situacao = 'Aprovado'
#     else:
#         situacao = 'Reprovvador'
#     max(lista)
#     min(lista)
#     return max(lista), min(lista), media, situacao
# resultado = resultado(notas)
# print(f'A maior nota foi {resultado[0]}, a menor nota foi {resultado[1]}, a média das notas foi {resultado[2]} e o aluno foi {resultado[3]} ')

# nomes = ['joão', "MaRia", "JOSÉ"]
# sobrenomes = ["SILVA", "souza", "Tavares"]
# for n1, n2 in zip(nomes, sobrenomes):
#     print(f"Nome completo: {n1.capitalize()} {n2.capitalize()}")
