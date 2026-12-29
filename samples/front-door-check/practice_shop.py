"""A fictional shop with working and broken contact forms, for practice.

Run:  python samples/front-door-check/practice_shop.py
Then open http://127.0.0.1:8014/ and stop it with Ctrl+C.
It uses only the Python standard library, listens on this computer only
and forgets every message when it stops. It never sends real email.
"""
import json
import sys
from html import escape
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
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {{ margin: 0; background: #f6f1e7; color: #1f2a33; font: 20px/1.5 system-ui, sans-serif; }}
main {{ max-width: 38rem; margin: 3rem auto; padding: 2rem; background: #fffdf8; border-radius: 12px; }}
h1 {{ margin-top: 0; line-height: 1.2; }}
a {{ color: #0b5a6b; }}
li {{ margin: .5rem 0; }}
input, button {{ font: inherit; padding: .6rem .8rem; border-radius: 8px; border: 2px solid #5c6b75; }}
input {{ display: block; box-sizing: border-box; width: 100%; margin: .4rem 0 1rem; }}
button {{ background: #0b5a6b; border-color: #0b5a6b; color: #ffffff; }}
nav {{ margin-top: 2rem; font-size: 17px; }}
</style></head><body><main>{body}
<nav><a href="/">All practice shops</a> · <a href="/inbox">Owner's inbox</a></nav></main></body></html>"""
FORM = """<h1>Fern Street Framing</h1><p>A fictional shop. Ask us about a frame.</p>
<form method="post"><label>Your message <input name="message" required maxlength="500"></label>
<button>Send</button></form>"""


def inbox_page():
    if not INBOX:
        return "<h1>Owner's inbox</h1><p>No messages yet.</p>"
    rows = "".join(f"<li><b>{m['shop']}</b>: {escape(m['message'])}</li>" for m in INBOX)
    return f"<h1>Owner's inbox</h1><p>Messages received: {len(INBOX)}</p><ul>{rows}</ul>"


class Shop(BaseHTTPRequestHandler):
    def reply(self, status, body, title="Practice shops"):
        self.send(status, PAGE.format(title=title, body=body), "text/html")

    def send(self, status, text, kind):
        data = text.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        name = self.path.strip("/")
        if name == "inbox":
            self.reply(200, inbox_page(), "Owner's inbox")
        elif name == "inbox.json":
            self.send(200, json.dumps(INBOX), "application/json")
        elif name in SHOPS:
            self.reply(200, FORM, "Fern Street Framing")
        elif name == "":
            links = "".join(f'<li><a href="/{s}">{s}</a>: {d}</li>' for s, d in SHOPS.items())
            self.reply(200, "<h1>Practice shops</h1><p>Send each shop a message, then check "
                            f"the owner's inbox.</p><ul>{links}</ul>")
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
        self.reply(200, "<h1>Thanks! We'll be in touch.</h1>")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    try:
        server = HTTPServer(("127.0.0.1", PORT), Shop)
    except OSError:
        sys.exit(f"Port {PORT} is busy. Is the practice shop already running in another window?")
    print(f"Practice shops: http://127.0.0.1:{PORT}/  (press Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped. Every message is gone.")
