import pygame

from game.settings import PORTAL_SIZE, PORTAL_COLOR


class Portal(pygame.sprite.Sprite):
    """Портал для завершения уровня."""

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface(PORTAL_SIZE)
        self.image.fill(PORTAL_COLOR)
        self.rect = self.image.get_rect(bottomleft=(x, y))