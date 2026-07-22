"""Single source of truth for the Poker Hand Practice game.

Pure data: window settings, colours (RGBA 0..1), card geometry, scene-graph
positions, and on-screen text. No Panda3D imports, so it stays cheap to read and
import. Every other module pulls its numbers and strings from here, which keeps
the look consistent and makes tuning a one-file job.

Style: plain ASCII, no em dashes, no hidden characters.
"""

# ----------------------------------------------------------------- window
WINDOW_TITLE = "Poker Hand Practice"
WIN_W = 1280
WIN_H = 720

# ----------------------------------------------------------------- palette (RGBA 0..1)
BG_COLOR = (0.04, 0.20, 0.10, 1.0)     # dark felt behind everything (no black ever shows)
FELT_GREEN = (0.06, 0.42, 0.20, 1.0)   # the table top
FELT_RIM = (0.05, 0.28, 0.13, 1.0)     # darker border around the felt
TABLE_RAIL = (0.28, 0.17, 0.09, 1.0)   # wooden rail behind the felt

CARD_FACE_WHITE = (0.98, 0.98, 0.96, 1.0)
CARD_EDGE = (0.08, 0.08, 0.10, 1.0)    # thin dark outline behind each card
CARD_BACK_BLUE = (0.13, 0.24, 0.72, 1.0)   # plain solid blue back

TEXT_RED = (0.78, 0.05, 0.05, 1.0)     # hearts + diamonds
TEXT_BLACK = (0.07, 0.07, 0.07, 1.0)   # spades + clubs

TITLE_COLOR = (1.0, 0.84, 0.28, 1.0)   # gold title
HUD_TEXT = (0.96, 0.97, 0.95, 1.0)     # counter, hand name
HINT_TEXT = (0.86, 0.92, 0.86, 1.0)    # softer helper line

DEAL_BTN = (0.13, 0.55, 0.25, 1.0)     # green Deal button
DEAL_BTN_HI = (0.18, 0.68, 0.33, 1.0)
RESTART_BTN = (0.16, 0.33, 0.72, 1.0)  # blue Restart button
RESTART_BTN_HI = (0.24, 0.45, 0.85, 1.0)
BTN_TEXT = (1.0, 1.0, 1.0, 1.0)

# ----------------------------------------------------------------- card geometry (world units)
CARD_W = 2.0
CARD_H = 2.9
CARD_GAP = 0.6
CARD_COUNT = 5
CARD_Z = 0.7                            # vertical centre of the card row in the 3D scene
CARD_EDGE_PAD = 0.10                    # how far the dark outline sticks out past the card
CARD_TEXT_SCALE = 1.05                  # height of the rank/suit glyphs on a face

# X centre of each of the five card slots, centred on x = 0
_STEP = CARD_W + CARD_GAP
_START = -_STEP * (CARD_COUNT - 1) / 2.0
CARD_X = [_START + i * _STEP for i in range(CARD_COUNT)]

# Y depths (camera looks down +Y, so smaller Y is nearer the camera / drawn in front)
RAIL_Y = 2.6
RIM_Y = 2.3
FELT_Y = 2.0
CARD_Y = 0.0
FACE_TEXT_Y = -0.04                     # nudge glyphs in front of the white face

# ----------------------------------------------------------------- camera
CAMERA_POS = (0.0, -20.0, 0.7)
CAMERA_LOOK = (0.0, 0.0, 0.7)
CAMERA_FOV = (52.0, 32.0)               # (horizontal, vertical) degrees, framed for 1280x720

# ----------------------------------------------------------------- on-screen strings
TITLE_STR = "POKER HAND PRACTICE"
COUNTER_PREFIX = "Hands Dealt: "
HAND_PREFIX = "Hand: "
HINT_STR = "Click Deal to draw a new hand"
RANKINGS_STR = ("Hand rankings (best to lowest):  Royal Flush  >  Straight Flush  >  "
                "Four of a Kind  >  Full House  >  Flush  >  Straight  >  "
                "Three of a Kind  >  Two Pair  >  Pair  >  High Card")
DEAL_LABEL = "Deal"
RESTART_LABEL = "Restart"
