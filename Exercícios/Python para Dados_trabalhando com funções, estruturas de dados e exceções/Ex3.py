# lista_de_listas = [[4,6,5,9], [1,0,7,2], [3,4,1,8]]

# def soma (lista: list) -> int:
#     return sum(lista)

# resultado = [soma(sublista) for sublista in lista_de_listas]
# print(resultado)

lista_de_tuplas = [('Pedro', 1.74, 81), ('Júlia', 1.65, 67), ('Otávio', 1.81, 83)]
lista = [lista_de_tuplas[i][2] for i in range(len(lista_de_tuplas))]
print (lista)