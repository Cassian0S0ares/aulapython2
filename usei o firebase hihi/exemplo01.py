from teste import separa

nome = input("digite o seu nome: ")
valor1 = float(input("digita o valor1: "))
valor2 = float(input("digita o valor2: "))
operacao = input("digite a operação (+, -, *, /)")
separa = input("separe: ")
if operacao == "+":
    resultado = valor1 + valor2
elif operacao == "-":
    resultado = valor1 - valor2
elif operacao == "*":
    resultado = valor1 * valor2
elif operacao == "/":
    if valor1 or valor2 == 0:
        resultado = (f"Você não vai me destruir {nome}")
    else:
        resultado = valor1 / valor2
else:
    print("irmão isso nem existe")


print(f"{nome} o restultado da conta é {resultado} {separa}")
#eu