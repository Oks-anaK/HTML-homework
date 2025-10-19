import http.server
import socketserver
import os

# Настройки сервера
hostname = "localhost"
serverPort = 8081  # Если 8080 занят, то 8081

# --- Переменные для HTML-файла ---
HTML_FILE = "contacts.html"
# Получаем директорию, где находится main.py
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE_PATH = os.path.join(SCRIPT_DIR, HTML_FILE)


class Handler(http.server.SimpleHTTPRequestHandler):
    """Дочерний от встроенного класса, который умеет отдавать файлы из текущей директории."""
    def __init__(self, *args, **kwargs):
        # Указываем директорию, из которой отдавать статические файлы.
        # Директория, где находится main.py
        super().__init__(*args, directory=SCRIPT_DIR, **kwargs)

    def do_GET(self):
        """Открывает HTML-файл для чтения."""
        if self.path == "/" or self.path.startswith(
            "/contacts"
        ):  # Или путь к HTML, если не '/'
            try:
                with open(HTML_FILE_PATH, "r", encoding="utf-8") as file:
                    html_content = file.read()

                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(bytes(html_content, "utf-8"))
            except FileNotFoundError:
                self.send_response(404)
                self.send_header("Content-type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write(bytes(f"Файл {HTML_FILE} не найден.", "utf-8"))
        else:
            # Для всех остальных запросов (например, /css/bootstrap.min.css)
            # используем стандартный обработчик SimpleHTTPRequestHandler
            # который будет искать файлы в директории, указанной при инициализации
            super().do_GET()


# --- Инициализация веб-сервера ---
if __name__ == "__main__":
    # Создаем TCP-сервер
    webServer = socketserver.TCPServer((hostname, serverPort), Handler)

    print(f"Сервер запущен на http://{hostname}:{serverPort}")
    print(
        "Статические файлы (CSS, JS, HTML) будут отдаваться из директории:", SCRIPT_DIR
    )

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass  # Обработка Ctrl+C

    webServer.server_close()
    print("Сервер остановлен.")
