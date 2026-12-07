import re

"""Busca coincidencia unicamente al inicio de la cadena.
""I"""

texto = "Python es genial"

resultado = re.match(r'Python', texto)

if resultado:
    print("Coincidencia encontrada")
else:
    print("No hay coincidencia encontrada")