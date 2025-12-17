from modelo_botella import Botella

class Botella_plastico(Botella):
    def __init__(self, marca, capacidad, tapa, diseno, material, pigmento):
        super().__init__(marca, capacidad, tapa)
        self.diseno = diseno
        self.material = material
        self.pigmento = pigmento

    def reciclar_botella(self):
        print(f"Iniciando proceso de reciclaje. Componente: {self.material}")

    def imprimir_info(self):
        super().imprimir_info()
        print(f"Diseño del envase: {self.diseno}")
        print(f"Componente principal: {self.material}")
        print(f"Tonalidad aplicada: {self.pigmento}")
        return "Datos obtenidos exitosamente"
    