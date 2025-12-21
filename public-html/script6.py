# (IGNORAR) Para que no subraye errores pequeños e irrelevantes de sintaxis
# pylint: disable=C0103, C0114, C0303, C0304, C0305, C0301, C0116, W0603
"""
8.	Implementar un servidor WSGI en Python que gestione un conjunto de libros mediante una API sencilla. El servidor debe permitir consultar y registrar libros usando rutas HTTP. Separa la app del server
a)	Listar libros (GET /libros): el servidor debe devolver un JSON con todos los libros almacenados.
    [
        { "id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949 }
    ]
b)	Registrar un nuevo libro (POST /libros). Debe recibir un JSON con los campos:
    titulo, autor, anio. El servidor debe crear el libro y asignar un id incremental automáticamente.
c)	Consultar un libro por ID (GET /libros/<id>)
Debe devolver el libro cuyo id coincida con el solicitado. Si el libro no existe, responder con código 404.
"""
from wsgiref.simple_server import make_server
import json
print("================================ EJERCICIO 6 (8.) ================================")

libros = []
next_id = 1

def app(environ, start_response):
    global next_id

    method = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]

    headers = [("Content-Type", "application/json")]

    # GET /libros
    if method == "GET" and path == "/libros":
        start_response("200 OK", headers)
        return [json.dumps(libros).encode("utf-8")]

    # POST /libros
    if method == "POST" and path == "/libros":
        length = int(environ.get("CONTENT_LENGTH", 0))
        body = environ["wsgi.input"].read(length)
        data = json.loads(body)

        libro = {
            "id": next_id,
            "titulo": data["titulo"],
            "autor": data["autor"],
            "anio": data["anio"]
        }

        libros.append(libro)
        next_id += 1

        start_response("201 CREATED", headers)
        return [json.dumps(libro).encode("utf-8")]

    # GET /libros/<id>
    if method == "GET" and path.startswith("/libros/"):
        try:
            libro_id = int(path.split("/")[-1])
        except ValueError:
            start_response("404 NOT FOUND", headers)
            return [b'{"error": "Libro no encontrado"}']

        for libro in libros:
            if libro["id"] == libro_id:
                start_response("200 OK", headers)
                return [json.dumps(libro).encode("utf-8")]

        start_response("404 NOT FOUND", headers)
        return [b'{"error": "Libro no encontrado"}']

    # Cualquier otra ruta
    start_response("404 NOT FOUND", headers)
    return [b'{"error": "Ruta no valida"}']

server = make_server("localhost", 8000, app)

print("Servidor WSGI corriendo en http://localhost:8000")

server.serve_forever()



print("==================================================================================")
