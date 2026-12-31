import pygame

# import renders
import func_screens
import handler
import import_assets
import level
import renders
from core import FPS, GAME_STATE, HEIGHT, WIDTH, GameState

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lead The Light")
clock = pygame.time.Clock()
running = True

# declear class here
game_state = GameState(GAME_STATE.NONE)
game_handle = handler.InputHandler()

# level
level = level.Level(seed="oun_nana", width=WIDTH, height=HEIGHT, lighthouse_radius=260)

# assets
assets = import_assets.Assets()


# screen render
menu = func_screens.Menu(screen, game_state, assets)
play_screen = func_screens.PlayScreen(screen, game_state)

# world render
world_render = renders.world_render(screen, assets, level)



# 2. Main game loop
while running:
    dt = clock.tick(FPS) / 1000.0
    
    for event in pygame.event.get():
        running = game_handle.exit_game(event)
        if game_state.current == GAME_STATE.MENU:
            menu.event_handler(event)
        elif (
            game_state.current == GAME_STATE.PLAY
            or game_state.current == GAME_STATE.PAUSED
        ):
            play_screen.event_handler(event)

    screen.fill("White")
    
    world_render.update(dt, game_state)
    world_render.display(game_state)
    
    # screen function write here
    # dont touch ts =D
    if game_state.current == GAME_STATE.MENU:
        menu.displays()
    elif (
        game_state.current == GAME_STATE.PLAY or game_state.current == GAME_STATE.PAUSED
    ):
        play_screen.display()

    elif game_state.current == GAME_STATE.GAME_OVER:
        pass
    elif game_state.current == GAME_STATE.NONE:
        game_state.current = GAME_STATE.MENU
    # noo noo upper


    pygame.display.flip()

pygame.quit()
# class Game
