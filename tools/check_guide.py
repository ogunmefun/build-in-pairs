"""Check this guide for broken links, mismatched scores and wrong sample answers.

Run from the main folder:  python tools/check_guide.py
It uses only the Python standard library and never goes online.
"""
import csv
import importlib.util
import json
import math
import re
import sys
import threading
from datetime import date, datetime, timedelta
from decimal import Decimal
from http.server import HTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
SCORES = ["Money", "Real use", "Finishable", "Success", "Edge", "Résumé"]
results = []


def check(name, problems):
    results.append(bool(problems))
    print(("FAIL  " if problems else "ok    ") + name)
    for problem in problems:
        print("        " + str(problem))


def expect(name, actual, wanted):
    check(name, [] if actual == wanted else [f"expected {wanted}", f"but got  {actual}"])


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def sample(path):
    return rows("samples/" + path)


def anchors(path):
    found = set()
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for title in re.findall(r"^#+ (.+)$", text, re.M):
        title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", title).lower()
        found.add(re.sub(r"[^\w\- ]", "", title).strip().replace(" ", "-"))
    return found


def check_links():
    problems, count = [], 0
    for page in sorted(ROOT.rglob("*.md")):
        for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target):
                continue
            count += 1
            name, _, anchor = target.partition("#")
            file = (page.parent / name).resolve() if name else page
            if not file.exists():
                problems.append(f"{page.relative_to(ROOT)}: {target} does not exist")
            elif anchor and file.suffix == ".md" and anchor not in anchors(file):
                problems.append(f"{page.relative_to(ROOT)}: {target} has no such heading")
    check(f"{count} links inside the guide", problems)


def check_boards(briefs):
    problems = []
    for brief in briefs:
        text = brief.read_text(encoding="utf-8")
        board = rows(f"boards/{brief.stem}.csv")
        tasks = dict(re.findall(r"\*\*(\d+-[A-D]\d) · [^*]+\*\* — (.+)", text))
        tracks = dict(re.findall(r"\*\*(\d+-[A-D]\d) · ([^*]+)\*\*", text))
        if len(board) != 16 or len(tasks) != 16:
            problems.append(f"{brief.stem}: needs 16 tasks in the brief and on the board")
        for row in board:
            if tasks.get(row["ID"], "").rstrip(".") != row["Work package"].rstrip("."):
                problems.append(f"{row['ID']}: the board and the brief disagree")
            if tracks.get(row["ID"]) != row["Track"] or row["Owner"] == row["Reviewer"]:
                problems.append(f"{row['ID']}: wrong track, or someone reviews their own work")
    check(f"{len(briefs)} task boards match their briefs", problems)


def check_scores(briefs):
    problems, card = [], read("SCORECARD.md")
    order = []
    for brief in briefs:
        text = brief.read_text(encoding="utf-8")
        overall = re.search(r"Rating ([\d.]+)/10", text).group(1)
        scores = [int(re.search(rf"{s} (\d+)", text).group(1)) for s in SCORES]
        if f"{sum(scores) / 6:.1f}" != overall:
            problems.append(f"{brief.stem}: {scores} averages {sum(scores) / 6:.2f}, not {overall}")
        if scores[3] > min(scores[1], scores[2]):
            problems.append(f"{brief.stem}: Success is above Real use or Finishable")
        if float(overall) < 8.0:
            problems.append(f"{brief.stem}: below the 8.0 limit")
        line = re.search(rf"^\| \d+ \| \[[^\]]+\]\(projects/{brief.name}\) (.+)$", card, re.M)
        if not line or [int(n) for n in re.findall(r"[🟢🟡🔴] (\d+)", line.group(1))] != scores:
            problems.append(f"{brief.stem}: the scorecard row is different")
        for link, shown in re.findall(rf"\(projects/({brief.name})\).*?\*\*(\d\.\d)\*\* \|$", read("README.md"), re.M):
            if shown != overall:
                problems.append(f"README shows {shown} for {link}, not {overall}")
    order = [float(n) for n in re.findall(r"^\| \d+ \| .+? \| \*\*([\d.]+)\*\*", card, re.M)]
    if order != sorted(order, reverse=True) or len(order) != len(briefs):
        problems.append("the scorecard is out of order or missing a project")
    check(f"{len(briefs)} ratings agree everywhere", problems)


