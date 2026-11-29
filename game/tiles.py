import pygame

from game.settings import TILE_SIZE, PLATFORM_TOP_COLOR, PLATFORM_INNER_COLOR
from game.utils import load_image


class Platform(pygame.sprite.Sprite):
    """Платформа уровня. Верхняя открытая клетка рисуется с травой."""

    def __init__(self, x, y, grass=False):
        super().__init__()

        size = (TILE_SIZE, TILE_SIZE)
        if grass:
            self.image = load_image(
                "images/tiles/ground_top.png", size, PLATFORM_TOP_COLOR
            )
        else:
            self.image = load_image(
                "images/tiles/ground_inner.png", size, PLATFORM_INNER_COLOR
            )

        self.rect = self.image.get_rect(topleft=(x, y))