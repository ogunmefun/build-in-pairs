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
from datetime import datetime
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
        if float(overall) < 5.5:
            problems.append(f"{brief.stem}: below the 5.5 limit")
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


def marginwatch():
    units = {"L": ("L", 1), "mL": ("L", Decimal("0.001")), "kg": ("kg", 1), "g": ("kg", Decimal("0.001"))}
    old, new = ({(r["supplier"], r["sku"]): r for r in sample(f"marginwatch/{f}.csv")} for f in ("before", "after"))
    out = {}
    for key in old | new:
        if key not in new or key not in old:
            out[key] = "missing" if key not in new else "new"
            continue
        (kind1, by1), (kind2, by2) = units[old[key]["unit"]], units[new[key]["unit"]]
        if kind1 != kind2:
            out[key] = "needs_review"
            continue
        a = Decimal(old[key]["case_usd"]) / (Decimal(old[key]["quantity"]) * by1)
        b = Decimal(new[key]["case_usd"]) / (Decimal(new[key]["quantity"]) * by2)
        out[key] = f"{(b / a - 1) * 100:.2f}"
    expect("MarginWatch sample", out, {
        ("North", "OIL-01"): "20.83", ("North", "RICE-02"): "0.00", ("South", "OIL-01"): "-10.00",
        ("North", "SAUCE-03"): "needs_review", ("North", "SALT-04"): "missing", ("South", "TEA-05"): "new"})


def queuelab():
    out = []
    for servers in (1, 2):
        free, waits = [0] * servers, []
        for job in sample("queuelab/arrivals.csv"):
            arrive, needs = int(job["arrival_min"]), int(job["service_min"])
            pick = free.index(min(free))
            start = max(arrive, free[pick])
            waits.append(start - arrive)
            free[pick] = start + needs
        out.append((waits, sum(waits) / 4, max(free)))
    expect("QueueLab sample", out, [([0, 3, 5, 5], 3.25, 10), ([0, 0, 2, 0], 0.5, 6)])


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


def big_print_calendar():
    plan = [a for a in sample("big-print-calendar/activities.csv") if a["status"] == "confirmed"]
    out = [(a["id"], "time") for a in plan if a["end"] <= a["start"]]
    good = [a for a in plan if a["end"] > a["start"]]
    for i, a in enumerate(good):
        for b in good[i + 1:]:
            if a["day"] == b["day"] and a["start"] < b["end"] and b["start"] < a["end"]:
                out += [(a["id"], b["id"], what) for what in ("room", "leader") if a[what] == b[what]]
    expect("Big Print Calendar sample", out, [("A5", "time"), ("A1", "A2", "room"), ("A3", "A6", "leader")])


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


def practice_shops():
    path = ROOT / "samples/front-door-check/practice_shop.py"
    spec = importlib.util.spec_from_file_location("practice_shop", path)
    shop = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(shop)
    server = HTTPServer(("127.0.0.1", 0), shop.Shop)
    threading.Thread(target=server.serve_forever, daemon=True).start()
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


def automation_studio():
    services = {s["id"]: s for s in sample("automation-studio/services.csv")}
    cards = [i for i, s in services.items() if s["active"] == "yes" and s["price_usd"]]
    blocked = {u["date"] for u in sample("automation-studio/unavailable.csv")}
    seen, out = set(), []
    for r in sample("automation-studio/requests.csv"):
        if r["click_id"] in seen:
            out.append("repeat")
        elif r["service"] not in cards:
            out.append("not offered")
        elif r["date"] in blocked:
            out.append("date taken")
        else:
            out.append("sent")
        seen.add(r["click_id"])
    expect("Automation Studio sample", (cards, out),
           (["P1", "P2", "P3"], ["sent", "repeat", "date taken", "not offered", "sent"]))


def league():
    games = sample("league-desk/fixtures.csv")
    points = dict.fromkeys(["Ash", "Birch", "Cedar", "Dogwood"], 0)
    for g in games:
        if g["status"] == "final":
            a, b = int(g["home_score"]), int(g["away_score"])
            points[g["home"]] += 3 if a > b else a == b
            points[g["away"]] += 3 if b > a else a == b
    slots = {(s["field"], s["start"]) for s in sample("league-desk/open-slots.csv")}
    stay = [g["game"] for g in games if g["status"] == "scheduled" and (g["field"], g["start"]) in slots]
    move = [g["game"] for g in games if g["status"] == "scheduled" and g["game"] not in stay]
    expect("Sports League sample", (points, stay, move, len(slots) - len(stay)),
           ({"Ash": 3, "Birch": 0, "Cedar": 1, "Dogwood": 1}, ["G3", "G5"], ["G4", "G6"], 2))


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


def small_samples():
    steps, ready = sample("show-me-again/steps.csv"), {}
    for s in steps:
        ready[s["app_version"]] = ready.get(s["app_version"], True) and bool(s["tap"])
    expect("Show Me Again sample", ready, {"5": True, "6": False})
    clips = [c["clip"] for c in sample("story-keeper/clips.csv") if c["share"] == "yes"]
    expect("Story Keeper sample", clips, ["C1", "C2", "C4", "C5"])
    text = read("samples/repair-atlas/manuals.md")
    found = re.findall(r"## (Iris \w+) · page (\d+)\s+(E\d)", text)
    expect("Repair Atlas sample", found, [("Iris 20", "4", "E7"), ("Iris 20S", "9", "E7"), ("Iris 20S", "10", "E8")])
    expect("Scam Pause sample has five messages", len(sample("scam-pause/messages.csv")), 5)


if __name__ == "__main__":
    pages = sorted((ROOT / "projects").glob("*.md"))
    check_links()
    check_boards(pages)
    check_scores(pages)
    check_coverage(pages)
    for test in (marginwatch, queuelab, ballpark, town_passport, big_print_calendar, front_door_history,
                 practice_shops, automation_studio, league, local_five, small_samples):
        test()
    print(f"\n{len(results) - sum(results)} of {len(results)} checks passed")
    sys.exit(any(results))
