#yovani
from perro import Perro
from gato import Gato

def principal():
    print("------------------------------")
    print("Yovani")
    print("programacion orientada a objetos🐯")
    print("------------------------------")

    perrito = Perro("firulays", 1, "chusco", "negro")
    print(perrito.nombre)
    print(perrito.edad)
    print(perrito.especie)
    print(perrito.color)

    print("-----------------😂😂😂😂😂😂😂😂😂---------------------")

    perrito2 = Perro("fido", 2, "chiguagua", "cafe")
    print(perrito2.nombre)
    print(perrito2.edad)
    print(perrito2.especie)
    print(perrito2.color)
    perrito.comer()

    perrito2.dormir()

    print("-------------------------")
    gatito = Gato("michi", 3, "angora", "blanco", 3)  


    gatito.maullar()
    gatito.set_cantidad_patas(4)
    gatito.mostrar_cantidad_patas()

principal()
