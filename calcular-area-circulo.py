# Paso1: Pedir ingresar el radio de un circulo

import math


radio = float(input("POr favor ingresar el radio de un circulo: "))

# Paso2:Calcular el area de un circulo con la formula area = PI*r^2

area = math.pi * (radio**2)

# Paso3: Mostrar el resultado al usuario

print("EL area de un circulo con radio", radio, "es", area)
