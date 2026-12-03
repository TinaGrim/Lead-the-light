import pygame
import entites
# World
class world_render:
    def __init__(self,screen, assets):
        self.boat = entites.Boat(screen, assets)
        self.lighthouse = entites.lighthouse(screen)
        self.screen = screen
    
    def entities_render(self):
        self.lighthouse.render()
        self.boat.render()

# other
# class HUD
