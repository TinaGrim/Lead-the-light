import pygame

# input handler
class InputHandler:
    def __init__(self):
        pass
    def exit_game(self,event):
        if event.type == pygame.QUIT:
            return False
        return True
    

# EventHandler
# class EventHanlder
