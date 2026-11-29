import pygame

from game.settings import MUSHROOM_SIZE, MUSHROOM_COLOR

from game.utils import load_image


class Mushroom(pygame.sprite.Sprite):
    """Собираемый гриб: спрайт из assets, при его отсутствии цветной квадрат"""

    def __init__(self, x, y):
        super().__init__()
        self.image = load_image("images/items/mushroom.png", MUSHROOM_SIZE, MUSHROOM_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))