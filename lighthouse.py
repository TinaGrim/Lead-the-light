
import pygame
import math
import os

pygame.init()

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lead to the Light - Lighthouse Test")

clock = pygame.time.Clock()

# Load lighthouse
LIGHTHOUSE_PATH = "assets/image/lighthouse/lighthouse_64x64.png"

lighthouse = pygame.image.load(
    LIGHTHOUSE_PATH
).convert_alpha()

lighthouse = pygame.transform.scale(
    lighthouse, (160, 160)
)

# Lighthouse position
light_x = 450
light_y = 325

# Light source position
source_x = light_x
source_y = light_y - 48

# Beam settings
angle = 0
rotation_speed = 0.8
beam_length = 380
beam_width = 65

running = True

while running:

    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Rotate lighthouse beam
    angle += rotation_speed * dt

    # Dark ocean background
    screen.fill((16, 31, 49))

    # Transparent beam layer
    beam_surface = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    # Calculate beam direction
    direction_x = math.cos(angle)
    direction_y = math.sin(angle)

    perpendicular_x = -direction_y
    perpendicular_y = direction_x

    end_x = source_x + direction_x * beam_length
    end_y = source_y + direction_y * beam_length

    left = (
        end_x + perpendicular_x * beam_width,
        end_y + perpendicular_y * beam_width
    )

    right = (
        end_x - perpendicular_x * beam_width,
        end_y - perpendicular_y * beam_width
    )

    # Draw golden beam
    pygame.draw.polygon(
        beam_surface,
        (255, 196, 85, 45),
        [
            (source_x, source_y),
            left,
            right
        ]
    )

    screen.blit(beam_surface, (0, 0))

    # Draw lighthouse
    rect = lighthouse.get_rect(
        center=(light_x, light_y)
    )

    screen.blit(lighthouse, rect)

    pygame.display.flip()

pygame.quit()
