import pygame

from game.settings import PORTAL_SIZE, PORTAL_COLOR, TILE_SIZE
from game.utils import load_image


class Portal(pygame.sprite.Sprite):
    """Портал для завершения уровня."""

    def __init__(self, x, y):
        super().__init__()
        self.image = load_image("images/tiles/portal.png", PORTAL_SIZE, PORTAL_COLOR)
        # x, y: левый верхний угол клетки F. Портал стоит по её центру, низом на полу
        self.rect = self.image.get_rect(
            midbottom=(x, y)
        )