"""Visual for a single card, built from Panda3D primitives and built-in text.

Each CardView builds its geometry once (a dark outline, a blue back, a white
face, and two text nodes for rank and suit) and then only toggles visibility and
updates the text on later deals. Reusing the nodes instead of rebuilding them
keeps repeated Deal/Restart cheap, leak-free, and comfortably above 30 FPS.
"""

from panda3d.core import CardMaker, TextNode

import theme


def _quad(parent, name, color, frame, y):
    """Attach a flat coloured rectangle (CardMaker quad) under `parent`."""
    maker = CardMaker(name)
    maker.setFrame(*frame)
    np = parent.attachNewNode(maker.generate())
    np.setColor(*color)
    np.setY(y)
    return np


def _text_node(parent, name, scale, z):
    """Attach a centred, reusable TextNode under `parent` and return it."""
    node = TextNode(name)
    node.setAlign(TextNode.ACenter)
    node.setText("")
    np = parent.attachNewNode(node)
    np.setScale(scale)
    np.setPos(0, theme.FACE_TEXT_Y, z)
    return node


class CardView:
    """One of the five cards on the table. Shows either its blue back or a face."""

    def __init__(self, parent, index):
        hw = theme.CARD_W / 2.0
        hh = theme.CARD_H / 2.0
        pad = theme.CARD_EDGE_PAD

        self.card = None
        self.root = parent.attachNewNode("card%d" % index)
        self.root.setPos(theme.CARD_X[index], theme.CARD_Y, theme.CARD_Z)
        # Two-sided so the quad shows regardless of which way its normal faces.
        self.root.setTwoSided(True)

        # Dark outline behind everything, always visible, gives the card a clean edge.
        _quad(self.root, "edge", theme.CARD_EDGE,
              (-hw - pad, hw + pad, -hh - pad, hh + pad), 0.06)

        # Back group: a single plain, solid blue rectangle (the dark edge frames it).
        self.back = self.root.attachNewNode("back")
        _quad(self.back, "back_main", theme.CARD_BACK_BLUE, (-hw, hw, -hh, hh), 0.0)

        # Face group: white card with a big rank above a big suit letter.
        self.face = self.root.attachNewNode("face")
        _quad(self.face, "face_white", theme.CARD_FACE_WHITE, (-hw, hw, -hh, hh), 0.0)
        self.rank_text = _text_node(self.face, "rank%d" % index,
                                    theme.CARD_TEXT_SCALE, 0.55)
        self.suit_text = _text_node(self.face, "suit%d" % index,
                                    theme.CARD_TEXT_SCALE, -0.78)

        self.set_face_down()

    def set_face_down(self):
        """Show the blue back; clear any held card."""
        self.card = None
        self.face.hide()
        self.back.show()

    def set_card(self, card):
        """Show this card face-up: white face with its rank and suit, coloured by suit."""
        self.card = card
        colour = theme.TEXT_RED if card.is_red else theme.TEXT_BLACK
        self.rank_text.setText(card.rank_label)
        self.rank_text.setTextColor(*colour)
        self.suit_text.setText(card.suit)
        self.suit_text.setTextColor(*colour)
        self.back.hide()
        self.face.show()
