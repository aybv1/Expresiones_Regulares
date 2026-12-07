import re

"""Verifica que toda la cadena cumpla el patrón.
"""

correo = "usuario@gmail.com"

if re.fullmatch(r'\w+@\w+\.\w+', correo):
    print("Correo válido")
    
else:
    print("Correo no válido")