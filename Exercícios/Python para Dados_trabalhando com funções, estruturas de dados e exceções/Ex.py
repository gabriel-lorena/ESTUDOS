# pip install matplotlib==3.7.1

# import numpy as np

# lista_2 = [8, 12, 54, 23, 43, 1, 90, 87, 105, 77]
# from random import choice
# lista = choice(lista_2)
# print(lista)

# num_1 = int(input('Digite o primeiro número inteiro: '))
# num_2 = int(input('Digite o segundo número inteiro: '))
# from math import pow
# lista = pow(num_1, num_2)
# print (int(lista))

# from random import randint
# n = int(input("Digite o nº de participantes do sorteio: "))
# print(f"O número sorteado foi {randint(1, n)}")

# import random
# user = str(input('Digite seu nome: '))
# token = random.randrange(1000,9998,2)
# print(f'Olá, {user}, o seu token de acesso é {token}! Seja bem-vindo(a)!')

# frutas = ["maçã", "banana", "uva", "pêra", 

#           "manga", "coco", "melancia", "mamão",

#           "laranja", "abacaxi", "kiwi", "ameixa"]
# comp = ['1ª fruta','2ª fruta','3ª fruta']
# from random import choices
# salada_surpresa = choices(frutas, k=3)
# print(f"A salada surpresa é: {salada_surpresa[0]}, {salada_surpresa[1]} e {salada_surpresa[2]}")

from math import sqrt

numeros = [2, 8, 15, 23, 91, 112, 256]
raiz = []

for numero in numeros:
  raiz.append(sqrt(numero))

for i in range(len(raiz)):
  if raiz[i] // 1 == raiz[i]:
    print(f"O número {numeros[i]} possui raiz quadrada inteira igual a {int(raiz[i])}")