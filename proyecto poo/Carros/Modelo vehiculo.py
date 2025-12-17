class Vehiculo:
    def __init__(self, modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible):
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.numero_puertas = numero_puertas
        self.capacidad_pasajeros = capacidad_pasajeros
        self.tipo_combustible = tipo_combustible

    def arranque(self):
        return f"Motor del {self.modelo} iniciado correctamente."

    def apagado(self):
        return f"El motor del {self.modelo} se ha detenido."

    def aceleracion_frenado(self):
        return f"{self.modelo} dispone de sistema de aceleración y frenado operativo."

    def sistema_direccion(self):
        return f"{self.modelo} equipado con sistema de dirección funcional."

    def climatizacion(self):
        return f"{self.modelo} incluye control de temperatura estándar."
    