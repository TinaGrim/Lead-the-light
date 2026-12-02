import pygame
import hanlder

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Lead The Light")
clock = pygame.time.Clock()
running = True

#declear class here
game_handle = hanlder.InputHandler()

# 2. Main game loop
while running:
    for event in pygame.event.get():
        running = game_handle.exit_game(event)

    screen.fill((30, 30, 30))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
# class Game
