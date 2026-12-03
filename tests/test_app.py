"""Unit tests for the sample HTTP application."""

import unittest
from io import BytesIO

from app import RequestHandler


class RequestHandlerTests(unittest.TestCase):
    """Test the routes without starting a listening server."""

    def make_handler(self, path):
        handler = RequestHandler.__new__(RequestHandler)
        handler.path = path
        handler.request_version = "HTTP/1.1"
        handler.requestline = "GET " + path + " HTTP/1.1"
        handler.command = "GET"
        handler.client_address = ("127.0.0.1", 0)
        handler.close_connection = True
        handler._headers_buffer = []
        handler.wfile = BytesIO()
        response = handler.wfile
        return handler, response

    def test_health_endpoint_returns_ok(self):
        handler, response = self.make_handler("/health")
        handler.do_GET()
        self.assertIn(b'{"status":"ok"}', response.getvalue())

    def test_root_endpoint_names_project(self):
        handler, response = self.make_handler("/")
        handler.do_GET()
        self.assertIn(b"OpenShift CI/CD Sample", response.getvalue())

    def test_unknown_route_returns_not_found(self):
        handler, response = self.make_handler("/missing")
        handler.do_GET()
        self.assertIn(b"Not found", response.getvalue())


if __name__ == "__main__":
    unittest.main()
