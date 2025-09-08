import os
os.system("cls")

print("""
Escolha uma operação:
1) - Adição
2) - Subtração
3) - Multiplicação
4) - Divisão
      """)

o=int(input("Digite a operação desejada (1/2/3/4):\n"))

A=int(input("Digite o primeiro número (inteiro):\n"))

B=int(input("Digite o segundo número (inteiro):\n"))

match o:
    case 1:
        if o == 1:
            C = A + B
            print(f"{A} + {B} = {C}")
    case 2:
        if o == 2:
            C = A - B
            print(f"{A} - {B} = {C}")
    case 3:
        if o == 3:
            C = A * B
            print(f"{A} x {B} = {C}")
    case 4:
        if o == 4:
            if B == 0:
                print("Erro! Não se pode dividir por zero.")
                print("Realize a operação novamente obrigado!")
            else:
                C = A / B
                print(f"{A} / {B} = {C:.2F}")
    case _:
        print("Operação Inválida! Execute o programa novamente.")