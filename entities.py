import pygame


# entity


class Boat:
    def __init__(self,screen,x,y, assets) -> None:
        self.screen = screen
        self.x = x
        self.y = y
        self.image = assets.image("boat/boat_ne.png", alpha=True)
        self.rect = self.image.get_rect()
    def render(self):
        self.screen.blit(self.image, self.rect)


class lighthouse:
    def __init__(self,screen, x, y):
        self.screen = screen
        self.x = x
        self.y = y
        self.box = pygame.Rect(self.x,self.y,20,20)

    def render(self):
        pygame.draw.rect(self.screen,(255,0,0),self.box)

class destination:
    def __init__(self,screen, x, y):
        self.screen = screen
        self.x = x
        self.y = y
        self.box = pygame.Rect(self.x,self.y,20,20)

    def render(self):
        pygame.draw.rect(self.screen,(255,255,0),self.box)
# class Destination
