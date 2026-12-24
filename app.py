from http.server import BaseHTTPRequestHandler, HTTPServer


def get_message():
    return "Hello from Python Docker app!"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(get_message().encode())


if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), Handler)
    print("Server started on port 5000")
    server.serve_forever()
# break
# intentional break
