"""A fictional shop with working and broken contact forms, for practice.

Run:  python samples/front-door-check/practice_shop.py
Then open http://127.0.0.1:8014/ and stop it with Ctrl+C.
It uses only the Python standard library, listens on this computer only
and forgets every message when it stops. It never sends real email.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

PORT = 8014
MAX_BODY = 10_000
INBOX = []
SHOPS = {
    "works": "Message arrives once",
    "lost": "Says thanks, but the message never arrives",
    "error": "Shows an error page",
    "twice": "Message arrives two times",
}
FORM = """<h1>Fictional Fern Street Framing</h1>
<form method="post"><label>Your message <input name="message" required></label>
<button>Send</button></form>"""


class Shop(BaseHTTPRequestHandler):
    def reply(self, status, body, kind="text/html"):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        name = self.path.strip("/")
        if name == "inbox":
            self.reply(200, json.dumps(INBOX), "application/json")
        elif name in SHOPS:
            self.reply(200, FORM)
        elif name == "":
            links = "".join(f'<li><a href="/{s}">{s}</a>: {d}</li>' for s, d in SHOPS.items())
            self.reply(200, f'<h1>Practice shops</h1><ul>{links}</ul><a href="/inbox">Inbox</a>')
        else:
            self.reply(404, "<h1>Not found</h1>")

    def do_POST(self):
        name = self.path.strip("/")
        length = int(self.headers.get("Content-Length") or 0)
        if name not in SHOPS or not 0 < length <= MAX_BODY:
            self.reply(400, "<h1>Bad request</h1>")
            return
        text = parse_qs(self.rfile.read(length).decode()).get("message", [""])[0]
        if name == "error":
            self.reply(500, "<h1>Something went wrong</h1>")
            return
        for _ in range({"works": 1, "lost": 0, "twice": 2}[name]):
            INBOX.append({"shop": name, "message": text})
        self.reply(200, "<h1>Thanks! We will be in touch.</h1>")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"Practice shops: http://127.0.0.1:{PORT}/")
    try:
        HTTPServer(("127.0.0.1", PORT), Shop).serve_forever()
    except KeyboardInterrupt:
        pass
