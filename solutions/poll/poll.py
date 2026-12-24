"""
Serve the poll as a web page, for one person on this computer.
"""

import http.server
import pathlib
import urllib.parse

import page
import store

# only programs on this computer can reach this address
HOST = "127.0.0.1"
PORT = 8000
VOTES_PATH = pathlib.Path("votes.json")


class PollHandler(http.server.BaseHTTPRequestHandler):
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

        # the file is read for each request, so the page shows what is saved now
        poll = store.Poll(VOTES_PATH)

        # the length of the response is counted in bytes, not in characters
        body = page.get_page(poll.votes).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        """
        Add a vote for the day from the form, then send the browser back to the page.
        """
        if self.path != "/vote":
            self.send_response(404)
            self.end_headers()
            return

        # the browser says how many bytes it sends, and read must not wait for more
        length = int(self.headers["Content-Length"])
        form = self.rfile.read(length).decode("utf-8")

        # each name has a list of values, and a name that was not sent has no entry
        fields = urllib.parse.parse_qs(form)
        day = fields.get("day", [""])[0]
        store.Poll(VOTES_PATH).add_vote(day)

        # after 303 the browser requests the page with GET, so a reload does not send the form again
        self.send_response(303)
        self.send_header("Location", "/")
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
    server = http.server.HTTPServer((HOST, PORT), PollHandler)
    print(f"Open http://{HOST}:{PORT}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped")
    server.server_close()


if __name__ == "__main__":
    main()
