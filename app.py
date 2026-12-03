"""Minimal HTTP app used by the CI/CD sample project."""

from http.server import BaseHTTPRequestHandler, HTTPServer


class RequestHandler(BaseHTTPRequestHandler):
    """Respond with a health check or a short project description."""

    def do_GET(self):
        if self.path == "/health":
            body = b'{"status":"ok"}\n'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
        elif self.path == "/":
            body = b"OpenShift CI/CD Sample\n"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
        else:
            body = b"Not found\n"
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        """Keep the default request log, useful for OpenShift pod logs."""
        super().log_message(format_string, *args)


def main():
    """Start the HTTP server on the port provided by the platform."""
    server = HTTPServer(("0.0.0.0", 8080), RequestHandler)
    print("Serving OpenShift CI/CD Sample on port 8080", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
