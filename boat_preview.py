
import pygame
import os
import random
import math

pygame.init()

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lead to the Light - Boat Preview")

clock = pygame.time.Clock()

BOAT_PATH = "assets/image/boat"

directions = {
    "up": "boat_n.png",
    "down": "boat_s.png",
    "left": "boat_w.png",
    "right": "boat_e.png",
    "up_left": "boat_nw.png",
    "up_right": "boat_ne.png",
    "down_left": "boat_sw.png",
    "down_right": "boat_se.png"
}

boats = {}

for direction, filename in directions.items():
    path = os.path.join(BOAT_PATH, filename)
    image = pygame.image.load(path).convert_alpha()
    boats[direction] = pygame.transform.scale(image, (96, 96))

x, y = WIDTH // 2, HEIGHT // 2
speed = 4
direction = "up"

rain = [
    [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
    for _ in range(120)
]

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    dx = 0
    dy = 0

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        dx -= 1
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        dx += 1
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        dy -= 1
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        dy += 1
    if keys[pygame.K_ESCAPE]:
        running = False

    if dx != 0 or dy != 0:
        x += dx * speed
        y += dy * speed

        if dx < 0 and dy < 0:
            direction = "up_left"
        elif dx > 0 and dy < 0:
            direction = "up_right"
        elif dx < 0 and dy > 0:
            direction = "down_left"
        elif dx > 0 and dy > 0:
            direction = "down_right"
        elif dx < 0:
            direction = "left"
        elif dx > 0:
            direction = "right"
        elif dy < 0:
            direction = "up"
        elif dy > 0:
            direction = "down"

    x = max(48, min(WIDTH - 48, x))
    y = max(48, min(HEIGHT - 48, y))

    screen.fill((23, 38, 56))

    # Ocean waves
    for i in range(0, HEIGHT, 65):
        pygame.draw.arc(
            screen, (42, 65, 82),
            (40, i, 100, 22), 0, math.pi, 1
        )

    # Rain
    for drop in rain:
        pygame.draw.line(
            screen, (105, 137, 155),
            (drop[0], drop[1]),
            (drop[0] - 3, drop[1] + 12), 1
        )
        drop[1] += 7

        if drop[1] > HEIGHT:
            drop[0] = random.randint(0, WIDTH)
            drop[1] = 0

    # Player boat
    boat = boats[direction]
    rect = boat.get_rect(center=(x, y))
    screen.blit(boat, rect)

    font = pygame.font.Font(None, 28)
    text = font.render(
        "WASD / Arrow Keys: Move | ESC: Exit",
        True, (245, 220, 180)
    )
    screen.blit(text, (20, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
