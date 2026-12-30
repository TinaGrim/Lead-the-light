from core import IMG_DIR, SOUND_DIR
import pygame
import os
class Assets:
    def __init__(self) -> None:
        self._images = {}
    def image(self, name, scale=None, alpha=True):
        key = (name, scale, alpha)
        if key not in self._images:
            full_path = os.path.join(IMG_DIR, *name.split("/"))
            load_image = pygame.image.load(full_path)
            load_image = load_image.convert_alpha() if alpha else load_image.convert()
            if scale:
                load_image = pygame.transform.smoothscale(load_image, scale)
            self._images[key] = load_image
        return self._images[key]