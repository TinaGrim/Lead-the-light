import pygame
import sys
from handler import InputHandler
import renders
from core import GAME_STATE

# screens
class Menu:
    def __init__(self,screen,game_state, assets):
        self.screen = screen
        self.game_state = game_state
        self.input_handler = InputHandler()
        self.play_button = button(screen,sX=100)
        self.credit_button = button(screen,pY=25,sX=100)
        self.quit_button = button(screen,pY=50,sX=100)
        
    def displays(self):

        self.play_button.display()
        self.credit_button.display()
        self.quit_button.display()


    def event_handler(self,event):
        if self.input_handler.click_on_button(event,self.play_button):
            self.play()
        elif self.input_handler.click_on_button(event,self.credit_button):
            self.credit()
        elif self.input_handler.click_on_button(event,self.quit_button):
            self.quit()
            
    def play(self):
        self.game_state.current = GAME_STATE.PLAY
        print("it do shit now")

    
    def credit(self):
        print("it's showin")
    
    def quit(self):
            pygame.quit()
            sys.exit()
        # print("exit")
class PlayScreen:
    def __init__(self,screen, game_state):
        self.screen = screen
        self.game_state = game_state
        self.input_handler = InputHandler()
        self.pause_button = button(screen,pX=screen.get_width()-100,sX=50,sY=50)
        self.continue_button = button(screen,pX=screen.get_width()/2-50,pY=screen.get_height()/2,sX=100,sY=20)
        self.main_menu_button = button(screen,pX=screen.get_width()/2-50,pY=screen.get_height()/2+25,sX=100,sY=20)
    
    def display(self):
        if self.game_state.current == GAME_STATE.PLAY:
            self.pause_button.display()
        elif self.game_state.current == GAME_STATE.PAUSED:
            self.continue_button.display()
            self.main_menu_button.display()
        
    
    def event_handler(self,event):

        if self.game_state.current == GAME_STATE.PLAY:
            if self.input_handler.click_on_button(event, self.pause_button):
                self.pause()
        elif self.game_state.current == GAME_STATE.PAUSED:
            if self.input_handler.click_on_button(event, self.continue_button):
                self.continue_game()
            elif self.input_handler.click_on_button(event, self.main_menu_button):
                self.main_menu()
    
    def pause(self):
        self.game_state.current = GAME_STATE.PAUSED
        print("pause all game movement and displays gui")
        
    def continue_game(self):
        self.game_state.current = GAME_STATE.PLAY
        print("continue the game all here")
       
    def main_menu(self):
        self.game_state.current = GAME_STATE.MENU
        print("main menu")
        
    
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
