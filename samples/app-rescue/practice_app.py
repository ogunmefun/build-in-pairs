"""A fictional pet-sitting app with four planted problems, for practice.

Run:  python samples/app-rescue/practice_app.py
Then open http://127.0.0.1:8015/ and stop it with Ctrl+C.
It uses only the Python standard library, listens on this computer only
and forgets everything when it stops. The sign-in is pretend and the key is fake.
Never copy the "broken" half into a real project.
"""
import json
import sys
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

PORT = 8015
MAX_BODY = 10_000
OWNERS = {"ana": "Ana", "ben": "Ben"}
BOOKINGS = {"1": ("ana", "Biscuit the dog, June 14"), "2": ("ben", "Olive the cat, June 15")}
SENT = {"broken": [], "fixed": []}
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {{ margin: 0; background: #f6f1e7; color: #1f2a33; font: 20px/1.5 system-ui, sans-serif; }}
main {{ max-width: 38rem; margin: 3rem auto; padding: 2rem; background: #fffdf8; border-radius: 12px; }}
h1 {{ margin-top: 0; line-height: 1.2; }}
a {{ color: #0b5a6b; }}
li {{ margin: .5rem 0; }}
button {{ font: inherit; padding: .6rem .8rem; border-radius: 8px; border: 0; background: #0b5a6b; color: #fff; }}
nav {{ margin-top: 2rem; font-size: 17px; }}
</style></head><body><main>{body}
<nav><a href="/">Practice app menu</a></nav></main></body></html>"""


def menu():
    parts = ["<h1>Practice app</h1><p>You are signed in as Ana. Try each step in both versions.</p>"]
    for version in SENT:
        parts.append(f"""<h2>{version.title()} version</h2><ul>
<li><a href="/{version}/booking/1?as=ana">Open Ana's booking</a></li>
<li><a href="/{version}/booking/2?as=ana">Open Ben's booking as Ana</a></li>
<li><a href="/{version}/admin?as=ana">Open the staff page as Ana</a></li>
<li><a href="/{version}/booking/99?as=ana">Open a booking that doesn't exist</a></li></ul>
<form method="post" action="/{version}/request?as=ana"><input type="hidden" name="click" value="K1">
<button>Send request K1 to the {version} version</button></form>""")
    return "".join(parts)


class App(BaseHTTPRequestHandler):
    def reply(self, status, title, text=""):
        self.send(status, PAGE.format(title=title, body=f"<h1>{title}</h1><p>{escape(text)}</p>"), "text/html")

    def send(self, status, text, kind):
        data = text.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def where(self):
        url = urlsplit(self.path)
        user = parse_qs(url.query).get("as", [""])[0]
        return url.path.strip("/").split("/"), user

    def do_GET(self):
        path, user = self.where()
        if path == [""]:
            self.send(200, PAGE.format(title="Practice app", body=menu()), "text/html")
        elif path == ["requests.json"]:
            self.send(200, json.dumps(SENT), "application/json")
        elif path[0] not in SENT:
            self.reply(404, "Not found")
        elif user not in OWNERS:
            self.reply(401, "Please sign in")
        elif path[1:] == ["admin"]:
            if path[0] == "fixed":
                self.reply(403, "Staff only")
            else:
                self.reply(200, "Staff page", "All customers: " + ", ".join(OWNERS.values()))
        elif len(path) == 3 and path[1] == "booking":
            self.booking(path[0], path[2], user)
        else:
            self.reply(404, "Not found")

    def booking(self, version, number, user):
        if number not in BOOKINGS:
            if version == "fixed":
                self.reply(404, "Booking not found")
            else:
                self.reply(500, "Error", f"KeyError: '{number}' in bookings.py, API_KEY=FAKE-KEY-FOR-PRACTICE")
            return
        owner, details = BOOKINGS[number]
        if version == "fixed" and owner != user:
            self.reply(404, "Booking not found")
        else:
            self.reply(200, f"{OWNERS[owner]}'s booking", details)

    def do_POST(self):
        path, user = self.where()
        length = int(self.headers.get("Content-Length") or 0)
        if len(path) != 2 or path[0] not in SENT or path[1] != "request" or not 0 < length <= MAX_BODY:
            self.reply(400, "Bad request")
            return
        if user not in OWNERS:
            self.reply(401, "Please sign in")
            return
        click = parse_qs(self.rfile.read(length).decode()).get("click", [""])[0]
        sent = SENT[path[0]]
        if path[0] == "broken" or [user, click] not in sent:
            sent.append([user, click])
        self.reply(200, "Request sent", f"This version has stored {len(sent)} request(s).")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    try:
        server = HTTPServer(("127.0.0.1", PORT), App)
    except OSError:
        sys.exit(f"Port {PORT} is busy. Is the practice app already running in another window?")
    print(f"Practice app: http://127.0.0.1:{PORT}/  (press Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped. Everything is forgotten.")
