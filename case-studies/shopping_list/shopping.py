"""
Serve the first page of the shopping list, for one person on this computer.
"""

import http.server

HOST = "127.0.0.1"  # only programs on this computer can reach this address
PORT = 8000  # stands behind the host in the address
PAGE = "<h1>Shopping list</h1>"  # page with one heading


class ShoppingHandler(http.server.BaseHTTPRequestHandler):
    """
    Handler of the requests for the shopping list.
    """

    timeout = 1  # seconds, a silent connection would block the next one

    def do_GET(self) -> None:
        """
        Send the page for the path /, and the status 404 for every other path.
        """
        if self.path != "/":
            self.send_response(http.HTTPStatus.NOT_FOUND)
            self.end_headers()
            return

        # create the body, its length is counted in bytes and not in characters
        body = PAGE.encode("utf-8")

        # send the status, the headers and the page
        self.send_response(http.HTTPStatus.OK)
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
    # open the server, with gives its port back at the end, also after an error
    with http.server.HTTPServer((HOST, PORT), ShoppingHandler) as server:
        print(f"Open http://{HOST}:{PORT}/")

        # serve until Ctrl+C, it is the usual end and no error
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped")


if __name__ == "__main__":
    main()
