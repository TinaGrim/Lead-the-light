from core import IMG_IDR, SOUND_IDR
import pygame
class Assets:
    def __init__(self) -> None:
        self._images = {}
    def image(self, name, scale=None, alpha=True):
        key = (name, scale, alpha)
        if key not in self._images:
            load_image = pygame.image.load(IMG_IDR+"/"+name)
            load_image = load_image.convert_alpha() if alpha else load_image.convert()
            if scale:
                pygame.transform.smoothscale(load_image, scale)
            self._images[key] = load_image
        return self._images[key]