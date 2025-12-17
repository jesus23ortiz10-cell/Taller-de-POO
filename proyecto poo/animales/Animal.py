class Animal:
    def __init__(self, nombre, edad, habitat, dieta, tamano, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamano = tamano
        self.color = color

    def moverse(self):
        return f" realiza desplazamientos en su entorno natural."

    def comunicacion(self):
        return f" emite señales para interactuar con otros."

    def alimentarse(self):
        return f" consume alimento para obtener energía."

    def adaptacion(self):
        return f" ha desarrollado características únicas para sobrevivir en su habitad."

    def dormir(self):
        return f" está en estado de reposo y recuperación."