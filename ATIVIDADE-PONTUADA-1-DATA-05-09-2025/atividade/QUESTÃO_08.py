import os
os.system("cls")

print("""
       Loja de CD'S
= = = = = TABELA = = = = =
   cor\t\t   preço
= = = = = ====== = = = = = 
verde\t\t  10,00 R$
vermelho\t  40,00 R$
azul\t\t  20,00 R$
amarelo\t\t  30,00 R$
""")

cor = str(input("Digite a cor do CD que deseja comprar:\n"))
und = int(input("Digite quantas unidades deseja comprar:\n"))
match cor:
    case "verde":
        p = 10.00
        t = und * p
        print(f"O total a pagar é de {t:.2f} R$")
    case "vermelho":
        p = 40.00
        t = und * p
        print(f"O total a pagar é de {t:.2f} R$")
    case "azul":
        p = 20.00
        t = und * p
        print(f"O total a pagar é de {t:.2f} R$")
    case "amarelo":
        p = 30.00
        t = und * p
        print(f"O total a pagar é de {t:.2f} R$")
    case _:
        print("Cor inválida!!!")