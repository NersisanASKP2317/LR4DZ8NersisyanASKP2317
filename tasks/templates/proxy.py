# proxy.py
# Контейнер-прицеп (Sidecar) для обеспечения HTTPS
# Паттерн: Ambassador / Sidecar

import http.server
import http.client
import ssl
import socketserver

PORT_HTTPS = 8443
PORT_HTTP = 8000
TARGET_HOST = 'localhost'

class SidecarProxy(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):
        """Перенаправление GET-запроса на основное приложение"""
        conn = http.client.HTTPConnection(TARGET_HOST, PORT_HTTP)
        conn.request("GET", self.path, headers=self.headers)
        response = conn.getresponse()

        self.send_response(response.status)
        for header, value in response.getheaders():
            self.send_header(header, value)
        self.end_headers()
        self.wfile.write(response.read())
        conn.close()
        print(f"[Sidecar] GET {self.path} -> {response.status}")

    def do_POST(self):
        """Перенаправление POST-запроса на основное приложение"""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)

        conn = http.client.HTTPConnection(TARGET_HOST, PORT_HTTP)
        conn.request("POST", self.path, body=body, headers=self.headers)
        response = conn.getresponse()

        self.send_response(response.status)
        for header, value in response.getheaders():
            self.send_header(header, value)
        self.end_headers()
        self.wfile.write(response.read())
        conn.close()
        print(f"[Sidecar] POST {self.path} -> {response.status}")

# Запуск контейнера-прицепа с поддержкой HTTPS
try:
    # Попытка загрузить сертификаты (если есть)
    certfile = 'cert.pem'
    keyfile = 'key.pem'

    httpd = socketserver.TCPServer(("", PORT_HTTPS), SidecarProxy)
    httpd.socket = ssl.wrap_socket(httpd.socket, certfile=certfile, keyfile=keyfile, server_side=True)

    print(f"Контейнер-прицеп (Sidecar) запущен")
    print(f"HTTPS на порту {PORT_HTTPS}")
    print(f"Перенаправление трафика на localhost:{PORT_HTTP}")
    httpd.serve_forever()

except FileNotFoundError:
 
    print(f"ОШИБКА: Сертификаты не найдены!")
    print(f"Для работы контейнера-прицепа выполните:")
    print(f"openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes")

except Exception as e:
    print(f"Ошибка: {e}")