import pygame
import entites
# World
class world_render:
    def __init__(self,screen):
        self.lighthouse = entites.lighthouse(screen)
        self.screen = screen
    
    def entities_render(self):
        self.lighthouse.render()

# other
# class HUD
