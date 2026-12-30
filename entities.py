# entity
from turtle import distance

import pygame
import math

from core import (
    LIGHTHOUSE_ALPHA,
    LIGHTHOUSE_COLOR,
    LIGHTHOUSE_DEGREE,
    LIGHTHOUSE_TURN_SPEED,
)

class Boat:
    def __init__(self, screen, x, y,assets, speed=80.0) -> None:
        self.screen = screen
        self.x = x
        self.y = y
        self.speed = speed
        self.stop_distance = 4
        self.image = assets.image("boat/boat_ne.png", scale=None, alpha=True)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, dt, target):
        target_x, target_y = target
        dx = target_x - self.x
        dy= target_y - self.y
        
        distance = math.hypot(dx, dy)
        if distance <= self.stop_distance:
            return

        step = min(self.speed * dt, distance)
        self.x += dx / distance * step 
        self.y += dy / distance * step
        self.rect.center = (round(self.x), round(self.y))
        

    def render(self):
        self.screen.blit(self.image, self.rect)


class lighthouse:
    def __init__(self, screen, x, y, assets, light_redius):
        self.screen = screen
        self.x = x
        self.y = y
        self.angle = 0
        self.light_radius = light_redius
        self.lighthouse_light_on = assets.image(
            "lighthouse/lighthouse_64x64.png", alpha=True
        )
        self.lighthouse_light_off = assets.image(
            "lighthouse/variants/lighthouse_light_off.png", alpha=True
        )
        self.rect = self.lighthouse_light_on.get_rect(center=(x,y))


    def _beam_origin(self):
        return (self.rect.centerx, self.rect.centery - 10)
        
    def aim_position(self, mouse_x, mouse_y, dt):
        origin = self._beam_origin()
        dx = mouse_x - origin[0]
        dy = mouse_y - origin[1]
        
        if dx == 0 and dy == 0:
            return
            
        target = math.degrees(math.atan2(dy, dx))
        delta = (target - self.angle + 180) % 360 - 180
        step = LIGHTHOUSE_TURN_SPEED * dt
        
        delta = max(-step, min(step, delta))
       
        self.angle = (self.angle + delta) % 360



    def render(self):
        self._render_beam()
        self.screen.blit(self.lighthouse_light_on, self.rect)

    def _render_beam(self):

        origin = self._beam_origin()
        start = math.radians(self.angle - LIGHTHOUSE_DEGREE)
        end = math.radians(self.angle + LIGHTHOUSE_DEGREE)
        p1 = (origin[0] + math.cos(start) * self.light_radius, origin[1] + math.sin(start) * self.light_radius)
        p2 = (origin[0] + math.cos(end) * self.light_radius, origin[1] + math.sin(end) * self.light_radius)
        pygame.draw.polygon(self.screen,
            (*LIGHTHOUSE_COLOR, LIGHTHOUSE_ALPHA),
            [origin, p1, p2],
        )



class destination:
    def __init__(self, screen, x, y):
        self.screen = screen
        self.x = x
        self.y = y
        self.box = pygame.Rect(self.x, self.y, 20, 20)

    def render(self):
        pygame.draw.rect(self.screen, (255, 255, 0), self.box)


# class Destination
