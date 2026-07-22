"""Offscreen launch + interaction smoke test (no visible window needed).

Builds the real app, renders frames, and exercises Deal x10 and Restart, asserting
the counter and face-up state behave. Catches import errors, render-path errors,
and state bugs without a display. Run: python smoke_launch.py
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "project"))

from panda3d.core import loadPrcFileData   # noqa: E402
loadPrcFileData("", "window-type offscreen")

import main            # noqa: E402


def step(app, n=3):
    for _ in range(n):
        app.taskMgr.step()


def run():
    app = main.PokerApp()
    failures = 0

    def check(cond, msg):
        nonlocal failures
        print(("PASS  " if cond else "FAIL  ") + msg)
        if not cond:
            failures += 1

    step(app)
    check(app.hands_dealt == 0, "counter starts at 0")
    check(all(cv.card is None for cv in app.cards), "all 5 cards start face-down")

    app.deal_hand()
    step(app)
    check(app.hands_dealt == 1, "Deal sets counter to 1")
    check(all(cv.card is not None for cv in app.cards), "Deal turns all 5 cards face-up")

    for _ in range(9):
        app.deal_hand()
        step(app, 1)
    check(app.hands_dealt == 10, "10 Deals -> counter is 10")

    app.on_restart()
    step(app)
    check(app.hands_dealt == 0, "Restart resets counter to 0")
    check(all(cv.card is not None for cv in app.cards), "Restart leaves a face-up 5-card hand")

    # A short soak: many rapid Deal/Restart cycles must not raise.
    try:
        for i in range(300):
            (app.deal_hand if i % 3 else app.on_restart)()
            app.taskMgr.step()
        check(True, "300 rapid Deal/Restart cycles ran without error")
    except Exception as exc:   # noqa: BLE001
        check(False, "soak raised: %r" % exc)

    print("\n%s  (%d failure(s))" % ("ALL PASS" if failures == 0 else "FAILURES", failures))
    app.destroy()
    return failures


if __name__ == "__main__":
    code = 1 if run() else 0
    sys.stdout.flush()
    # Hard-exit so the offscreen graphics pipe tears down cleanly on all platforms.
    os._exit(code)
