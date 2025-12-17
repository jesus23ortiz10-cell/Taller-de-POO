from vehiculo import Vehiculo

class CamionetaCarga(Vehiculo):
    def __init__(self, modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible, capacidad_carga_kg):
        super().__init__(modelo, color, motor, numero_puertas, capacidad_pasajeros, tipo_combustible)
        self.capacidad_carga_kg = capacidad_carga_kg

    def info_extra(self):
        return f"{self.modelo} soporta hasta {self.capacidad_carga_kg} kilogramos de mercancía."
    