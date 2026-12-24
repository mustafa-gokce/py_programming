"""
Serve the poll as a web page, for one person on this computer.
"""

import http.server
import urllib.parse

import page
import settings
import store

LENGTH_KEY = "Content-Length"  # header with the number of bytes in a body


class PollHandler(http.server.BaseHTTPRequestHandler):
    """
    Handler of the requests for the poll.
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

        # load the votes for each request, so the page shows what is saved
        poll = store.Poll(settings.VOTES_PATH)
        poll.load()

        # create the body, its length is counted in bytes and not in characters
        body = page.get_page(poll.votes).encode("utf-8")

        # send the status, the headers and the page
        self.send_response(http.HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header(LENGTH_KEY, str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        """
        Add a vote for the day from the form, then send the browser back to the page.
        """
        if self.path != page.VOTE_ROUTE:
            self.send_response(http.HTTPStatus.NOT_FOUND)
            self.end_headers()
            return

        # read the form, without its length read would wait for more bytes
        length = int(self.headers[LENGTH_KEY])
        form = self.rfile.read(length).decode("utf-8")

        # take the first value of the field, a field that was not sent has no entry
        fields = urllib.parse.parse_qs(form)
        day = fields.get(page.DAY_KEY, [""])[0]

        # add the vote to the saved ones
        poll = store.Poll(settings.VOTES_PATH)
        poll.load()
        poll.add_vote(day)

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
    with http.server.HTTPServer(address, PollHandler) as server:
        print(f"Open http://{settings.HOST}:{settings.PORT}/")

        # serve until Ctrl+C, it is the usual end and no error
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped")


if __name__ == "__main__":
    main()
