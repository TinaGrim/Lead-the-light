import pygame
# entity
# class Boat
class lighthouse:
    def __init__(self,screen):
        self.screen = screen
    def render(self):
        x = self.screen.get_width() /2
        y = self.screen.get_height() /2
        box = pygame.Rect(x,y,20,20)
        
        pygame.draw.rect(self.screen,(255,0,0),box)
        
# class Destination