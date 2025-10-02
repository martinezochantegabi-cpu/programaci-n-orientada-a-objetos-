# Clase Padre
class Animal:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

# Subclase 1: Perro
class Perro(Animal):
    def __init__(self, nombre, especie, edad, raza, dueno):
        super().__init__(nombre, especie, edad)
        self.raza = raza
        self.dueno = dueno


# Subclase 2: Gato
class Gato(Animal):
    def __init__(self, nombre, especie, edad, color, vida_casa):
        super().__init__(nombre, especie, edad)
        self.color = color
        self.vida_casa = vida_casa  # True o False


# Creando objetos
animal1 = Animal("Tigre", "Felino", 7)
perro1 = Perro("Max", "Canino", 5, "Labrador", "Carlos")
gato1 = Gato("Michi", "Felino", 3, "Blanco", True)

# Mostrar datos accediendo a los atributos directamente
print(animal1.nombre, animal1.especie, animal1.edad)
print(perro1.nombre, perro1.especie, perro1.edad, perro1.raza, perro1.dueno)
print(gato1.nombre, gato1.especie, gato1.edad, gato1.color, gato1.vida_casa)

