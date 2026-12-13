#Algoritmo que solicita 3 notas ao usuário e faz a média deles

#Solicita as 3 notas ao usuário
nota1 = float(input("Digite o primeiro número: "))
nota2 = float(input("Digite o segundo número: "))
nota3 = float(input("Digite o terceiro número: "))

#Operação da média das notas, primeiro fazendo a soma das 3 notas e depois dividindo por 3
media = (nota1 + nota2 + nota3) / 3

#Mostra o resultado da média na tela, também colocando as notas que foram digitadas anteriormente pelo usuário
print(f"A média de {nota1} com {nota2} e {nota3} é igual à: {media}")