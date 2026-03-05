#yovani
class Animal:
    #atributos = variables
    #constructor
    #metodos 

    #declarando atributos = propiedades = variables
    nombre = None
    edad = None
    especie = None
    color = None

    #constructor
    def __init__(self, nombre, edad, especie, color):
        self.nombre = nombre 
        self.edad = edad 
        self.especie = especie 
        self.color = color 

# crear metodos 
    def comer(self):
        print("Estoy Comiendo🤤")

    def hacer_sonido(self):
        print("estoy haciendo un sonido🦁")

    def dormir(self):
        print("estoy durmiendo🥱")

