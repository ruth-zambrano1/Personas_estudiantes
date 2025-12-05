from perro import Perro
from gato import Gato
from tortuga import Tortuga

perro1 = Perro("Lucas", "Labrador", 5 , "mono")
perro2 = Perro("Estrella", "Beagle", 4 , "marron")
perro3 = Perro("firulais", "Pastor Aleman", 3 , "gris")

print()
perro1.ladrar()
perro2.correr()

gato1 = Gato("Tomas", "vaquita", 5, "corto")
print(gato1.maullar())

tortuga1 = Tortuga("titi", "Galápago", 1000, "duro")
print(tortuga1.ruido())

print(tortuga1.alimentarse())
print(gato1.alimentarse())
print(perro1.alimentarse())

print(perro1.ruido())
print(gato1.ruido())
print(tortuga1.ruido())