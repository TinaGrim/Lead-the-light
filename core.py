import os
from enum import Enum
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "assets", "images")
SOUND_DIR = BASE_DIR + "/assets/sounds"

FPS=60
WIDTH=800
HEIGHT=600
class GAME_STATE(Enum):
    NONE = 0
    MENU = 1
    PLAY = 2
    PAUSED = 3
    GAME_OVER = 4
LIGHTHOUSE_TURN_SPEED=120
LIGHTHOUSE_DEGREE = 18
LIGHTHOUSE_COLOR = (255, 240, 160)
LIGHTHOUSE_ALPHA = 70
class GameState:
    def __init__(self, state):
        self.current = state

# Game mechanic


# level
# class Level
# GameState
