import os
os.system("cls")

rm = float(input("Digite a sua renda mensal:\n"))
ve = float(input("Digite o valor do empréstimo:\n"))
np = int(input("Digite o numero de prestações que deseja pagar:\n"))

vp = ve / np
if vp > (rm * 0.3):
    print("Empréstimo não concedido!!!")
else:
    print(f"""Empréstimo concedido!!! 
Olá, usuário.
Sua renda mensal é de {rm:.2f} R$
O valor do empréstimo é de {ve:.2f} R$
Número de prestações: {np}
O valor da prestação é de {vp:.2f} R$
""")