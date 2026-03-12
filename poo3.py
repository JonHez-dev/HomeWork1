import random
import os

def pvp(j1,j2):
    while(True):
        os.system('cls')
        print("Ataca jugador 1: ", j1.name)
        print("vida:", j1.vida, "poder:",j1.poder,"fuerza:",j1.fuerza)
        print("")
        print("Defiende jugador 2: ", j2.name)
        print("vida: ", j2.vida," defensa: ",j2.defensa,", tamano: ",j2.tamano)
        print("")
        j2.defender(j1.atacar())
        input("")

        j2.olo(j1)

        if j2.vida==0:
            print(j2.name,"perdio, el ganador es el poderosisimo",j1.name)
            break

        os.system('cls')
        print("Ataca jugador 2: ", j2.name)
        print("vida:", j2.vida, "poder:",j2.poder,"fuerza:",j2.fuerza)
        print("")
        print("Defiende jugador 1: ", j1.name)
        print("vida: ", j1.vida," defensa: ",j1.defensa,", tamano: ",j1.tamano)
        j1.defender(j2.atacar())
        input("")

        j1.olo(j2)

        if j1.vida==0:
            print(j1.name,"perdio, el ganador es el poderosisimo",j2.name)
            break


class Tico():
    def __init__(self,name,olor,poder,fuerza,defensa,tamano):
        self.name=name
        self.olor=olor
        self.poder=poder
        self.fuerza=fuerza
        self.defensa=defensa
        self.tamano=tamano
        self.vida=100

    def bailar(self):
        numero=random.randint(0,100)
        texto=""
        if numero>self.poder:
            self.poder=0.6*self.poder
            texto=self.name+" Llegando se rompio la pierna y ahora tiene un poder de:"+str(int(self.poder))
            return texto
        else:
            texto=self.name+" Llegando se rompio la pierna y ahora tiene un poder de"+str(int(self.poder))
            return texto

    def atacar(self):
        pod=random.randint(0,int(self.poder/2))
        fuer=random.randint(0,int(self.fuerza/2))
        atack=pod+fuer
        print(self.name,"esta atacando con un poder de:",atack)
        print("")
        return atack
    
    def defender(self,ataque):
        defen=random.randint(0,int(self.defensa/2))
        taman=random.randint(0,int(self.tamano/2))
        diferencia=(defen+taman)-ataque
        print(self.name,"se defiende con un poder de:",(defen+taman))
        
        if diferencia<0:
            self.vida=self.vida+diferencia
            print("daño inflijido :",(-diferencia))
        else:
            print("se la pelaste a",self.name)
        if self.vida<0:
            self.vida=0

    def olo(self, selfDos):
        ol = random.randint(0,100)

        if ol < self.olor:
            print("Pero el olor de", self.name, "resto 5 de vida a", selfDos.name)
            selfDos.vida = selfDos.vida-5
            input("")
        


hugo=Tico("Huguito",50,45,30,20,15)
print(hugo.name)
print("Poder: " + str(hugo.poder) + " Fuerza: "+ str(hugo.fuerza) + " Defensa: " + str(hugo.defensa))
print(hugo.bailar())
print("")

judi=Tico("Judick",12,69,40,10,27)
print(judi.name)
print("Poder: " + str(judi.poder) + " Fuerza: "+ str(judi.fuerza) + " Defensa: " + str(judi.defensa))
print(judi.bailar())

input("... continuar")
pvp(hugo,judi)