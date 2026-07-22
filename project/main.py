"""Poker Hand Practice - a self-contained Panda3D card game.

Run with:  python main.py

A flat green table holds five cards in a row, blue side up. Click Deal to turn all
five face-up with a random hand from a standard 52-card deck; the app names the
best poker hand and counts how many hands have been dealt. Click Restart to zero
the counter and deal a fresh hand. No chips, no betting. Every visual is built
from Panda3D primitives and built-in text; the game loads no external asset files.
"""

from panda3d.core import loadPrcFileData

import theme

# Window setup must be in place before ShowBase opens the window. Audio is disabled
# (the game has no sound) so a missing audio library can never break the launch.
loadPrcFileData("", "window-title %s" % theme.WINDOW_TITLE)
loadPrcFileData("", "win-size %d %d" % (theme.WIN_W, theme.WIN_H))
loadPrcFileData("", "audio-library-name null")

from direct.showbase.ShowBase import ShowBase            # noqa: E402
from direct.gui.DirectButton import DirectButton          # noqa: E402
from direct.gui.OnscreenText import OnscreenText          # noqa: E402
from direct.gui import DirectGuiGlobals as DGG            # noqa: E402
from panda3d.core import CardMaker, TextNode, WindowProperties  # noqa: E402

import deck as deck_module                                # noqa: E402
import evaluator                                          # noqa: E402
from cards_view import CardView                           # noqa: E402


def _table_quad(parent, name, color, half_w, half_h, y):
    """A flat coloured rectangle centred on the card row, used to build the table."""
    maker = CardMaker(name)
    maker.setFrame(-half_w, half_w, theme.CARD_Z - half_h, theme.CARD_Z + half_h)
    np = parent.attachNewNode(maker.generate())
    np.setColor(*color)
    np.setY(y)
    np.setTwoSided(True)
    return np


class PokerApp(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)

        self.disableMouse()                       # fixed camera; DirectGui still gets clicks
        self.setBackgroundColor(*theme.BG_COLOR)
        self.setFrameRateMeter(True)              # visible FPS read-out

        # Title is also set via the prc above; set it on the live window too. Guarded
        # because an offscreen buffer (used by the test harness) has no requestProperties.
        if hasattr(self.win, "requestProperties"):
            props = WindowProperties()
            props.setTitle(theme.WINDOW_TITLE)
            self.win.requestProperties(props)

        self.camera.setPos(*theme.CAMERA_POS)
        self.camera.lookAt(*theme.CAMERA_LOOK)
        self.camLens.setFov(*theme.CAMERA_FOV)

        self._build_table()
        self.cards = [CardView(self.render, i) for i in range(theme.CARD_COUNT)]
        self._build_hud()

        self.hands_dealt = 0
        self._refresh_counter()

    # ------------------------------------------------------------------ scene
    def _build_table(self):
        # Back to front: wooden rail, darker rim, then the green felt.
        _table_quad(self.render, "rail", theme.TABLE_RAIL, 10.2, 6.6, theme.RAIL_Y)
        _table_quad(self.render, "rim", theme.FELT_RIM, 9.3, 5.8, theme.RIM_Y)
        _table_quad(self.render, "felt", theme.FELT_GREEN, 8.6, 5.1, theme.FELT_Y)

    # ------------------------------------------------------------------ hud
    def _build_hud(self):
        OnscreenText(text=theme.TITLE_STR, pos=(0, 0.85), scale=0.10,
                     fg=theme.TITLE_COLOR, shadow=(0, 0, 0, 0.6),
                     align=TextNode.ACenter)

        self.counter_label = OnscreenText(
            text="", pos=(1.69, 0.82), scale=0.075, fg=theme.HUD_TEXT,
            shadow=(0, 0, 0, 0.6), align=TextNode.ARight, mayChange=True)

        self.hand_label = OnscreenText(
            text="", pos=(0, -0.42), scale=0.105, fg=theme.HUD_TEXT,
            shadow=(0, 0, 0, 0.6), align=TextNode.ACenter, mayChange=True)

        OnscreenText(text=theme.HINT_STR, pos=(0, -0.80), scale=0.052,
                     fg=theme.HINT_TEXT, align=TextNode.ACenter)

        OnscreenText(text=theme.RANKINGS_STR, pos=(0, -0.93), scale=0.040,
                     fg=theme.HINT_TEXT, align=TextNode.ACenter)

        self.deal_button = DirectButton(
            text=theme.DEAL_LABEL, command=self.deal_hand, scale=0.10,
            pos=(-0.42, 0, -0.62), text_fg=theme.BTN_TEXT, text_scale=0.85,
            text_pos=(0, -0.28), relief=DGG.RAISED, borderWidth=(0.04, 0.04),
            pad=(0.55, 0.32),
            frameColor=(theme.DEAL_BTN, theme.DEAL_BTN_HI, theme.DEAL_BTN_HI,
                        theme.DEAL_BTN))

        self.restart_button = DirectButton(
            text=theme.RESTART_LABEL, command=self.on_restart, scale=0.10,
            pos=(0.42, 0, -0.62), text_fg=theme.BTN_TEXT, text_scale=0.85,
            text_pos=(0, -0.28), relief=DGG.RAISED, borderWidth=(0.04, 0.04),
            pad=(0.42, 0.32),
            frameColor=(theme.RESTART_BTN, theme.RESTART_BTN_HI,
                        theme.RESTART_BTN_HI, theme.RESTART_BTN))

    # ------------------------------------------------------------------ state
    def _refresh_counter(self):
        self.counter_label.setText("%s%d" % (theme.COUNTER_PREFIX, self.hands_dealt))

    def _show_hand(self, hand):
        """Turn all five cards face-up to the given hand and name it."""
        for view, card in zip(self.cards, hand):
            view.set_card(card)
        self.hand_label.setText("%s%s" % (theme.HAND_PREFIX, evaluator.evaluate_hand(hand)))

    def deal_hand(self):
        """Deal button: one new hand, all five face-up, counter +1."""
        self._show_hand(deck_module.deal(theme.CARD_COUNT))
        self.hands_dealt += 1
        self._refresh_counter()

    def on_restart(self):
        """Restart button: counter back to 0, then a fresh face-up hand on the table.

        Named on_restart (not restart) on purpose: ShowBase already defines restart()
        to restart its task manager, and shadowing it breaks startup.
        """
        self.hands_dealt = 0
        self._refresh_counter()
        self._show_hand(deck_module.deal(theme.CARD_COUNT))


if __name__ == "__main__":
    PokerApp().run()
