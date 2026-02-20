from exemplo06 import acelera
from sorvete import sorvete

print("calculadora de fisica")
operecao = input("Escolha a operação (aceleracao ou sorvete):)")
if operecao == "aceleracao":
    acelera()
elif operacao == "sorvete":
    sorvete()
else:
    print("aprenda a ler")

#eu