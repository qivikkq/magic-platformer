import pygame

from game.settings import MUSHROOM_SIZE, MUSHROOM_COLOR


class Mushroom(pygame.sprite.Sprite):
    """Собираемый гриб. Пока простой цветной квадрат."""

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface(MUSHROOM_SIZE)
        self.image.fill(MUSHROOM_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))