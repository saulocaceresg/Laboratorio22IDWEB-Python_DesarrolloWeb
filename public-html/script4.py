# (IGNORAR) Para que no subraye errores pequeños e irrelevantes de sintaxis
# pylint: disable=C0103, C0114, C0303, C0304, C0305, C0301, C0116
"""
6.	Hacer un servidor que reciba un POST con {"a": 5, "b": 3} y devuelva la suma
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
print("================================ EJERCICIO 4 (6.) ================================")

class API(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers["Content-Length"])
        body = self.rfile.read(length)
        data = json.loads(body)

        suma = data["a"] + data["b"]
        respuesta = {"resultado": suma}

        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(respuesta).encode())

server = HTTPServer(("localhost", 8000), API)
server.serve_forever()


print("==================================================================================")
