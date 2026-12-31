import pygame
from pygame.transform import scale

import entities
from core import GAME_STATE


# World
class world_render:
    def __init__(self, screen, assets, level):

        self.boat = entities.Boat(
            screen, level.boat["x"], level.boat["y"], assets, 80.0
        )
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
        self.ocean = assets.image("ocean/ocean.png", scale=0.7, alpha=None)
        self.ocean_rect = self.ocean.get_rect(
            center=(screen.get_width() // 2, screen.get_height() // 2)
        )
        self.screen = screen
        self.level = level
        self.boat_inside = False

    def update(self, dt, state):
        if state.current != GAME_STATE.PLAY:
            self.reset()
            return
        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.lighthouse.aim_position(mouse_x, mouse_y, dt)
        self.boat.update(dt, (mouse_x, mouse_y))
        self.is_boat_inside()

    def display(self, state):

        if state.current != GAME_STATE.PLAY:
            self.reset()
            return

        self.screen.blit(self.ocean, self.ocean_rect)
        self.lighthouse.render()
        self.boat.render()
        self.destination.render()

    def is_boat_inside(self):
        is_inside = self.lighthouse.is_circle_in_beam(
            self.boat.rect.centerx, self.boat.rect.centery, self.boat.radius
        )
        if is_inside:
            self.boat.change_boat_beam(True)
            self.boat_inside = True
        else:
            self.boat_inside = False
            self.boat.change_boat_beam(False)

    def reset(self):
        self.boat_inside = False


# other
# class HUD
