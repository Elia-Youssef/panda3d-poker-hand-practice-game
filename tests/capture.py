"""Render the game offscreen and save screenshots for visual verification.

Usage: python capture.py [output_dir]
Saves 01_launch.png (blue backs) and 02_deal.png (a dealt hand) so the table,
cards, faces, buttons, and HUD can be eyeballed without a live window.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "project"))

from panda3d.core import loadPrcFileData, Filename   # noqa: E402
loadPrcFileData("", "window-type offscreen")
loadPrcFileData("", "win-size 1280 720")

import deck            # noqa: E402
import main            # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else HERE


def save(app, name, frames=4):
    for _ in range(frames):
        app.taskMgr.step()
    path = os.path.join(OUT, name)
    ok = app.win.saveScreenshot(Filename.fromOsSpecific(path))
    print(("saved " if ok else "FAILED ") + path)


def run():
    app = main.PokerApp()
    save(app, "01_launch.png")

    # A deterministic, varied hand so the screenshot shows red and black, faces, suits.
    forced = [deck.Card(14, "S"), deck.Card(13, "H"), deck.Card(12, "D"),
              deck.Card(11, "C"), deck.Card(10, "S")]
    app._show_hand(forced)
    app.hands_dealt = 1
    app._refresh_counter()
    save(app, "02_deal.png")

    app.deal_hand()
    save(app, "03_random_deal.png")
    app.destroy()


if __name__ == "__main__":
    run()
    os._exit(0)
