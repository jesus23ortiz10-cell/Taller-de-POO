from automovil import Automovil
from camioneta_carga import CamionetaCarga

vehiculo_auto = Automovil("Toyota Corolla", "Rojo", "2.0", 4, 5, "Gasolina")
vehiculo_carga = CamionetaCarga("Ford Ranger", "Blanco", "3.0", 2, 3, "Diésel", 3500)

print(vehiculo_auto.arranque())
print(vehiculo_auto.climatizacion())

print(vehiculo_carga.arranque())
print(vehiculo_carga.info_extra())
