class Botella:
    def __init__(self, marca, capacidad, tapa):
        self.marca = marca
        self.capacidad = capacidad
        self.tapa = tapa

    def llenar_botella(self, capacidad):
        print(f"Proceso de llenado iniciado con: {capacidad}")
        print(f"Tipo de tapa utilizada: {self.tapa}")

    def cerrar_tapa(self, dato_cantidad):
        print(f"Tapa aplicada del tipo: {self.tapa}")
        print(f"Total de tapas empleadas: {dato_cantidad}")
        return dato_cantidad
    
    def imprimir_info(self):
        # Metodo que imprime la informacion de los atributos
        print(f"Marca del producto: {self.marca}")
        print(f"Volumen del envase: {self.capacidad}")
        print(f"Tipo de cierre: {self.tapa}")