import re

texto = "Mi numero es 12345"
resultado = re.search(r'\d+', texto)

if resultado:
    print(resultado.group())