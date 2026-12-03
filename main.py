import pygame
import hanlder
# import renders
import func_screens
import import_assets

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Lead The Light")
clock = pygame.time.Clock()
running = True

#declear class here
game_handle = hanlder.InputHandler()
# assets
assets = import_assets.Assets()
assets.image("boat/boat_ne.png", scale=None, alpha=True)

#screen render
menu = func_screens.Menu(screen, assets)
# 2. Main game loop
while running:
    for event in pygame.event.get():
        running = game_handle.exit_game(event)
        menu.event_hanlder(event)

    screen.fill("White")
    
    #screen function write here
    menu.displays()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
# class Game
