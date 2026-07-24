import random
MIN =1
MAX =100

numero_secreto =random.randint(MIN,MAX)

intento = 0
adivino = False

while intento<6 and not adivino :
  
    print(f"\nIntento {intento +1} de 6")

    numero_usuario = int(input("ingrese un numero entre 1 Y 100: "))

    intento +=1

    if numero_usuario==numero_secreto:
        print("¡correcto!")
        adivino = True

    elif numero_usuario > numero_secreto:
        print("el numero es menor")

    else:
        print ("el numero es mayor")


        if not adivino:
            print(f"\nperdiste, el numero era {numero_secreto}")