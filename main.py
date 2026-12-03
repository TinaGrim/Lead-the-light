import pygame
import hanlder
# import renders
import func_screens

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Lead The Light")
clock = pygame.time.Clock()
running = True

#declear class here
game_handle = hanlder.InputHandler()

#screen render
menu = func_screens.Menu(screen)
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
