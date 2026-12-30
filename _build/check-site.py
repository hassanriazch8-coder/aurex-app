#!/usr/bin/env python3
"""Fail if the website says something about Windows that the app does not.

The table on the landing page and ui-app/windows_state.py in the Aurex repo are two copies of the same
claim, and two copies drift. This does not generate one from the other, because the site groups parts
together for a reader and the app lists them one by one. It checks the parts that a buyer would be angry
about getting wrong, and it reads the app's file to do it, so a change there fails here.

    python3 _build/check-site.py          0 if the page agrees with the app
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUREX = Path("/mnt/d/claude/aurex")
sys.path.insert(0, str(AUREX / "ui-app"))

INDEX = (HERE.parent / "index.html").read_text()

# site phrasing for each state, as it appears in the Windows column
SAYS = {"yes": "Yes", "untested": "In it, not yet confirmed on a real PC",
        "off": "Switched off on purpose, see below", "no": "Not yet"}

# the row on the page -> the feature in the app it is standing in for
ROWS = {
    "Hands, the mouse and keyboard control": "hands",
    "Eyes, the screen context": "eyes",
    "Flow, hold a key and talk": "flow",
    "Ears, reads voice notes": "ears",
    "Automations and the job queue": "autos",
    "The built-in browser": "browser",
}

ok = True


def check(cond, what):
    global ok
    print(("PASS " if cond else "FAIL ") + what)
    ok = ok and bool(cond)


try:
    import windows_state as W
except ImportError:
    print("FAIL cannot read " + str(AUREX / "ui-app/windows_state.py") + ": is the Sovaurex repo there?")
    sys.exit(1)

for label, feat in ROWS.items():
    m = re.search(re.escape("<th scope=\"row\">" + label + "</th>") + r"(.*?)</tr>", INDEX, re.S)
    if not m:
        check(False, "the page still has a row for " + label)
        continue
    want = SAYS[W.WINDOWS[feat][0]]
    check(want in m.group(1), f"{label}: page says what the app says ({W.WINDOWS[feat][0]})")

# Flow is the one that hurt somebody, so the page has to warn, not just mark it
check("froze the keyboard" in INDEX, "the page says plainly what Flow did on Windows")
check("switched off" in INDEX.lower(), "the page says Flow is switched off, not merely broken")

# the price model, in both places it is stated
check("one payment" not in INDEX.lower(), "no leftover one-payment wording")
for n in ("$19", "$59", "$149", "$190", "$590", "$1,490"):
    check(n in INDEX, "the page shows " + n)

# the prices quoted as Anthropic's are Anthropic's
for model, price in (("Opus 5.5", "$4 in"), ("Sonnet 5.5", "$2 in"), ("Haiku 5.5", "$0.10 in")):
    check(model in INDEX and price in INDEX, f"{model} is quoted at {price} per million, as published")

print("site-check: " + ("all ok" if ok else "FAILED"))
sys.exit(0 if ok else 1)
