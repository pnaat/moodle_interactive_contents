import http.server
import socketserver
import os

PORT = 8000
DIRECTORY = ".."

class MyHttpRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Habilitar CORS para testes de iframe
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

handler_object = MyHttpRequestHandler

print(f"--- Laboratório de Testes PNAAT ---")
print(f"Servindo arquivos de: {os.path.abspath(DIRECTORY)}")
print(f"Acesse o Sample Site em: http://localhost:{PORT}/test_lab/index.html")

with socketserver.TCPServer(("", PORT), handler_object) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
        httpd.shutdown()
