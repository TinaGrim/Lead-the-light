import pygame
import entites
from core import GAME_STATE
# World
class world_render:
    def __init__(self,screen, assets):
        self.boat = entites.Boat(screen, assets)
        self.lighthouse = entites.lighthouse(screen)
        self.screen = screen
    
    def display(self,state):
        if state == GAME_STATE.PLAY:
            self.lighthouse.render()
            self.boat.render()

# other
# class HUD
