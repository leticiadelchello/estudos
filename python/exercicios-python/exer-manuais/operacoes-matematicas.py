#Algoritmo que pede 2 números e faz operações matemáticas básicas com eles (soma, subtração, multiplicação e divisão)

#Solicitação dos dois números
num1 = float(input("Digite um número: "))
num2 = float(input("Digite outro número: "))

#Realização das operações matemáticas simples do algoritmo
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

#Print do resultado de todas as operações matemáticas feitas
print(f"A soma de {num1} + {num2} é igual à: {soma}")
print(f"A subtração de {num1} - {num2} é igual à: {subtracao}")
print(f"A multiplicação de {num1} X {num2} é igual à: {multiplicacao}")
print(f"A divisão de {num1} / {num2} é igual à: {divisao}")

