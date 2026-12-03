import pygame
import sys
from hanlder import InputHandler
import renders

# screens
class Menu:
    def __init__(self,screen, assets):
        self.screen = screen
        self.state = "menu"
        self.input_hanlder = InputHandler()
        self.world_render = renders.world_render(screen, assets)
        self.play_button = button(screen,sX=100)
        self.credit_button = button(screen,pY=25,sX=100)
        self.quit_button = button(screen,pY=50,sX=100)
    def displays(self):
        if self.state == "play":
            self.play()
        else:
            self.play_button.display()
            self.credit_button.display()
            self.quit_button.display()

    def event_hanlder(self,event):
        if self.state != "menu": 
            return
        if self.input_hanlder.click_on_button(event,self.play_button):
            self.play()
        elif self.input_hanlder.click_on_button(event,self.credit_button):
            self.credit()
        elif self.input_hanlder.click_on_button(event,self.quit_button):
            self.quit()
    def play(self):
        self.state = "play"
        self.world_render.entities_render()
        # print("it do shit now")
    def credit(self):
        print("it's showin")
    def quit(self):
            pygame.quit()
            sys.exit()
        # print("exit")
# class PlayScreen
# class ResultScreen

#custom buttons
class button:
    def __init__(self,screen,pX=0,pY=0,sX=10,sY=20,rgb=[0,0,0],sprite_location = None):
        self.screen = screen
        self.pX = pX
        self.pY = pY
        self.sX = sX
        self.sY = sY
        self.rgb = rgb
        self.sprite_location = sprite_location
        self.rect = pygame.Rect(self.pX,self.pY,self.sX,self.sY)
        if self.sprite_location != None:
            self.sprite = pygame.image.load(self.sprite_location).convert_alpha()
            self.rect = self.sprite.get_rect(center=(pX,pY))

    def display(self):
        if self.sprite_location != None:
            self.screen.blit(self.sprite,self.rect)
        else:
            pygame.draw.rect(self.screen,self.rgb,self.rect,border_radius=13)
