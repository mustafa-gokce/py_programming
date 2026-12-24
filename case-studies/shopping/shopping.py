"""
Serve the shopping list as a web page, for one person on this computer.
"""

import http.server

# only programs on this computer can reach this address
HOST = "127.0.0.1"
PORT = 8000

# the page is only a heading for now
PAGE = "<h1>Shopping list</h1>"


class ShoppingHandler(http.server.BaseHTTPRequestHandler):
    """
    Answer the requests of the browser.
    """

    # one second without data closes a silent connection, so that it does not block the next one
    timeout = 1

    def do_GET(self) -> None:
        """
        Send the page for the path /, and the status 404 for every other path.
        """
        if self.path != "/":
            self.send_response(404)
            self.end_headers()
            return

        # the length of the response is counted in bytes, not in characters
        body = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_request(self, code: int | str = "-", size: int | str = "-") -> None:
        """
        Print a short line for each response, without the address and the time.
        """
        print(self.command, self.path, code)


def main() -> None:
    """
    Serve the page until Ctrl+C is pressed.
    """
    server = http.server.HTTPServer((HOST, PORT), ShoppingHandler)
    print(f"Open http://{HOST}:{PORT}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped")
    server.server_close()


if __name__ == "__main__":
    main()
