import re

"""Devuelve una con todas las coincidencias.
"""
texto = "Tengo 15 manzanas y 20 naranjas"

numeros = re.findall(r'\d+', texto)

print (numeros)