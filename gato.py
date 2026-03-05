#yovani
from animal import Animal

class Gato(Animal):

    peso = None
    __cantidad_patas = None 

          #sobre escribir el constructor 
    def __init__(self, nombre, edad, especie, color, peso):
        
        super().__init__(nombre, edad, especie, color)
        self.peso = peso

    def maullar(self):
        print(f"el gatito de nombre {self.nombre} de edad {self.edad} de especie {self.especie} de color {self.color} y de peso {self.peso} esta maullando🐈🐈😺")

    def mostrar_cantidad_patas(self):
        print(f"la cantidad de patas es {self.__cantidad_patas}")
    

     #get, set = get => obtener y set => insertar 
    def get_cantidad_patas(self):
        return self.__cantidad_patas
    
    def set_cantidad_patas(self, cantidad_patas):
        self.__cantidad_patas = cantidad_patas
