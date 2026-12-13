#Menu da calculadora, para selecionarmos a operação que queremos realizar
print("Essa é sua calculadora. Qual operação deseja realizar: ")

print("+ para adição")
print("- para subtração")
print("* para multiplicação")
print("/ para divisão")

#input para a pessoa conseguir digitar a operação que deseja realizar
op = input(">>")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if (op == "+"):
    print("Você escolheu a operação -> Adição")
    soma = num1 + num2
    print(f"A soma de {num1} e {num2} é igual à: {soma}")