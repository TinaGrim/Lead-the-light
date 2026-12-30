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
            if scale is not None:
                if isinstance(scale, (int, float)):
                    size = (
                        round(load_image.get_width() * scale),
                        round(load_image.get_height() * scale),
                    )
                else:
                    size = (int(scale[0]), int(scale[1]))
                if size[0] <= 0 or size[1] <= 0:
                    raise ValueError("scale must produce a positive size")
                load_image = pygame.transform.smoothscale(load_image, size)
            self._images[key] = load_image
        return self._images[key]