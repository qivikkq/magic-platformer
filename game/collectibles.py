import pygame

from game.utils import load_image

from game.settings import MUSHROOM_SIZE, MUSHROOM_COLOR


class Mushroom(pygame.sprite.Sprite):
    """Собираемый гриб. Пока простой цветной квадрат."""

    def __init__(self, x, y):
        super().__init__()
        self.image = load_image("images/items/mushroom.png", MUSHROOM_SIZE, MUSHROOM_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))