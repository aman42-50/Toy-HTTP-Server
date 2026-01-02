import os
import mimetypes

from tcp_server import TCPServer
from http_request import HTTPRequest


class HTTPServer(TCPServer):
    headers = {
        "Server": "ToyServer",
        "Content-Type": "text/html",
    }

    status_codes = {200: "OK", 404: "Not Found", 501: "Not Implemented"}

    def handle_request(self, data):
        request = HTTPRequest(data)
        handler = None

        try:
            handler = getattr(self, "handle_%s" % request.method)

        except AttributeError:
            handler = self.handle_501

        response = handler(request)
        return response

    def handle_GET(self, request: HTTPRequest):
        filename = request.uri.strip("/") if request.uri is not None else "invalid_file"

        if os.path.exists(filename):
            response_line = self.response_line(status_code=200)

            content_type = mimetypes.guess_type(filename)[0] or "text/html"
            extra_headers = {"Content-Type": content_type}
            response_headers = self.response_headers(extra_headers)

            response_body = ""
            with open(filename, "rb") as file:
                response_body = file.read()

        else:
            response_line = self.response_line(status_code=404)
            response_headers = self.response_headers()
            response_body = b"<h1>404 Not Found</h1>"

        blank_line = b"\r\n"

        response = b"".join(
            [response_line, response_headers, blank_line, response_body]
        )

        return response

    def handle_501(self, request: HTTPRequest):
        response_line = self.response_line(status_code=501)
        response_headers = self.response_headers()

        response_body = b"<h1>Not Implemented</h1>"

        blank_line = b"\r\n"

        response = b"".join(
            [response_line, response_headers, blank_line, response_body]
        )

        return response

    def response_line(self, status_code: int):
        http_version = "HTTP/1.1"
        status = self.status_codes[status_code]

        line = "%s %d %s\r\n" % (http_version, status_code, status)
        return line.encode()

    def response_headers(self, extra_headers: dict | None = None):
        headers_copy = self.headers.copy()

        if extra_headers:
            headers_copy.update(extra_headers)

        headers = ""
        for header, reason in headers_copy.items():
            headers += "%s: %s\r\n" % (header, reason)

        return headers.encode()
