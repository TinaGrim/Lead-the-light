import pygame


# entity


class Boat:
    def __init__(self,screen, assets) -> None:
        self.screen = screen
        self.x = self.screen.get_width() /2
        self.y = self.screen.get_height() /2
        self.image = assets.image("boat/boat_ne.png", alpha=True)
    def render(self):
        self.screen.blit(self.image,(self.x, self.y))


class lighthouse:
    def __init__(self,screen):
        self.screen = screen
        self.x = self.screen.get_width() /2
        self.y = self.screen.get_height() /2
        self.box = pygame.Rect(self.x,self.y,20,20)

    def render(self):
        pygame.draw.rect(self.screen,(255,0,0),self.box)

# class Destination
