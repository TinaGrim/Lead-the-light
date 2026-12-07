import pygame

import entites
from core import GAME_STATE


# World
class world_render:
    def __init__(self, screen, assets, level):

        self.boat = entites.Boat(screen, level.boat["x"], level.boat["y"], assets)
        self.lighthouse = entites.lighthouse(
            screen, level.lighthouse["x"], level.lighthouse["y"]
        )
        self.destination = entites.destination(screen, level.destination["x"], level.destination["y"])
        self.screen = screen
        self.level = level

    def display(self, state):
        if state.current == GAME_STATE.PLAY:
            self.lighthouse.render()
            self.boat.render()
            self.destination.render()


# other
# class HUD