def check_coverage(briefs):
    problems = []
    for page in ["README.md", "SCORECARD.md"]:
        problems += [f"{page} never links to {b.name}" for b in briefs if b.name not in read(page)]
    for page in ROOT.rglob("*.md"):
        for number in re.findall(r"(?:All|all|Compare all|\*\*)\s?(\d+)(?: software)? project", page.read_text(encoding="utf-8")):
            if int(number) != len(briefs):
                problems.append(f"{page.relative_to(ROOT)} says {number} projects")
    for name, page in [("portfolio", "PORTFOLIO.md"), ("launch", "LAUNCH.md"), ("sources", "SOURCES.md")]:
        for brief in briefs:
            title = re.search(rf"^\| \d+ \| \[([^\]]+)\]\(projects/{brief.name}\)", read("SCORECARD.md"), re.M).group(1)
            if f"| {title} |" not in read(page):
                problems.append(f"{page} has no row for {title}")
    check("every project appears in every table", problems)


def ballpark():
    rule = {r["rule"]: Decimal(r["value"]) for r in sample("ballpark/rules.csv")}
    out, step = {}, rule["round_outward_to_usd"]
    for job in sample("ballpark/past_jobs.csv"):
        size = int(job["sqft"])
        if not rule["smallest_tested_sqft"] <= size <= rule["largest_tested_sqft"]:
            out[job["job"]] = "needs a visit"
            continue
        price = rule["base_usd"] + size * rule["per_sqft_usd"]
        price = max(price * (rule["steep_multiplier"] if job["steep"] == "yes" else 1), rule["minimum_usd"])
        spread = price * rule["range_percent"] / 100
        low = max((price - spread) // step * step, rule["minimum_usd"])
        high = math.ceil((price + spread) / step) * step
        out[job["job"]] = (int(low), int(high), low <= Decimal(job["final_price_usd"]) <= high)
    expect("Ballpark sample", out, {"J1": (125, 175, True), "J2": (175, 245, True), "J3": (100, 115, True),
                                    "J4": (180, 250, False), "J5": "needs a visit"})


def town_passport():
    codes = {s["shop"]: s["code"] for s in sample("town-passport/shops.csv")}
    seen, out = set(), []
    for c in sample("town-passport/checkins.csv"):
        key = (c["player"], c["shop"])
        if c["scanned_at"] > "18:00":
            out.append("over")
        elif c["code"] != codes[c["shop"]]:
            out.append("refused")
        elif key in seen:
            out.append("repeat")
        elif c["received_at"] > "18:00":
            out.append("held")
        else:
            seen.add(key)
            out.append("stamp")
    finished = [p for p in ("P1", "P2") if all((p, s) in seen for s in codes)]
    expect("Town Passport sample", (out, finished),
           (["stamp", "repeat", "refused", "stamp", "stamp", "held", "over"], ["P1"]))


def front_door_history():
    misses, alerting, out = 0, False, []
    for run in sample("front-door-check/runs.csv"):
        misses = misses + 1 if run["result"] == "missing" else 0
        if misses == 2 and not alerting:
            alerting = True
            out.append(("alert", run["run"]))
        elif misses == 0 and alerting:
            alerting = False
            out.append(("recovered", run["run"]))
    when = lambda text: datetime.strptime(text, "%Y-%m-%d %H:%M")
    log = sample("front-door-check/replies.csv")
    minutes = [(when(r["replied_utc"]) - when(r["sent_utc"])).seconds // 60
               + (when(r["replied_utc"]) - when(r["sent_utc"])).days * 1440 for r in log if r["reply_type"] == "person"]
    waiting = (datetime(2030, 5, 10, 9) - when(log[2]["sent_utc"])).total_seconds() / 3600
    expect("Front Door Check history and replies", (out, minutes, waiting),
           ([("alert", "5"), ("recovered", "7")], [40, 1440], 66))


def start(path, handler):
    spec = importlib.util.spec_from_file_location("practice", ROOT / "samples" / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    server = HTTPServer(("127.0.0.1", 0), getattr(module, handler))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return module, server


def practice_shops():
    shop, server = start("front-door-check/practice_shop.py", "Shop")
    site, out = f"http://127.0.0.1:{server.server_port}", {}
    for name in shop.SHOPS:
        try:
            page = urlopen(f"{site}/{name}", data=f"message=TEST-{name}".encode()).read().decode()
        except HTTPError as error:
            page = error.read().decode()
        inbox = json.loads(urlopen(f"{site}/inbox.json").read())
        out[name] = ("Thanks!" in page, sum(m["message"] == f"TEST-{name}" for m in inbox))
    server.shutdown()
    expect("Front Door Check practice shops", out,
           {"works": (True, 1), "lost": (True, 0), "error": (False, 0), "twice": (True, 2)})


def first_client():
    services = {s["id"]: s for s in sample("first-client/services.csv")}
    cards = [i for i, s in services.items() if s["active"] == "yes" and s["price_usd"]]
    blocked = {u["date"] for u in sample("first-client/unavailable.csv")}
    seen, out = set(), []
    for r in sample("first-client/requests.csv"):
        if r["click_id"] in seen:
            out.append("repeat")
        elif r["service"] not in cards:
            out.append("not offered")
        elif r["date"] in blocked:
            out.append("date taken")
        else:
            out.append("sent")
        seen.add(r["click_id"])
    expect("First client sample", (cards, out),
           (["P1", "P2", "P3"], ["sent", "repeat", "date taken", "not offered", "sent"]))


def local_five():
    items = sample("local-five/items.csv")
    groups = {}
    for i in items:
        groups.setdefault((i["title"].split()[0], i["event_date"]), set()).add(i["start"])
    out = {}
    for i in items:
        if i["event_date"] < "2030-05-09":
            state = "dropped"
        elif not i["source"] or len(groups[(i["title"].split()[0], i["event_date"])]) > 1:
            state = "held"
        else:
            state = "sponsored" if i["paid"] == "yes" else "ready"
        out[i["item"]] = state
    expect("The Local Five sample", out, {"I1": "ready", "I2": "ready", "I3": "dropped", "I4": "held",
                                          "I5": "sponsored", "I6": "held", "I7": "held", "I8": "ready"})


def practice_app():
    module, server = start("app-rescue/practice_app.py", "App")
    site, out = f"http://127.0.0.1:{server.server_port}", {}

    def visit(path, data=None):
        try:
            answer = urlopen(site + path, data=data)
            return answer.status, answer.read().decode()
        except HTTPError as error:
            return error.code, error.read().decode()

    for version in module.SENT:
        own, other, staff, lost, stranger = (visit(f"/{version}/{p}") for p in (
            "booking/1?as=ana", "booking/2?as=ana", "admin?as=ana", "booking/99?as=ana", "booking/1"))
        for _ in range(2):
            visit(f"/{version}/request?as=ana", b"click=K1")
        stored = len(json.loads(visit("/requests.json")[1])[version])
        out[version] = ("Biscuit" in own[1], "Olive" in other[1], staff[0] == 200, "KEY" in lost[1], stranger[0], stored)
    server.shutdown()
    expect("App Rescue practice app", out, {"broken": (True, True, True, True, 401, 2),
                                            "fixed": (True, False, False, False, 401, 1)})


def paper_ramp():
    out = {}
    for d in sample("paper-ramp/documents.csv"):
        out[d["id"]] = {"no": "leave", "unknown": "ask"}.get(d["in_use"], "rebuild" if d["text"] == "scan" else "fix")
    expect("Paper Ramp documents", out, {"D1": "fix", "D2": "leave", "D3": "rebuild", "D4": "fix", "D5": "ask"})


def board_ready():
    today, out = date(2030, 5, 10), {}
    for c in sample("board-ready/contracts.csv"):
        if c["status"] == "draft":
            out[c["id"]] = "not shared"
        elif not c["event_date"]:
            out[c["id"]] = "ask"
        else:
            due = date.fromisoformat(c["event_date"]) + timedelta(days=30)
            sent = date.fromisoformat(c["emailed_date"]) if c["emailed_date"] else None
            if (sent or today) > due:
                out[c["id"]] = f"late {due}"
            elif not sent:
                out[c["id"]] = f"due {due}"
            else:
                out[c["id"]] = "done" if c["on_portal"] == "yes" else "not on portal"
    expect("Board Ready contracts", out, {"V1": "done", "V2": "late 2030-05-05", "V3": "due 2030-05-28",
                                          "V4": "not on portal", "V5": "not shared", "V6": "ask"})
    expect("Board Ready visitors", [v["can_open"] for v in sample("board-ready/visitors.csv")],
           ["yes", "no", "no", "ask the board"])


if __name__ == "__main__":
    pages = sorted((ROOT / "projects").glob("*.md"))
    check_links()
    check_boards(pages)
    check_scores(pages)
    check_coverage(pages)
    for test in (first_client, paper_ramp, practice_app, board_ready, ballpark, town_passport,
                 front_door_history, practice_shops, local_five):
        test()
    print(f"\n{len(results) - sum(results)} of {len(results)} checks passed")
    sys.exit(any(results))
