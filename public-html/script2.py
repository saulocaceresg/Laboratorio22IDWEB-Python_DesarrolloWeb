# (IGNORAR) Para que no subraye errores pequeños e irrelevantes de sintaxis
# pylint: disable=C0103, C0114, C0303, C0304, C0305, C0301, C0116
"""
4.	Usando la API de PokéAPI, listar los primeros 10 Pokémon (solo sus nombres)
"""
import requests
print("================================ EJERCICIO 2 (4.) ================================")

# Los primeros die comenzando desde el principio
params = { "limit": 10, "offset": 0 }

r = requests.get("https://pokeapi.co/api/v2/pokemon", params=params, timeout=10)

data = r.json()

# For in para recorrer los nombres
for i in data["results"]:
    print(i["name"])

print("==================================================================================")

