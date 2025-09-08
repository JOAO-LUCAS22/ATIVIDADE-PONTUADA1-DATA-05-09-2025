import os
os.system("cls")

n = str(input("Digite o nome do produto:\n"))
und = int(input("Digite quantas unidades deseja comprar:\n"))
p = float(input("Digite o valor unitário do produto:\n"))

if und <= 5:
    t = und * p
    tp = t - (t* 0.02)
    print(f"""
= = = = = NOTA FISCAL = = = = =
          
PRODUTO: {n}

Unidades/peças: {und}

Valor Unitário: {p:.2f} R$

Total a pagar: {tp:.2f} R$

""")
elif und > 5 and und <= 10:
    t = und * p
    tp = t - (t* 0.03)
    print(f"""
= = = = = NOTA FISCAL = = = = =
          
PRODUTO: {n}

Unidades/peças: {und}

Valor Unitário: {p:.2f} R$

Total a pagar: {tp:.2f} R$

""")
else:
    t = und * p
    tp = t - (t* 0.05)
    print(f"""
= = = = = NOTA FISCAL = = = = =
          
PRODUTO: {n}

Unidades/peças: {und}

Valor Unitário: {p:.2f} R$

Total a pagar: {tp:.2f} R$

""")