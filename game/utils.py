import functools

import pygame

from game.settings import ASSETS_DIR


@functools.lru_cache(maxsize=None)
def load_image(relative_path, size=None, fallback_color=(255, 0, 255)):
    """Загружает картинку из assets. Если файла нет, возвращает цветной квадрат."""
    path = ASSETS_DIR / relative_path
    try:
        image = pygame.image.load(str(path)).convert_alpha()
    except (FileNotFoundError, pygame.error):
        image = pygame.Surface(size or (32, 32))
        image.fill(fallback_color)
        return image
    if size:
        image = pygame.transform.scale(image, size)
    return image