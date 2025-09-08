import os
os.system("cls")

print("""

Combustivel\tQuantidade Vendida\tDesconto por Litro
Álcool \t\t  até 25 litros\t\t\t10%
Álcool \t\t  acima de 25 litros\t\t20%
Gasolina \t  até 25 litros\t\t\t15%
Gasolina \t  acima de 25 litros\t\t30%
""")

print("""
Tipos de combustivel
1) A-Álcool
2) G-Gasolina
""")
o=int(input("Escolha o tipo de combustivel (1 ou 2):\n"))

nl = float(input("Digite a quantidade de litros a ser vendido:\n"))

pg = 6.59
pa = 3.79

match o:
    case 1:
        if o == 1:
            if nl <= 25:
                d = pa * 0.1
                vt = (pa - d) * nl
                print(f"Combustível: Álcool")
                print(f"litros vendidos: {nl} L")
                print(f"Preço do litro do álcool é de {pa} R$")
                print(f"O valor total a pagar é de {vt:.2f} R$")
            else:
                d = pa * 0.2
                vt = (pa - d) * nl
                print(f"Combustível: Álcool")
                print(f"litros vendidos: {nl} L")
                print(f"Preço do litro do álcool é de {pa} R$")
                print(f"O valor total a pagar é de {vt:.2f} R$")
    case 2:
        if o == 2:
            if nl <= 25:
                d = pg * 0.15
                vt = (pg - d) * nl
                print(f"Combustível: Gasolina")
                print(f"litros vendidos: {nl} L")
                print(f"Preço do litro da gasolina é de {pg} R$")
                print(f"O valor total a pagar é de {vt:.2f} R$")
            else:
                d = pg * 0.3
                vt = (pg - d) * nl
                print(f"Combustível: Gasolina")
                print(f"litros vendidos: {nl} L")
                print(f"Preço do litro da gasolina é de {pg} R$")
                print(f"O valor total a pagar é de {vt:.2f} R$")
    case _:
        print("Opção inválida! Execute o programa novamente.")