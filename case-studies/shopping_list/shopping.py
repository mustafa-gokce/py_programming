"""
Serve the shopping list as a web page, for one person on this computer.
"""

import http.server
import urllib.parse

import page
import settings
import store

LENGTH_KEY = "Content-Length"  # header with the number of bytes in a body


class ShoppingHandler(http.server.BaseHTTPRequestHandler):
    """
    Handler of the requests for the shopping list.
    """

    timeout = 1  # seconds, a silent connection would block the next one

    def do_GET(self) -> None:
        """
        Send the page for the path /, and the status 404 for every other path.
        """
        if self.path != page.PAGE_ROUTE:
            self.send_response(http.HTTPStatus.NOT_FOUND)
            self.end_headers()
            return

        # load the list for each request, so the page shows what is saved
        shopping_list = store.ShoppingList(settings.LIST_PATH)
        shopping_list.load()

        # create the body, its length is counted in bytes and not in characters
        body = page.get_page(shopping_list.items).encode("utf-8")

        # send the status, the headers and the page
        self.send_response(http.HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header(LENGTH_KEY, str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        """
        Add or remove the item from the form, then send the browser back to the page.
        """
        if self.path not in (page.ADD_ROUTE, page.REMOVE_ROUTE):
            self.send_response(http.HTTPStatus.NOT_FOUND)
            self.end_headers()
            return

        # read the form, without its length read would wait for more bytes
        length = int(self.headers[LENGTH_KEY])
        form = self.rfile.read(length).decode("utf-8")

        # take the first value of the field, an empty one has no entry
        fields = urllib.parse.parse_qs(form)
        item = fields.get(page.ITEM_KEY, [""])[0]

        # load the list for each request, so no saved item is lost
        shopping_list = store.ShoppingList(settings.LIST_PATH)
        shopping_list.load()

        # add or remove the item, the path says which
        if self.path == page.ADD_ROUTE:
            shopping_list.add(item)
        else:
            shopping_list.remove(item)

        # send the browser back with GET, so a reload does not repeat the form
        self.send_response(http.HTTPStatus.SEE_OTHER)
        self.send_header("Location", page.PAGE_ROUTE)
        self.end_headers()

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
    address = (settings.HOST, settings.PORT)
    with http.server.HTTPServer(address, ShoppingHandler) as server:
        print(f"Open http://{settings.HOST}:{settings.PORT}/")

        # serve until Ctrl+C, it is the usual end and no error
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped")


if __name__ == "__main__":
    main()
