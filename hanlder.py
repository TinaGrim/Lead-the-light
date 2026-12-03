import pygame

# input handler
class InputHandler:
    def __init__(self):
        pass
    def exit_game(self,event):
        return event.type != pygame.QUIT
        
    def click_on_button(self,event,button_sprite):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if button_sprite.rect.collidepoint(event.pos):
                return True
        return False
        

# EventHandler
# class EventHanlder
