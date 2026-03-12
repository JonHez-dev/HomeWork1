import numpy as np
import random

paloc=[(1,'♥'),(2,'♥'),(3,'♥'),(4,'♥'),(5,'♥'),(6,'♥'),(7,'♥'),(8,'♥'),(9,'♥'),(10,'♥'),(11,'♥'),(12,'♥'),(13,'♥')]
Palot=[(1,'♣'),(2,'♣'),(3,'♣'),(4,'♣'),(5,'♣'),(6,'♣'),(7,'♣'),(8,'♣'),(9,'♣'),(10,'♣'),(11,'♣'),(12,'♣'),(13,'♣')]
palop=[(1,'♠'),(2,'♠'),(3,'♠'),(4,'♠'),(5,'♠'),(6,'♠'),(7,'♠'),(8,'♠'),(9,'♠'),(10,'♠'),(11,'♠'),(12,'♠'),(13,'♠')]
palod=[(1,'♦'),(2,'♦'),(3,'♦'),(4,'♦'),(5,'♦'),(6,'♦'),(7,'♦'),(8,'♦'),(9,'♦'),(10,'♦'),(11,'♦'),(12,'♦'),(13,'♦')]

baraja=paloc+Palot+palop+palod
mano=[]
descarte=[]

def jugar():
    for i in range (3):
        print("dame el limite")
        numero = int(input(""))

        while(True):
            carta = random.randint(0,len(baraja))
            mano.append(baraja[carta])
            baraja.pop(carta)
            print(mano)
            print("Tus cartas son: ", mano)
            puntos=0

            for j in range(len(mano)):
                 if mano[j][0]>=11:
                   puntos=puntos+10
                 else:
                   puntos=puntos+mano[j][0]
                
            print("puntos: ", (numero-puntos))

            if puntos==numero:
              print("ganaste")
              break
            elif puntos>numero:
              print("Te pasaste")
              break
            print("Otra?")
            resp = input("y/n")
            resp.lower()
            if resp !='y':
               break

    descarte = descarte + mano
    mano = []
    print(baraja)
    print(descarte)


jugar()