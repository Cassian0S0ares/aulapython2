import random

numero = random.randint(1, 10)

while True:
    try:
        usuario = int(input("fale um numero de 1 a 10: "))
        if usuario > numero:
            print("ta menor paizão")
        elif usuario < numero:
            print("ta maior")
        else:
            print("acertou")
            break
    except ValueError:
        print("um NUMERO de 1 A 10")





#eu