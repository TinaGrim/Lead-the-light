import pygame

import entities
from core import GAME_STATE


# World
class world_render:
    def __init__(self, screen, assets, level):

        self.boat = entities.Boat(screen, level.boat["x"], level.boat["y"],assets, 80.0 )
        self.lighthouse = entities.lighthouse(
            screen,
            level.lighthouse["x"],
            level.lighthouse["y"],
            assets,
            level.lighthouse["light_radius"],
        )
        self.destination = entities.destination(
            screen, level.destination["x"], level.destination["y"]
        )
        self.screen = screen
        self.level = level


    def update(self,dt, state):
        if state.current != GAME_STATE.PLAY:
            return
        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.lighthouse.aim_position(mouse_x, mouse_y, dt)
        self.boat.update(dt, (mouse_x, mouse_y))
    
    def display(self, state):
        
        if state.current != GAME_STATE.PLAY:
            return

        self.lighthouse.render()
        self.boat.render()
        self.destination.render()


# other
# class HUD
