#Algoritmo que converte da temperatura em Celsius para Fahrenheit

#Algoritmo solicita uma temperatura em Celsius
celsius = float(input("Digite uma temperatura em Celsius: "))

#Cálculo de conversão da temperatura
conversao = celsius * 1.8 + 32

#Resultado mostrado na tela para o usuário
print(f"A temperatura {celsius}ºC é equivalente a {conversao}ºF.")