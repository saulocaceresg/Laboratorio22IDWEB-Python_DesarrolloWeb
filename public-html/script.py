# (IGNORAR) Para que no subraye errores pequeños e irrelevantes de sintaxis
# pylint: disable=C0103, C0114, C0303, C0304, C0305, C0301, C0116
"""
3. Hacer una petición GET a https://httpbin.org/get y mostrar: IP, headers y args
"""
print("================================ EJERCICIO 1 (3.) ================================")
# pip3 install requests
import requests
print(requests.__version__)

r = requests.get("https://httpbin.org/get", timeout=10)
data = r.json()

print("IP:", data["origin"])
print("Headers:", data["headers"])
print("Args:", data["args"])

print("==================================================================================")
