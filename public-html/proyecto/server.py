# (IGNORAR) Para que no subraye errores pequeños e irrelevantes de sintaxis
# pylint: disable=C0103, C0114, C0303, C0304, C0305, C0301, C0116, W0603, R0911, R0912
"""
9.	Crear la siguiente estructura de proyecto:
 
Implementa un servidor WSGI avanzado en Python, sin usar frameworks, que permita:
•	Servir archivos estáticos (HTML, CSS, JS e imágenes) desde una carpeta /static/
•	Gestionar equipos de fútbol mediante una API con rutas dinámicas
•	Manejar errores y encabezados correctamente 
Endpoints requeridos:
a)	Listar equipos (GET /equipos). Devuelve un JSON con todos los equipos registrados.
Cada equipo debe tener:
id (incremental), nombre, ciudad, nivelAtaque, nivelDefensa [1..10]
[ 
 { "id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9} 
 { "id": 2, "nombre": "Barcelona", "ciudad": "Barcelona", "nivelAtaque": 9, "nivelDefensa": 8} 
 { "id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4} 
]
b)	Registrar un equipo (POST /equipos). Debe recibir un JSON con: 
nombre, ciudad, nivelAtaque, nivelDefensa. El servidor debe crear un equipo nuevo y asignarle un id
c)	Consultar equipo por ID (GET /equipos/<id>)
Debe devolver el JSON del equipo solicitado. Si no existe, devolver 404.
"""
from wsgiref.simple_server import make_server
import json
import os
print("================================ EJERCICIO 7 (8.) ================================")

equipos = [
    {"id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9},
    {"id": 2, "nombre": "Barcelona", "ciudad": "Barcelona", "nivelAtaque": 9, "nivelDefensa": 8},
    {"id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4},
]
next_id = 4

BASE_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(BASE_DIR, "static")

# ===================== FUNCION WSGI =====================
def app(environ, start_response):
    global next_id

    method = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]

    # ---------- SERVIR ARCHIVOS ESTATICOS ----------
    if path.startswith("/static/"):
        file_path = path.replace("/static/", "")
        full_path = os.path.join(STATIC_DIR, file_path)

        if not os.path.isfile(full_path):
            start_response("404 NOT FOUND", [("Content-Type", "text/plain")])
            return [b"Archivo no encontrado"]

        # Detectar tipo MIME
        if full_path.endswith(".html"):
            content_type = "text/html"
        elif full_path.endswith(".css"):
            content_type = "text/css"
        elif full_path.endswith(".js"):
            content_type = "application/javascript"
        elif full_path.endswith(".png"):
            content_type = "image/png"
        elif full_path.endswith(".jpg") or full_path.endswith(".jpeg"):
            content_type = "image/jpeg"
        else:
            content_type = "application/octet-stream"

        with open(full_path, "rb") as f:
            content = f.read()

        start_response("200 OK", [("Content-Type", content_type)])
        return [content]

    # ---------- GET /equipos ----------
    if method == "GET" and path == "/equipos":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode("utf-8")]

    # ---------- POST /equipos ----------
    if method == "POST" and path == "/equipos":
        try:
            length = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(length)
            data = json.loads(body)

            nuevo = {
                "id": next_id,
                "nombre": data["nombre"],
                "ciudad": data["ciudad"],
                "nivelAtaque": int(data["nivelAtaque"]),
                "nivelDefensa": int(data["nivelDefensa"]),
            }

            equipos.append(nuevo)
            next_id += 1

            start_response("201 CREATED", [("Content-Type", "application/json")])
            return [json.dumps(nuevo).encode("utf-8")]

        except Exception:
            start_response("400 BAD REQUEST", [("Content-Type", "application/json")])
            return [b'{"error":"Datos invalidos"}']

    # ---------- GET /equipos/<id> ----------
    if method == "GET" and path.startswith("/equipos/"):
        try:
            equipo_id = int(path.split("/")[-1])
        except ValueError:
            start_response("404 NOT FOUND", [("Content-Type", "application/json")])
            return [b'{"error":"Equipo no encontrado"}']

        for equipo in equipos:
            if equipo["id"] == equipo_id:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(equipo).encode("utf-8")]

        start_response("404 NOT FOUND", [("Content-Type", "application/json")])
        return [b'{"error":"Equipo no encontrado"}']

    # ---------- RUTA NO VALIDA ----------
    start_response("404 NOT FOUND", [("Content-Type", "application/json")])
    return [b'{"error":"Ruta no valida"}']


# ===================== SERVIDOR =====================
if __name__ == "__main__":
    print("Servidor WSGI corriendo en http://localhost:8000")
    print("Archivos estaticos en /static/")
    server = make_server("localhost", 8000, app)
    server.serve_forever()

print("==================================================================================")
