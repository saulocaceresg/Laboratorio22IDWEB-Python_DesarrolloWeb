# (IGNORAR) Para que no subraye errores pequeños e irrelevantes de sintaxis
# pylint: disable=C0103, C0114, C0303, C0304, C0305, C0301, C0116
"""
7.	Crear una aplicación WSGI con dos rutas:
/ → devuelve “Inicio”
/saludo → devuelve “Hola mundo desde WSGI”
Cualquier otra → 404
"""
from wsgiref.simple_server import make_server
print("================================ EJERCICIO 5 (7.) ================================")

def app(environ, start_response):
    path = environ["PATH_INFO"]

    if path == "/":
        respuesta = b"Inicio"
        status = "200 OK"
    elif path == "/saludo":
        respuesta = b"Hola Mundo desde WSGI"
        status = "200 OK"
    else:
        respuesta = b"No encontrado"
        status = "404 NOT FOUND"
    
    headers = [("Content-Type", "text/plain")]
    start_response(status, headers)

    return [respuesta]

server = make_server("localhost", 8000, app)
print("WSGI CORRIENDO EN http://localhost:8000")
server.serve_forever()


print("==================================================================================")
