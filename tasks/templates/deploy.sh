#!/bin/bash


echo "Контейнер защиты УБИ.167"
echo "Развертывание с контейнером-прицепом"


# Генерация самоподписанного сертификата (если не существует)
if [ ! -f "cert.pem" ] || [ ! -f "key.pem" ]; then
    echo "Генерация TLS-сертификата..."
    openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes -subj "/CN=localhost"
fi

# Запуск основного приложения
echo "Запуск основного приложения (порт 8000)..."
python3 app.py &
APP_PID=$!

# Запуск контейнера-прицепа
echo "Запуск контейнера-прицепа (порт 8443, HTTPS)..."
python3 proxy.py &
PROXY_PID=$!

echo ""
echo "Контейнер защиты УБИ.167 запущен"
echo "Доступ через HTTPS: https://localhost:8443"
echo "Для остановки: kill $APP_PID $PROXY_PID"
