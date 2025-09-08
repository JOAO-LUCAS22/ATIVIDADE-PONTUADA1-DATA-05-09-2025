import os
os.system("cls")

n = str(input("Digite o nome do aluno:\n"))
n1 = float(input("Digite a primeira nota:\n"))
n2 = float(input ("Digite a segunda nota:\n"))

m = (n1 + n2)/2

print(f"""
= = = = = BOLETIM = = = = =
      
Unidade I: {n1:.2f}

Unidade II: {n2:.2f}

Média: {m:.2f}
""")

if m >= 6:
    print("Aprovado!!!")
elif m>=4.1 and m <=5.9:
    print("Recuperação!!!")
else:
    print("Reprovado!!!")
print("")