# (IGNORAR) Para que no subraye errores pequeños e irrelevantes de sintaxis
# pylint: disable=C0103, C0114, C0303, C0304, C0305, C0301, C0116
"""
5.	Crear un servidor que responda:
/       HTML estático
/saludo JSON con {"msg": "Hola"}

"""
from http.server import SimpleHTTPRequestHandler, HTTPServer
import json
print("================================ EJERCICIO 3 (5.) ================================")

class MiHandler(SimpleHTTPRequestHandler):
    """
    Handler para ejecutar servidor
    """
    def do_GET(self):
        if self.path == "/":
            self.path = "/public-html/index.html"
            return super().do_GET()
        
        elif self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()

            respuesta = {"msg": "Hola"}
            self.wfile.write(json.dumps(respuesta))

        else:
            super().do_GET()


server = HTTPServer(("localhost", 8000), MiHandler)
print("Servidor corriendo en http://localhost:8000")
server.serve_forever()


print("==================================================================================")
