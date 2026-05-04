# app.py
# Основное приложение контейнера защиты УБИ.167
# Версия: 2.0 (с поддержкой HTTPS через контейнер-прицеп)

import http.server
import socketserver

PORT = 8000

# Простой HTTP-сервер для раздачи статического контента
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:

    print(f"Контейнер защиты УБИ.167")
    print(f"Основное приложение запущено на порту {PORT} (HTTP)")
    print(f"Ожидание запросов от контейнера-прицепа...")
    httpd.serve_forever()