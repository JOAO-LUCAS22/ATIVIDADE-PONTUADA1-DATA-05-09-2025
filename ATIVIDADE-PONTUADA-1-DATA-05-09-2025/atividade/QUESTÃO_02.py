
import os
os.system("cls")

n = str(input("Digite o seu nome:\n"))
s = str(input("Digite o seu sexo (masculino/feminino ou m/s):\n"))
ec = str(input("Digite o seu estado civil (casado/a - solteiro/a ou c - s)\n"))


if s == "Masculino" or s == "M"and ec == "Casado" or ec == "C":
    p = int(input("Digite quanto tempo está Casado (em anos):\n"))
    print("")
    print(f"Olá, {n} \nSexo: Masculino \nEstado civil: Casado a {p} anos")
elif s == "Masculino" or s == "M"and ec == "Solteiro" or ec == "S":
    print("")
    print(f"Olá, {n} \nSexo: Masculino \nEstado civil: Solteiro")
elif s == "Feminino" or s == "F" and ec == "Casada" or ec == "C":
    p = int(input("Digite quanto tempo está Casada (em anos):\n"))
    print("")
    print(f"Olá, {n}\nSexo: Feminino \nEstado civil: Casada a {p} anos.")
else:
    print("")
    print(f"Olá, {n}\nSexo: Feminino \nEstado civil: Solteira.") 
