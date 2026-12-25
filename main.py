import pygame
import handler
# import renders
import func_screens
import import_assets
from core import GAME_STATE, GameState, WIDTH, HEIGHT, FPS
import renders
import level

pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT ))
pygame.display.set_caption("Lead The Light")
clock = pygame.time.Clock()
running = True

#declear class here
game_state = GameState(GAME_STATE.NONE)
game_handle = handler.InputHandler()

#level
level = level.Level(seed="oun_nana", width=WIDTH, height=HEIGHT)

# assets
assets = import_assets.Assets()
assets.image("boat/boat_ne.png", scale=None, alpha=True)

#screen render
menu = func_screens.Menu(screen,game_state, assets)
play_screen = func_screens.PlayScreen(screen, game_state)

#world render
world_render = renders.world_render(screen, assets,level)


dt = clock.tick(FPS) / 1000.0

# 2. Main game loop
while running:
    for event in pygame.event.get():
        running = game_handle.exit_game(event)
        if game_state.current == GAME_STATE.MENU:
            menu.event_handler(event)
        elif game_state.current == GAME_STATE.PLAY or game_state.current == GAME_STATE.PAUSED:
            play_screen.event_handler(event)
        
    screen.fill("White")
    
    #screen function write here
    # dont touch ts =D
    if game_state.current == GAME_STATE.MENU:
        menu.displays()
    elif game_state.current == GAME_STATE.PLAY or game_state.current == GAME_STATE.PAUSED:
        play_screen.display()
        
    elif game_state.current == GAME_STATE.GAME_OVER:
        pass
    elif game_state.current == GAME_STATE.NONE:
        game_state.current = GAME_STATE.MENU
    #noo noo upper
    
    world_render.display(game_state)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
# class Game
