import random
import os

def pvp(j1,j2):
    while(True):
        os.system('cls')
        print("Empieza jugador 1", j1.name,"vida:",j1.vida)
        print("poder: ",j1.poder,", fuerza: ",j1.fuerza)
        print("")
        print("jugador 2", j2.name,"vida:",j2.vida)
        print("defensa: ",j2.defensa,", tamano: ",j2.tamano)
        j2.defender(j1.atacar())
        input("")

        if j2.vida==0:
            print(j2.name,"perdio, el ganador es el poderosisimo",j1.name)
            break

        os.system('cls')
        print("Empieza jugador 2", j2.name,"vida:",j2.vida)
        print("poder: ",j2.poder,", fuerza: ",j2.fuerza)
        print("")
        print("jugador 1", j1.name,"vida:",j1.vida)
        print("defensa: ",j1.defensa,", tamano: ",j1.tamano)
        j1.defender(j2.atacar())
        input("")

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
        print(numero)
        texto=""
        if numero>self.poder:
            texto=self.name+" se rompio la pierna"
            self.poder=0.6*self.poder
            return texto
        else:
            texto=self.name+" se esta burlando de ti"
            return texto

    def atacar(self):
        pod=random.randint(0,int(self.poder/2))
        fuer=random.randint(0,int(self.fuerza/2))
        atack=pod+fuer
        print(self.name,"esta atacando con un poder de:",atack)
        input("")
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
        input("")


hugo=Tico("Huguito",50,45,30,20,15)
print(hugo.name)
print(hugo.poder)
print(hugo.bailar())

judi=Tico("Judick",12,69,40,10,27)
print(judi.name)
print(judi.poder)
print(judi.bailar())
input("... continuar")
pvp(hugo,judi)