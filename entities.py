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
    def __init__(self, screen, x, y,assets, speed=80.0, radius=18) -> None:
        self.screen = screen
        self.x = x
        self.y = y
        self.speed = speed
        self.stop_distance = 4
        self.image = assets.image("boat/boat_ne.png", scale=None, alpha=True)
        self.rect = self.image.get_rect(center=(x, y))
        self.radius = radius
        self.in_beam = False

    def update(self, dt, target):
        
        if not self.in_beam:
            self.go_toward(dt)
        else:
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
        
    def change_boat_beam(self, is_inside: bool):
        self.in_beam = is_inside
        
    def go_toward(self, dt): 
        
        self.x += self.speed * dt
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
        
        self.beam_size = int(self.light_radius * 2)
        self.beam_surface = pygame.Surface((self.beam_size, self.beam_size), pygame.SRCALPHA)
        self.beam_surface = self.beam_surface.convert_alpha()


    def _beam_origin(self):
        return (self.rect.centerx, self.rect.centery - 10)
        
    def is_circle_in_beam(self, x, y, radius=0):
        origin = self._beam_origin()
        dx = x - origin[0]
        dy = y - origin[1]
        distance = math.hypot(dx, dy)
        
        if distance <= radius:
            return True
        if distance > self.light_radius + radius:
            return False
                
        target_angle = math.degrees(math.atan2(dy, dx))
        angle_diff = abs((target_angle - self.angle + 180) % 360 - 180)
        if angle_diff <= LIGHTHOUSE_DEGREE:
            return True
            
        for edge_angle in (
            self.angle - LIGHTHOUSE_DEGREE,
            self.angle + LIGHTHOUSE_DEGREE,
        ):
            rad = math.radians(edge_angle)
            ex, ey = math.cos(rad), math.sin(rad)
            
            projection = dx * ex + dy * ey
            projection = max(0, min(self.light_radius, projection))
            
            closest_x = ex * projection
            closest_y = ey * projection
            
            if math.hypot(dx - closest_x, dy - closest_y) <= radius:
                return True
                
        return False
        
        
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
        self.beam_surface.fill((0, 0, 0, 0))
        half = self.beam_size / 2
        origin = self._beam_origin()
        start = math.radians(self.angle - LIGHTHOUSE_DEGREE)
        end = math.radians(self.angle + LIGHTHOUSE_DEGREE)
        p1 = (half + math.cos(start) * self.light_radius, half + math.sin(start) * self.light_radius)
        p2 = (half + math.cos(end) * self.light_radius, half + math.sin(end) * self.light_radius)
        pygame.draw.polygon(self.beam_surface,
            (*LIGHTHOUSE_COLOR, LIGHTHOUSE_ALPHA),
            [(half, half), p1, p2],
        )
        self.screen.blit(self.beam_surface, (origin[0] - half, origin[1] - half))
        



class destination:
    def __init__(self, screen, x, y):
        self.screen = screen
        self.x = x
        self.y = y
        self.box = pygame.Rect(self.x, self.y, 20, 20)

    def render(self):
        pygame.draw.rect(self.screen, (255, 255, 0), self.box)


# class Destination
