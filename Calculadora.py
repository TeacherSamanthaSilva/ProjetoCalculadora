print("Escolha uma das opções abaixo")
print("1 - Adição")
print("2- Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
opcao = int(input("Digite a opção desejada"))

if(opcao == 1):
    numero1 = int(input("Digite o primeiro número"))
    numero2 = int(input("Digite o segundo número"))
    resultado = numero1 + numero2
    print(f"O resultado da soma de {numero1} e {numero2} é {resultado}")

if(opcao == 2):
    numero1 = int(input("Digite o primeiro número"))
    numero2 = int(input("Digite o segundo número"))
    resultado = numero1 - numero2
    print(f"O resultado da subtração de {numero1} e {numero2} é {resultado}")

if(opcao == 3):
    numero1 = int(input("Digite o primeiro número"))
    numero2 = int(input("Digite o segundo número"))
    resultado = numero1 * numero2
    print(f"O resultado da multiplicação de {numero1} e {numero2} é {resultado}")

if(opcao == 4):
    numero1 = int(input("Digite o primeiro número"))
    numero2 = int(input("Digite o segundo número"))
    resultado = numero1 / numero2
    print(f"O resultado da Divisão de {numero1} e {numero2} é {resultado}")