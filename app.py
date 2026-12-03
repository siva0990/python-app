from http.server import BaseHTTPRequestHandler, HTTPServer


def get_message():
    return "Hello from Python Application!"


class AppHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        message = get_message()

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(message.encode())


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 80), AppHandler)

    print("Python application running on port 80")

    server.serve_forever()
