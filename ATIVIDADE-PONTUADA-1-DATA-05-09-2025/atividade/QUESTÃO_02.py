
import os
os.system("cls")

n = str(input("Digite o seu nome:\n"))
print("ESCOLHA UMA DAS OPÇÕES ABAIXO:")
print("""
1) - Masculino
2) - Feminino
""")
s = int(input("Digite (1 ou 2):\n"))

print("ESCOLHA UMA DAS OPÇÕES ABAIXO:")
print("""
1) - Casado/a
2) - Solteiro/a
""")
ec = int(input("Digite (1 ou 2):\n"))

print(f"Olá, {n}")

match s:
    case 1:
        if s == 1:
            print("Sexo: Masculino")
    case 2:
        if s == 2:
            print("Sexo: Feminino")
match ec:
    case 1:
        if ec == 1:
            a=int(input("Digite os anos de casamento:\n"))
            print(f"Estado civil: Casado/a por {a} anos.")
    case 2:
        if ec == 2:
            print('Estado civil: Solteiro/a.')