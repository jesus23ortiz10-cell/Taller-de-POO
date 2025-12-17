from modelo_botella import Botella
from modelo_botella_plastico import Botella_plastico
from modelo_botella_vidrio import Botella_vidrio

# Programa principal
# Implementación de la lógica de negocio
# Creación de instancia de la clase padre

instancia_botella = Botella("sprite", "1.5L", "Especial")
instancia_botella.imprimir_info()

# Creación de instancia de la clase derivada Botella_Plastico

instancia_plastico = Botella_plastico("manzana postobon", "2.5L", "Comun", "Redondo", "plastico", "Sin pigmento")
resultado_plastico = instancia_plastico.imprimir_info()
print(resultado_plastico)

# Creación de instancia de la clase derivada Botella_Vidrio

instancia_vidrio = Botella_vidrio("colombiana", "1.5L", "Comun", "Cubo", "Vidrio", "Roja")
resultado_vidrio = instancia_vidrio.imprimir_info()
print(resultado_vidrio)
