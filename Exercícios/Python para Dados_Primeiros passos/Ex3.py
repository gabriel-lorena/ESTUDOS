# num1 = int(input('Digite o primeiro número:'))
# num2 = int(input('Digite o segundo número:'))
# for num in range (num1, num2+1):
#     print (num)


# for contador in range(1,16):
#   nota = float(input('Digite um número : '))
#   if nota > 5 or nota < 0:
#         print (f'Digite um número válido')
#         continue


# soma_temperaturas = 0.0
# contador = 0

# temperatura = float(input("Digite uma temperatura em Celsius (ou -273 para encerrar): "))

# # O laço continua enquanto a temperatura digitada for diferente do valor de parada (-273)
# while temperatura != -273:
#     soma_temperaturas += temperatura
#     contador += 1
#     temperatura = float(input("Digite outra temperatura em Celsius (ou -273 para encerrar): "))

# # Verifica se pelo menos uma temperatura válida foi digitada antes de calcular a média
# if contador > 0:
#     media = soma_temperaturas / contador
#     print(f"\nA média das {contador} temperaturas informadas é de {media:.2f}°C.")
# else:
#     print("\nNenhuma temperatura válida foi informada antes do encerramento.")

# dado = int(input('Digite um número inteiro de 1 a 10: '))

# if dado >= 1 and dado <= 10:
#     print(f'Tabuada do {dado}:')
    
#     for contador in range(1, 11):
#         resultado = dado * contador
#         print(f'{dado} x {contador} = {resultado}')
# else:
#     print('Número inválido! Digite um valor entre 1 e 10.')
        
# Coletamos as idades dos clientes
# idade = int(input('Informe a idade (ou um número negativo para encerrar): '))

# # Inicializamos as variáveis de contadores
# contador_0_25 = 0 # contador de idades entre 0 e 25
# contador_26_50 = 0 # contador de idades entre 26 e 50
# contador_51_75 = 0 # contador de idades entre 51 e 75
# contador_76_100 = 0 # contador de idades entre 76 e 100

# nosso código executa sempre até o valor de idade for negativa
# while idade >= 0:
#     # contamos cada caso
#     if idade >= 0 and idade <= 25:
#         contador_0_25 += 1
#     elif idade >= 26 and idade <= 50:
#         contador_26_50 += 1
#     elif idade >= 51 and idade <= 75:
#         contador_51_75 += 1
#     elif idade >= 76 and idade <= 100:
#         contador_76_100 += 1
    
#     # Repetir o processo de entrada de dados até que seja digitado um número negativo    
#     idade = int(input('Informe a idade (ou um número negativo para encerrar): '))

# # Mostramos os resultados
# print('Distribuição de idades:')
# print('[0-25]:', contador_0_25)
# print('[26-50]:', contador_26_50)
# print('[51-75]:', contador_51_75)
# print('[76-100]:', contador_76_100)

# Coletamos os valores de início e fim
inicio = int(input('Insira o primeiro número inteiro: '))
fim = int(input('Insira o segundo número inteiro: '))

# Verificamos se o valor de início é maior que o fim
if inicio < fim:
  # podemos imprimir os inteiros entre o menor e o maior valor
  for i in range(inicio + 1, fim): 
    print(i)
elif inicio > fim:
  for i in range(fim + 1, inicio):
    print(i)
else: #caso os números sejam iguais, não conseguimos imprimir sequência alguma
  print('Os números são iguais.')